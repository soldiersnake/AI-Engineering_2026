"""Ejercicio 2 · Comparador de modelos (breakout rooms · 10 min)

Tenemos 3 "modelos" de mentira. Cada uno tarda un tiempo distinto.
Completá main() para que:
  1. Pregunte a los 3 modelos AL MISMO TIEMPO.
  2. Si un modelo tarda más de 2 segundos, lo corte (timeout).
  3. Muestre la respuesta de cada uno.
El programa completo tiene que tardar ~2 segundos, no 5.
"""

import asyncio

MODELOS = {
    "modelo_a": 1,  # tarda 1 segundo
    "modelo_b": 0.5,  # tarda medio segundo
    "modelo_c": 4,  # tarda 4 segundos (¡demasiado!)
}


async def preguntar(modelo, pregunta):
    await asyncio.sleep(MODELOS[modelo])
    return f"{modelo}: 'Buena pregunta sobre {pregunta}'"


async def preguntar_con_limite(modelo, pregunta):
    # TODO: llamá a preguntar() con un timeout de 2 segundos.
    # Si se pasa del tiempo, devolvé un texto que diga que tardó demasiado.
    ...


async def main():
    pregunta = "la entropía"
    # TODO: llamá a preguntar_con_limite() para los 3 modelos al mismo tiempo
    # y mostrá cada resultado con print.
    ...


asyncio.run(main())
