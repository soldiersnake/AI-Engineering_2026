"""Tests de la cadena. No gastan tokens: usan modelos falsos.

Correr:  python -m pytest -v
"""

import asyncio

from langchain_core.runnables import RunnableLambda

from chain import crear_cadena, extractor_falso, process_text
from schemas import AnalisisTecnico


def test_devuelve_un_analisis_valido():
    """Con el modelo falso, el resultado es un AnalisisTecnico completo."""
    cadena = crear_cadena(RunnableLambda(extractor_falso))
    resultado = asyncio.run(process_text("La API en FastAPI se cae", cadena))

    assert isinstance(resultado, AnalisisTecnico)
    assert len(resultado.tecnologias) >= 1
    assert resultado.nivel_de_criticidad in ("baja", "media", "alta")


def test_reintenta_si_el_formulario_viene_mal():
    """La 1ra vez el modelo responde mal (criticidad inventada); la 2da bien. Tiene que reintentar."""
    intentos = []

    def modelo_que_falla_una_vez(_mensajes):
        intentos.append(1)
        if len(intentos) == 1:
            return AnalisisTecnico(tecnologias=["Redis"], nivel_de_criticidad="urgentísima", resumen_tecnico="x")
        return extractor_falso(_mensajes)

    cadena = crear_cadena(RunnableLambda(modelo_que_falla_una_vez))
    resultado = asyncio.run(process_text("Redis no responde", cadena))

    assert resultado is not None
    assert len(intentos) == 2  # falló una vez y reintentó


def test_si_siempre_falla_devuelve_none():
    """Si el modelo nunca completa bien el formulario, no rompe: devuelve None."""

    def modelo_que_siempre_falla(_mensajes):
        return AnalisisTecnico(tecnologias=[], nivel_de_criticidad="alta", resumen_tecnico="x")  # lista vacía

    cadena = crear_cadena(RunnableLambda(modelo_que_siempre_falla))
    assert asyncio.run(process_text("texto", cadena)) is None
