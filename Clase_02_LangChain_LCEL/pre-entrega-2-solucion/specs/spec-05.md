# spec-05 · La cadena y los reintentos (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 5 · **Archivos que toca:** `chain.py`

## Qué se hace
prompt | extractor.with_retry() y la función async principal, con logs y None si falla.

## Criterios de aceptación
- [x] `crear_cadena(extractor=None)`: `prompt | extractor.with_retry(...)` (hasta 3 intentos si el formulario viene mal). Si no le pasan extractor, usa `crear_extractor()`.
- [x] `process_text(texto, cadena=None)`: async, usa `ainvoke`, escribe un log de éxito o de error y devuelve `None` si todo falla (no rompe el programa).
- [x] La verificación da bien: `python -c "import asyncio; from chain import process_text; print(asyncio.run(process_text('Redis no responde')))"` → muestra un `AnalisisTecnico`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add chain.py specs/spec-05.md PLAN.md
git commit -m "feat: cadena con reintentos y process_text (spec-05)"
```
prompt | extractor.with_retry() y la función async principal, con logs y None si falla.
