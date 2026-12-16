# spec-07 · Los tests (`tests/` y `pytest.ini`, nuevos)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 7 · **Archivos que toca:** `tests/test_chain.py`, `tests/__init__.py`, `pytest.ini`

## Qué se hace
Los 3 casos de SPEC.md, sin gastar tokens.

## Criterios de aceptación
- [x] Un test por cada caso de prueba de `SPEC.md`, con los nombres de la tabla de arriba y modelos falsos (le pasan el modelo falso a `crear_cadena`).
- [x] `tests/__init__.py` vacío y `pytest.ini` con `pythonpath = .`.
- [x] La verificación da bien: `python -m pytest -v` → `3 passed`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add tests/ pytest.ini specs/spec-07.md PLAN.md
git commit -m "test: casos de prueba con modelos falsos (spec-07)"
```
Los 3 casos de SPEC.md, sin gastar tokens.
