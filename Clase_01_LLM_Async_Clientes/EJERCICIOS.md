# Clase 01 · Ejercicios

Cada ejercicio tiene tres versiones:

- `ejercicios/alumno/`: para compartir en clase.
- `ejercicios/profesor/`: el mismo archivo con pistas y el arreglo de cada error, para leer en vivo.
- `ejercicios/solucion/`: el código corregido y comentado.

---

## Ejercicio 1 · #FindTheBug 🐛 (10 min · individual)

**Archivo:** `alumno/ej1_find_the_bug.py`
**Consigna:** el programa quiere pedir 3 resúmenes al mismo tiempo y tardar ~1 s. Tiene 4 errores: encontralos y arreglalos.

**Lo que muestra al correrlo:** `<_GatheringFuture pending>` y `Tardó 0.0 s`.

| # | Error | Por qué falla | Arreglo |
|---|---|---|---|
| 1 | `time.sleep(1)` | Bloquea todo el programa | `await asyncio.sleep(1)` |
| 2 | `def main():` | Para usar `await`, la función tiene que ser async | `async def main():` |
| 3 | `asyncio.gather(...)` sin `await` | Devuelve algo pendiente, no los resultados | `await asyncio.gather(...)` |
| 4 | `main()` | Una corrutina no arranca sola | `asyncio.run(main())` |

✅ Solución: `solucion/ej1_find_the_bug_solucion.py` (tarda ~1 s).

---

## Ejercicio 2 · Comparador de modelos (10 min · breakout rooms)

**Archivo:** `alumno/ej2_comparador.py`
**Consigna:** preguntá a 3 modelos de mentira al mismo tiempo. Si uno tarda más de 2 s, cortalo. Mostrá cada resultado. Tiene que tardar ~2 s, no 5,5.

**Pista:** es igual a la Demo 2 (`demo-clase/02_gather_timeout.py`).

**Errores típicos:**

- Falta un `await`: imprime `<coroutine object …>`.
- Llamar a los modelos uno por uno en un `for`: funciona, pero tarda 3,5 s.
- Falta el `try / except TimeoutError`: el programa explota.

✅ Solución: `solucion/ej2_comparador_solucion.py`.
