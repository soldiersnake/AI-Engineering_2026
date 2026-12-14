"""Los agentes del sistema. Cada uno es una función que recibe el estado y devuelve lo que cambió.

    supervisor   → decide quién trabaja ahora
    investigador → busca en la base de conocimiento (RAG)
    analista     → completa el formulario AnalisisTecnico (pre-entrega 2)
    aprobacion   → si es crítico, PAUSA y espera que una persona apruebe (human-in-the-loop)
    redactor     → escribe la respuesta final
"""

import logging
import operator
import random
from typing import Annotated, TypedDict

from langchain_core.exceptions import OutputParserException
from langchain_core.prompts import ChatPromptTemplate
from langgraph.types import interrupt
from pydantic import ValidationError

from app import rag
from app.modelos import crear_llm
from app.schemas import AnalisisTecnico, Decision

log = logging.getLogger("agentes")
LLM = crear_llm()  # None en modo mock
MAX_PASOS = 12  # seguro anti-bucle: el supervisor no puede delegar para siempre


class EstadoGrafo(TypedDict, total=False):
    """La "memoria compartida" que todos los agentes leen y escriben."""

    consulta: str
    contexto: list[str]
    fuentes: list[str]
    analisis: dict
    aprobado: bool
    incidente: str
    respuesta: str
    siguiente: str
    pasos: Annotated[list[str], operator.add]  # se acumula: cada agente agrega su nombre


# ---------------------------------------------------------------- supervisor
PROMPT_SUPERVISOR = ChatPromptTemplate.from_messages([
    ("system",
     "Sos el supervisor de un equipo de soporte técnico. Elegí el próximo paso:\n"
     "- investigador: busca información en la documentación interna\n"
     "- analista: clasifica tecnologías y criticidad del problema\n"
     "- redactor: escribe la respuesta final (necesita contexto y análisis)\n"
     "- FIN: cuando ya hay respuesta\n"
     "No repitas un paso que ya tiene resultado."),
    ("human", "Consulta: {consulta}\n¿Hay contexto?: {hay_contexto}\n¿Hay análisis?: {hay_analisis}\n¿Hay respuesta?: {hay_respuesta}"),
])


def decidir_por_reglas(estado: EstadoGrafo) -> str:
    """El orden lógico: primero investigar, después analizar, después redactar."""
    if not estado.get("contexto"):
        return "investigador"
    if not estado.get("analisis"):
        return "analista"
    if not estado.get("respuesta"):
        return "redactor"
    return "FIN"


async def supervisor(estado: EstadoGrafo) -> dict:
    if len(estado.get("pasos", [])) >= MAX_PASOS or estado.get("respuesta"):
        return {"siguiente": "FIN", "pasos": ["supervisor"]}
    if LLM is None:
        siguiente = decidir_por_reglas(estado)
    else:
        cadena = PROMPT_SUPERVISOR | LLM.with_structured_output(Decision).with_retry(stop_after_attempt=2)
        decision = await cadena.ainvoke({
            "consulta": estado["consulta"],
            "hay_contexto": bool(estado.get("contexto")),
            "hay_analisis": bool(estado.get("analisis")),
            "hay_respuesta": bool(estado.get("respuesta")),
        })
        siguiente = decision.siguiente
        log.info("🧭 Supervisor → %s (%s)", siguiente, decision.motivo)
        if siguiente == "redactor" and not estado.get("analisis"):
            siguiente = decidir_por_reglas(estado)  # el redactor necesita el análisis antes
    return {"siguiente": siguiente, "pasos": ["supervisor"]}


# ---------------------------------------------------------------- investigador (RAG)
async def investigador(estado: EstadoGrafo) -> dict:
    fragmentos = await rag.buscar(estado["consulta"], k=3)
    log.info("🔎 Investigador: %d fragmentos encontrados", len(fragmentos))
    return {
        "contexto": [f.page_content for f in fragmentos] or ["(sin documentación relacionada)"],
        "fuentes": sorted({f.metadata.get("fuente", "?") for f in fragmentos}),
        "pasos": ["investigador"],
    }


# ---------------------------------------------------------------- analista (pre-entrega 2)
PROMPT_ANALISTA = ChatPromptTemplate.from_messages([
    ("system", "Sos un ingeniero de software senior. Leé el texto y extraé la información técnica. "
               "Usá criticidad 'alta' solo si hay un servicio caído o clientes afectados."),
    ("human", "{texto}"),
])
PALABRAS_CRITICAS = ("caído", "caida", "caída", "503", "no pueden", "no responde", "pagos")
TECNOLOGIAS = ("FastAPI", "Redis", "PostgreSQL", "MongoDB", "Docker", "Nginx", "Python", "Node", "Kafka")


def analizar_por_reglas(texto: str) -> AnalisisTecnico:
    """Modo mock: busca palabras clave en vez de usar un LLM."""
    tecnologias = [t for t in TECNOLOGIAS if t.lower() in texto.lower()] or ["desconocida"]
    critico = any(p in texto.lower() for p in PALABRAS_CRITICAS)
    return AnalisisTecnico(
        tecnologias=tecnologias,
        nivel_de_criticidad="alta" if critico else "media",
        resumen_tecnico=f"Problema reportado con {', '.join(tecnologias)}.",
    )


async def analista(estado: EstadoGrafo) -> dict:
    if LLM is None:
        resultado = analizar_por_reglas(estado["consulta"])
    else:
        cadena = PROMPT_ANALISTA | LLM.with_structured_output(AnalisisTecnico).with_retry(
            retry_if_exception_type=(ValidationError, OutputParserException), stop_after_attempt=3
        )
        resultado = await cadena.ainvoke({"texto": estado["consulta"]})
    log.info("🧪 Analista: criticidad %s", resultado.nivel_de_criticidad)
    return {"analisis": resultado.model_dump(), "pasos": ["analista"]}


# ---------------------------------------------------------------- aprobación humana (HITL)
def abrir_incidente(analisis: dict) -> str:
    """Herramienta con efectos secundarios (en la vida real: avisa a la guardia). Por eso pide aprobación."""
    numero = f"INC-{random.randint(1000, 9999)}"
    log.warning("🚨 Incidente %s abierto: %s", numero, analisis["resumen_tecnico"])
    return numero


async def aprobacion(estado: EstadoGrafo) -> dict:
    # interrupt() PAUSA el grafo acá. El estado queda guardado en el checkpointer.
    # La ejecución sigue cuando la API recibe POST /tasks/{id}/approve.
    respuesta = interrupt({
        "pregunta": "Criticidad ALTA. ¿Abrir un incidente y avisar a la guardia?",
        "analisis": estado["analisis"],
    })
    if respuesta.get("aprobado"):
        return {"aprobado": True, "incidente": abrir_incidente(estado["analisis"]), "pasos": ["aprobacion"]}
    log.info("🙅 Incidente rechazado: %s", respuesta.get("comentario", ""))
    return {"aprobado": False, "pasos": ["aprobacion"]}


# ---------------------------------------------------------------- redactor
PROMPT_REDACTOR = ChatPromptTemplate.from_messages([
    ("system", "Sos un ingeniero de soporte. Respondé en español, en 3 a 5 oraciones, usando SOLO la documentación. "
               "Si se abrió un incidente, mencioná su número."),
    ("human", "Consulta: {consulta}\n\nDocumentación:\n{contexto}\n\nAnálisis: {analisis}\nIncidente: {incidente}"),
])


async def redactor(estado: EstadoGrafo) -> dict:
    datos = {
        "consulta": estado["consulta"],
        "contexto": "\n---\n".join(estado.get("contexto", [])),
        "analisis": estado.get("analisis"),
        "incidente": estado.get("incidente") or "ninguno",
    }
    if LLM is None:
        primer_paso = estado.get("contexto", [""])[0][:300]
        texto = f"Según la documentación: {primer_paso}"
        if estado.get("incidente"):
            texto += f"\nSe abrió el incidente {estado['incidente']}."
    else:
        respuesta = await (PROMPT_REDACTOR | LLM).ainvoke(datos)
        texto = respuesta.content if isinstance(respuesta.content, str) else str(respuesta.content)
    return {"respuesta": texto, "pasos": ["redactor"]}
