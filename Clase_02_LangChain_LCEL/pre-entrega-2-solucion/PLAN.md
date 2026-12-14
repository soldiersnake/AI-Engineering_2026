# PLAN · Extractor de información técnica

> El **plan de implementación** dice **en qué orden** se construye lo que pide `SPEC.md`.
> Cada paso es chico (un archivo o una función) y tiene una **verificación**: no se pasa al siguiente hasta que la verificación da bien.
> Así, si algo falla, sabemos exactamente en qué paso fue.

## Punto de partida: la pre-entrega 1

No arrancamos de cero: copiamos la carpeta de la **pre-entrega 1** y la transformamos.
LangChain ya trae los clientes, la fábrica y los reintentos que escribimos a mano, así que esos archivos se van.

| Archivo de la pre-entrega 1 | Qué hacemos | Por qué |
|---|---|---|
| `config.py` | ♻️ Se queda **igual** | Sigue leyendo el `.env` (`LLM_PROVIDER` y las keys) |
| `.env` y `.env.example` | ♻️ Se quedan **igual** | Mismas variables |
| `.venv/` | 🗑️ Se borra y se crea uno nuevo | Un entorno virtual no funciona si se lo copia a otra carpeta |
| `.gitignore` | ✏️ Se le agrega una línea | `.pytest_cache/` |
| `requirements.txt` | ✏️ Se le agregan librerías | `langchain-openai`, `langchain-anthropic`, `pytest` |
| `schemas.py` | ✏️ Se **reemplaza** el contenido | Ahora tiene el formulario `AnalisisTecnico` |
| `main.py` | ✏️ Se **reemplaza** el contenido | Ahora analiza un log de error |
| `base.py`, `cliente_openai.py`, `cliente_anthropic.py`, `cliente_mock.py`, `fabrica.py`, `versiones/` | 🗑️ Se **borran** | LangChain ya trae `ChatOpenAI`, `ChatAnthropic` y `.with_retry()` |
| `chain.py`, `tests/`, `pytest.ini` | 🆕 **Nuevos** | La cadena y sus tests |

## Cómo queda la carpeta al final

```
pre-entrega-2/
├── config.py           ♻️ de la pre-entrega 1, sin cambios
├── schemas.py          ✏️ el formulario AnalisisTecnico (Pydantic)
├── chain.py            🆕 prompt | modelo + reintentos + process_text()
├── main.py             ✏️ el ejemplo que se puede correr
├── tests/
│   ├── __init__.py     🆕 vacío (le dice a Python que es una carpeta de código)
│   └── test_chain.py   🆕 los tests, con modelos falsos
├── pytest.ini          🆕 le dice a pytest dónde buscar el código
├── requirements.txt    ✏️ + langchain-openai, langchain-anthropic, pytest
├── .env.example        ♻️ sin cambios
├── .env                ♻️ sin cambios (¡nunca se sube!)
├── .gitignore          ✏️ + .pytest_cache/
├── SPEC.md · PLAN.md · AGENTS.md · .opencode/   (para trabajar con IA)
└── README.md           ✏️ cómo correrlo + ejemplo de salida JSON
```

## Pasos

Marcá `[x]` cuando un paso esté listo.

- [ ] **Paso 1 · Preparar la carpeta (a partir de la pre-entrega 1)**
  - Borrar `base.py`, los 3 `cliente_*.py`, `fabrica.py` y `versiones/`.
  - Borrar el `.venv` copiado y crear uno nuevo (`python -m venv .venv`): un entorno virtual no funciona si se lo cambia de carpeta.
  - Agregar a `requirements.txt`: `langchain-openai`, `langchain-anthropic` y `pytest`, e instalarlos con `pip install -r requirements.txt`.
  - Agregar `.pytest_cache/` al `.gitignore`.
  - Verificar: `python -c "from config import settings; print(settings.llm_provider)"` → muestra `mock` (o el proveedor de tu `.env`).

- [ ] **Paso 2 · El formulario (`schemas.py`)**
  - Reemplazar el contenido por `AnalisisTecnico` con `tecnologias` (lista no vacía), `nivel_de_criticidad` (baja, media o alta) y `resumen_tecnico`.
  - Verificar: crear uno con criticidad `"urgente"` tiene que dar `ValidationError`.

- [ ] **Paso 3 · El prompt (`chain.py`, archivo nuevo)**
  - Un `ChatPromptTemplate` con un mensaje *system* (las instrucciones) y uno *human* con el hueco `{texto}`.
  - Verificar: `python -c "from chain import prompt; print(prompt.invoke({'texto': 'Redis no responde'}).to_string())"` → muestra los 2 mensajes.

- [ ] **Paso 4 · El modelo (`chain.py`)**
  - `crear_extractor()`: según `LLM_PROVIDER` devuelve OpenAI o Anthropic con `with_structured_output(AnalisisTecnico)`, o un extractor falso para `mock`.
  - Verificar: `python -c "from chain import crear_extractor; print(crear_extractor().invoke('hola'))"` → muestra un `AnalisisTecnico`.

- [ ] **Paso 5 · La cadena y los reintentos (`chain.py`)**
  - `crear_cadena()`: `prompt | extractor.with_retry(...)` (hasta 3 intentos si el formulario viene mal).
  - `process_text(texto)`: async, usa `ainvoke`, escribe logs y devuelve `None` si todo falla.
  - Verificar: `python -c "import asyncio; from chain import process_text; print(asyncio.run(process_text('Redis no responde')))"` → muestra un `AnalisisTecnico`.

- [ ] **Paso 6 · El ejemplo (`main.py`)**
  - Reemplazar el contenido: analiza un log de error de ejemplo e imprime el resultado como JSON.
  - Verificar: `python main.py` → muestra el JSON con los 3 campos.

- [ ] **Paso 7 · Los tests (`tests/` y `pytest.ini`, nuevos)**
  - Un test por cada caso de prueba de `SPEC.md`, con modelos falsos.
  - Verificar: `python -m pytest -v` → `3 passed`.

- [ ] **Paso 8 · El README**
  - Reemplazar el contenido: cómo instalarlo, cómo correrlo y un ejemplo de salida JSON.
  - Verificar: seguir el README en una carpeta nueva y que funcione.
