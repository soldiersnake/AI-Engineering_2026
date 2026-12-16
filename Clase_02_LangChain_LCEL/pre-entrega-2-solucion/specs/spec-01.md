# spec-01 · Preparar la carpeta (a partir de la pre-entrega 1)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 1 · **Archivos que toca:** `requirements.txt`, `.gitignore`; se borran `base.py`, `cliente_*.py`, `fabrica.py`

## Qué se hace
Se sacan los clientes y la fábrica de la pre-entrega 1 (LangChain ya los trae) y se instalan las librerías nuevas.

## Criterios de aceptación
- [x] Borrar `base.py`, los 3 `cliente_*.py`, `fabrica.py` y `versiones/`.
- [x] Si el `.venv` vino copiado de otra carpeta, borrarlo y crear uno nuevo (`python -m venv .venv`): un entorno virtual no funciona si se lo cambia de carpeta. Si ya existe uno creado en esta carpeta (está activo), **dejarlo**.
- [x] Agregar a `requirements.txt`: `langchain-openai`, `langchain-anthropic` y `pytest`, e instalarlos con `pip install -r requirements.txt`.
- [x] Agregar `.pytest_cache/` al `.gitignore`.
- [x] La verificación da bien: `python -c "from config import settings; print(settings.llm_provider)"` → muestra `mock` (o el proveedor de tu `.env`).
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add -A
git commit -m "chore: preparar la carpeta para LangChain (spec-01)"
```
Se sacan los clientes y la fábrica de la pre-entrega 1 (LangChain ya los trae) y se instalan las librerías nuevas.
