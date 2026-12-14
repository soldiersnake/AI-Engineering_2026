"""El "formulario" que el modelo tiene que completar (el contrato de datos).

Pydantic es el Zod de Python: si el modelo devuelve algo que no encaja, tira error.
Las descripciones (description=...) también le llegan al modelo: le explican qué poner en cada casilla.
"""

from typing import Literal

from pydantic import BaseModel, Field


class AnalisisTecnico(BaseModel):
    """Información técnica extraída de un texto."""

    tecnologias: list[str] = Field(
        min_length=1,  # la lista no puede venir vacía
        description="Tecnologías mencionadas en el texto (lenguajes, frameworks, bases de datos, servicios)",
    )
    nivel_de_criticidad: Literal["baja", "media", "alta"] = Field(
        description="Qué tan urgente es el problema: baja, media o alta",
    )
    resumen_tecnico: str = Field(
        description="Resumen técnico en una o dos oraciones",
    )
