# Pre-entrega 2 · Extractor de información técnica (LangChain + Pydantic)

Recibe un texto técnico suelto (un log de error, una descripción de arquitectura) y devuelve un objeto **validado** con las tecnologías, la criticidad y un resumen.

```
texto → prompt → modelo.with_structured_output(AnalisisTecnico) → AnalisisTecnico
```

La especificación completa está en [`SPEC.md`](./SPEC.md).

## Cómo correrlo

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env                # Mac/Linux: cp .env.example .env
python main.py
```

Con `LLM_PROVIDER=mock` funciona sin key. Para usar un modelo real, poné `openai` o `anthropic` y su key en el `.env`.

## Ejemplo de salida

Entrada:

```text
ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico.
Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones (100/100).
```

Salida:

```json
{
  "tecnologias": ["FastAPI", "Redis", "PostgreSQL"],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "API con caché en Redis y base PostgreSQL; se cae con muchas conexiones a la vez."
}
```

## Tests

```bash
python -m pytest -v
```

No gastan tokens: usan modelos falsos. Verifican que el resultado sea válido, que **reintente** si el modelo completa mal el formulario y que devuelva `None` (sin romper) si falla siempre.

## Archivos

| Archivo | Qué tiene |
|---|---|
| `schemas.py` | El formulario `AnalisisTecnico` (Pydantic) |
| `chain.py` | El prompt, la elección del modelo, la cadena con `.with_retry()` y `process_text()` |
| `config.py` | Lee el `.env` |
| `main.py` | Ejemplo que se puede correr |
| `tests/test_chain.py` | Tests con modelos falsos |
| `SPEC.md` | La spec: **qué** hace el programa |
| `PLAN.md` | El plan: **en qué orden** se construye, paso a paso y con verificación |
| `AGENTS.md` | Las reglas para el agente de IA: **cómo** escribir el código (simple y comentado) |
| `specs/` | Una spec por paso del plan (`spec-01` … `spec-08`), con criterios de aceptación y el commit sugerido |
| `.opencode/skills/` | Las skills `@spec`, `@plan`, `@spec-paso`, `@spec-implement` y `@testear` para OpenCode |
