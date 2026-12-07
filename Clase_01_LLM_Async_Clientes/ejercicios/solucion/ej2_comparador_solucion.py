"""Ejercicio 2 · Comparador de modelos — SOLUCIÓN

Salida (en ~2 s):
    modelo_a: 'Buena pregunta sobre la entropía'
    modelo_b: 'Buena pregunta sobre la entropía'
    modelo_c tardó demasiado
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
    try:
        async with asyncio.timeout(2):  # si tarda más de 2 s, se cancela
            return await preguntar(modelo, pregunta)
    except TimeoutError:  # el timeout lanza este error: lo atrapamos
        return f"{modelo} tardó demasiado"


async def main():
    pregunta = "la entropía"
    resultados = await asyncio.gather(  # los 3 a la vez
        preguntar_con_limite("modelo_a", pregunta),
        preguntar_con_limite("modelo_b", pregunta),
        preguntar_con_limite("modelo_c", pregunta),
    )
    for r in resultados:  # gather devuelve los resultados en el mismo orden
        print(r)


asyncio.run(main())
