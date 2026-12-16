# Pre-entrega 1 · Cliente de LLM asíncrono (solución de referencia)

> Material del profesor. Es lo que se construye en vivo en la Clase 1.

Un programa que le pregunta "¿Qué es la entropía?" a OpenAI, a Anthropic o a un cliente de prueba (mock), con **una sola interfaz**. Se cambia de proveedor editando una línea del `.env`.

## Archivos

| Archivo | Qué hace |
|---|---|
| `schemas.py` | Modelos de datos con Pydantic: mensaje, parámetros (temperature es opcional y se valida entre 0 y 2), respuesta |
| `config.py` | Lee el `.env`; las API keys se guardan como `SecretStr` |
| `base.py` | El contrato: todo cliente tiene `generate()` y `stream()` |
| `cliente_mock.py` | Cliente falso, para practicar sin gastar |
| `cliente_openai.py` | Cliente real de OpenAI (`AsyncOpenAI`) |
| `cliente_anthropic.py` | Cliente real de Anthropic (`AsyncAnthropic`) |
| `fabrica.py` | Elige el cliente según `LLM_PROVIDER` y reintenta ante errores temporales |
| `versiones/fabrica_v1_solo_mock.py` | Versión 1 temporal de `fabrica.py` (solo mock, sin reintentos). La v2 final marca lo nuevo con `# 🆕 v2` |
| `main.py` | Pregunta en modo normal y en streaming |

## Cómo correrlo (Windows, PowerShell)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env      # completar las keys (con LLM_PROVIDER=mock no hacen falta)
python main.py
```

## Cómo cumple la rúbrica

| Criterio | Dónde |
|---|---|
| Abstracción y proveedores (35 %) | `base.py` + `fabrica.py`: `main.py` no sabe qué proveedor usa |
| Streaming asíncrono (25 %) | `stream()` en cada cliente (`async for` + `yield`) |
| Validación con Pydantic (20 %) | `schemas.py` (rangos) y `config.py` (`SecretStr`) |
| Resiliencia y errores (20 %) | `generar_con_reintentos()` en `fabrica.py`; con una key inválida muestra un error y no se cae |
