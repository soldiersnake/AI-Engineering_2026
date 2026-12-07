"""Ejercicio 1 · #FindTheBug 🐛

Este programa quiere pedir 3 resúmenes AL MISMO TIEMPO y tardar ~1 segundo.
Tiene 4 errores. Encontralos, explicá por qué fallan y arreglalos.
"""

import asyncio
import time


async def pedir_resumen(documento):
    time.sleep(1)
    return f"Resumen de {documento}"


def main():
    inicio = time.time()
    resultados = asyncio.gather(
        pedir_resumen("doc_1"),
        pedir_resumen("doc_2"),
        pedir_resumen("doc_3"),
    )
    print(resultados)
    print(f"Tardó {time.time() - inicio:.1f} s")


main()
