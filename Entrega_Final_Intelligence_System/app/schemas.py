"""Todos los datos del sistema, validados con Pydantic: lo que entra y sale de la API y de los agentes."""

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


# ---------- Agentes ----------
class AnalisisTecnico(BaseModel):
    """El formulario de la pre-entrega 2: lo completa el agente analista."""

    tecnologias: list[str] = Field(min_length=1, description="Tecnologías mencionadas en el texto")
    nivel_de_criticidad: Literal["baja", "media", "alta"] = Field(description="Qué tan urgente es el problema")
    resumen_tecnico: str = Field(description="Resumen técnico en una o dos oraciones")


class Decision(BaseModel):
    """Lo que decide el supervisor: a quién le pasa el trabajo."""

    siguiente: Literal["investigador", "analista", "redactor", "FIN"]
    motivo: str = Field(description="Por qué elegiste ese paso, en una oración")


# ---------- API ----------
class Estado(str, Enum):
    PENDING = "PENDING"  # recibida, todavía no arrancó
    RUNNING = "RUNNING"  # los agentes están trabajando
    WAITING_APPROVAL = "WAITING_APPROVAL"  # pausada: necesita que una persona apruebe
    DONE = "DONE"  # terminó bien
    FAILED = "FAILED"  # algo falló (el detalle está en "error")


class TareaIn(BaseModel):
    consulta: str = Field(min_length=10, max_length=2000, examples=["La API de pagos devuelve 503 y Redis da timeouts"])


class TareaCreada(BaseModel):
    job_id: str
    estado: Estado


class Aprobacion(BaseModel):
    aprobado: bool
    comentario: str = ""


class Resultado(BaseModel):
    respuesta: str
    analisis: AnalisisTecnico | None = None
    fuentes: list[str] = []
    incidente: str | None = None
    pasos: list[str] = []


class TareaEstado(BaseModel):
    job_id: str
    estado: Estado
    consulta: str
    pregunta_aprobacion: dict | None = None  # solo en WAITING_APPROVAL
    resultado: Resultado | None = None  # solo en DONE
    error: str | None = None  # solo en FAILED
