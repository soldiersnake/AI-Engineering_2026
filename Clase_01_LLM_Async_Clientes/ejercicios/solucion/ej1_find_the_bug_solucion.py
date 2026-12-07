"""Ejercicio 1 · #FindTheBug — SOLUCIÓN

Resultado: ['Resumen de doc_1', 'Resumen de doc_2', 'Resumen de doc_3'] en ~1.0 s
"""

import asyncio
import time


async def pedir_resumen(documento):
    await asyncio.sleep(1)  # 1) asyncio.sleep + await: espera SIN bloquear a los demás
    return f"Resumen de {documento}"


async def main():  # 2) async def: así puede usar await adentro
    inicio = time.time()
    resultados = await asyncio.gather(  # 3) await: esperamos los 3 resultados
        pedir_resumen("doc_1"),
        pedir_resumen("doc_2"),
        pedir_resumen("doc_3"),
    )
    print(resultados)
    print(f"Tardó {time.time() - inicio:.1f} s")


asyncio.run(main())  # 4) asyncio.run: arranca el event loop y ejecuta main
