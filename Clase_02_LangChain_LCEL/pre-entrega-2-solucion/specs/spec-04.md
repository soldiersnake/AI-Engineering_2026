# spec-04 · El modelo (`chain.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 4 · **Archivos que toca:** `chain.py`

## Qué se hace
crear_extractor() devuelve OpenAI, Anthropic o el modelo falso, siempre con with_structured_output.

## Criterios de aceptación
- [x] `crear_extractor()`: según `LLM_PROVIDER` devuelve OpenAI o Anthropic con `with_structured_output(AnalisisTecnico)`, o `RunnableLambda(extractor_falso)` para `mock`.
- [x] `extractor_falso(mensajes)`: devuelve siempre el mismo `AnalisisTecnico` (sin key, sin gastar).
- [x] La verificación da bien: `python -c "from chain import crear_extractor; print(crear_extractor().invoke('hola'))"` → muestra un `AnalisisTecnico`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add chain.py specs/spec-04.md PLAN.md
git commit -m "feat: elegir el modelo según LLM_PROVIDER (spec-04)"
```
crear_extractor() devuelve OpenAI, Anthropic o el modelo falso, siempre con with_structured_output.
