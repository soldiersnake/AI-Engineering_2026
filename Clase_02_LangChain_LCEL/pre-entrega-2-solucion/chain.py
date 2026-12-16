"""La cadena: texto suelto → prompt → modelo → AnalisisTecnico validado.

    prompt | modelo.with_structured_output(AnalisisTecnico)

Reintenta hasta 3 veces si el modelo devuelve algo que no encaja en el formulario.
"""

import logging

from langchain_core.exceptions import OutputParserException
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from pydantic import ValidationError

from config import settings
from schemas import AnalisisTecnico

log = logging.getLogger("pipeline")

# 1) PROMPT: instrucciones fijas (system) + el texto del usuario (human)
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Sos un ingeniero de software senior. Leé el texto y extraé la información técnica. "
            "Si no hay urgencia clara, usá criticidad 'baja'.",
        ),
        ("human", "{texto}"),
    ]
)


# 2) MODELO: elegimos el proveedor según LLM_PROVIDER (como la fábrica de la clase 1)
def crear_extractor():
    """Devuelve un modelo que en vez de texto responde un AnalisisTecnico."""
    proveedor = settings.llm_provider

    if proveedor == "openai":
        from langchain_openai import ChatOpenAI

        modelo = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
        return modelo.with_structured_output(AnalisisTecnico)

    if proveedor == "anthropic":
        from langchain_anthropic import ChatAnthropic

        modelo = ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key)
        return modelo.with_structured_output(AnalisisTecnico)

    if proveedor == "mock":
        return RunnableLambda(extractor_falso)

    raise ValueError(f"Proveedor desconocido: {proveedor}. Usá openai, anthropic o mock")


def extractor_falso(_mensajes) -> AnalisisTecnico:
    """Modelo FALSO: gratis y sin key. Siempre devuelve el mismo análisis."""
    return AnalisisTecnico(
        tecnologias=["FastAPI", "Redis", "PostgreSQL"],
        nivel_de_criticidad="alta",
        resumen_tecnico="API con caché en Redis y base PostgreSQL; se cae con muchas conexiones a la vez.",
    )


# 3) REINTENTOS: si el formulario vino mal completado, se lo volvemos a pedir.
#    (Los errores de red ya los reintenta el propio SDK de OpenAI/Anthropic.)
ERRORES_DE_FORMATO = (ValidationError, OutputParserException)


def crear_cadena(extractor=None):
    """Arma la cadena completa. Se puede pasar otro extractor (lo usamos en los tests)."""
    extractor = extractor or crear_extractor()
    return prompt | extractor.with_retry(
        retry_if_exception_type=ERRORES_DE_FORMATO,
        stop_after_attempt=3,
    )


async def process_text(texto: str, cadena=None) -> AnalisisTecnico | None:
    """Analiza un texto. Si después de los reintentos sigue fallando, devuelve None (no rompe)."""
    cadena = cadena or crear_cadena()
    log.info("Analizando texto (%d caracteres) con '%s'...", len(texto), settings.llm_provider)

    try:
        resultado = await cadena.ainvoke({"texto": texto})
        log.info("✅ Validación OK: %d tecnologías, criticidad %s", len(resultado.tecnologias), resultado.nivel_de_criticidad)
        return resultado
    except ERRORES_DE_FORMATO as error:
        log.error("❌ El modelo no completó bien el formulario después de 3 intentos: %s", error)
        return None
    except Exception as error:  # ej.: API key inválida, sin crédito, sin internet
        log.error("❌ Error del proveedor: %s: %s", type(error).__name__, error)
        return None
