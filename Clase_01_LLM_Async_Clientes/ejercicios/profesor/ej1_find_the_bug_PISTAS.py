"""Ejercicio 1 · #FindTheBug 🐛 — VERSIÓN PROFESOR (con pistas, no compartir)

Qué se ve al correrlo tal cual:
    DeprecationWarning: There is no current event loop
    <_GatheringFuture pending>      ← no hay resultados, solo una "promesa pendiente"
    Tardó 0.0 s                     ← no esperó nada

Orden sugerido para arreglarlo en vivo: BUG 4 → BUG 2 → BUG 3 → BUG 1
(así cada arreglo cambia algo visible en la salida).
"""

import asyncio
import time


async def pedir_resumen(documento):
    time.sleep(1)
    # 🐛 BUG 1: time.sleep BLOQUEA todo el programa (el "mozo congelado").
    #    Aunque usemos gather, los 3 pedidos se hacen de a uno → tarda 3 s.
    #    ✅ ARREGLO: await asyncio.sleep(1)
    return f"Resumen de {documento}"


def main():
    # 🐛 BUG 2: main tiene que ser "async def" para poder usar await adentro.
    #    ✅ ARREGLO: async def main():
    inicio = time.time()
    resultados = asyncio.gather(
        # 🐛 BUG 3: falta "await". Sin await, gather devuelve un objeto pendiente
        #    (<_GatheringFuture pending>), no los resultados.
        #    Es como hacer Promise.all(...) sin await en TypeScript.
        #    ✅ ARREGLO: resultados = await asyncio.gather(
        pedir_resumen("doc_1"),
        pedir_resumen("doc_2"),
        pedir_resumen("doc_3"),
    )
    print(resultados)
    print(f"Tardó {time.time() - inicio:.1f} s")


main()
# 🐛 BUG 4: una corrutina no arranca sola. Hay que arrancar el event loop.
#    (Una vez que main sea async, main() solo crea la "comanda" y avisa:
#     "RuntimeWarning: coroutine 'main' was never awaited")
#    ✅ ARREGLO: asyncio.run(main())
