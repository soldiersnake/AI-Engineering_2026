"""Ejercicio 2 · Comparador de modelos — VERSIÓN PROFESOR (con pistas, no compartir)

Salida esperada (en ~2 s):
    modelo_a: 'Buena pregunta sobre la entropía'
    modelo_b: 'Buena pregunta sobre la entropía'
    modelo_c tardó demasiado

Pistas para dar si se traban:
  - Pista 1: "Es igual a la demo 2 que vimos recién (02_gather_timeout.py)".
  - Pista 2: el timeout se escribe con  async with asyncio.timeout(2):
  - Pista 3: el error que hay que atrapar se llama TimeoutError.
  - Pista 4: para lanzar los 3 juntos: await asyncio.gather(...)
Errores típicos que vas a ver:
  - Olvidar el await → imprime <coroutine object ...> en vez del texto.
  - Llamarlos en un for con await uno por uno → funciona pero tarda 3.5 s.
"""

import asyncio

MODELOS = {
    "modelo_a": 1,
    "modelo_b": 0.5,
    "modelo_c": 4,
}


async def preguntar(modelo, pregunta):
    await asyncio.sleep(MODELOS[modelo])
    return f"{modelo}: 'Buena pregunta sobre {pregunta}'"


async def preguntar_con_limite(modelo, pregunta):
    # ✅ COPIAR:
    # try:
    #     async with asyncio.timeout(2):
    #         return await preguntar(modelo, pregunta)
    # except TimeoutError:
    #     return f"{modelo} tardó demasiado"
    ...


async def main():
    pregunta = "la entropía"
    # ✅ COPIAR:
    # resultados = await asyncio.gather(
    #     preguntar_con_limite("modelo_a", pregunta),
    #     preguntar_con_limite("modelo_b", pregunta),
    #     preguntar_con_limite("modelo_c", pregunta),
    # )
    # for r in resultados:
    #     print(r)
    ...


asyncio.run(main())
