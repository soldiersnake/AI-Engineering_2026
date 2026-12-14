# Intelligence System · Asistente de incidentes técnicos

Entrega final de **AI Engineering**. Un sistema que recibe una consulta técnica ("la API de pagos devuelve 503"), **busca en la documentación interna** (RAG), **clasifica la criticidad** (pre-entrega 2), **pide aprobación humana** si hay que abrir un incidente y **escribe una respuesta**. Todo detrás de una **API asíncrona**, con **memoria persistente** y **trazas** en Arize Phoenix.

| Capa | Pieza del curso | Dónde está |
|---|---|---|
| LLM (OpenAI / Anthropic / mock) | Clase 01 · cliente y fábrica | `app/modelos.py` |
| Cadenas con salida validada | Clase 02 · LCEL + Pydantic | `app/agentes.py` (analista) |
| RAG con base vectorial | Clases 03-04 · chunking + ChromaDB | `app/rag.py` + `docs/` |
| Agentes con supervisor | Clases 05-06 · LangGraph | `app/agentes.py` + `app/grafo.py` |
| Memoria persistente | Checkpointer de LangGraph | `app/main.py` (SQLite en `data/`) |
| API asíncrona + estado | Módulo 7 · FastAPI + Redis | `app/main.py`, `app/worker.py`, `app/jobs.py` |
| Human-in-the-loop | Módulo 7 · `interrupt()` | `app/agentes.py` (aprobacion) |
| Observabilidad | Módulo 7 · Arize Phoenix | `app/observabilidad.py` |

---

## 🚀 Levantarlo con un comando

Requisitos: **Docker Desktop**.

```bash
cp .env.example .env      # Windows: copy .env.example .env
docker compose up --build # o: ./run.sh
```

| Qué | Dónde |
|---|---|
| API (documentación interactiva) | http://localhost:8000/docs |
| Trazas (Arize Phoenix) | http://localhost:6006 |
| Redis | localhost:6379 |

Funciona **sin keys** con `LLM_PROVIDER=mock`. Para usar un modelo real, completá en el `.env` el proveedor y su key. Los embeddings del RAG usan OpenAI si hay `OPENAI_API_KEY`; si no, unos falsos que sirven para probar (no buscan por significado).

### Sin Docker (para desarrollar)

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Redis y Phoenix tienen que estar corriendo (por ejemplo: docker compose up redis phoenix)
uvicorn app.main:app --reload
```

---

## 🧠 El grafo de agentes

```mermaid
flowchart TD
    START([Consulta]) --> SUP{Supervisor}
    SUP -->|falta contexto| INV[Investigador<br/>busca en docs con RAG]
    SUP -->|falta análisis| ANA[Analista<br/>tecnologías + criticidad]
    SUP -->|falta respuesta| RED[Redactor<br/>escribe la respuesta]
    SUP -->|listo| FIN([Fin])
    INV --> SUP
    ANA -->|criticidad alta| APR[/Aprobación humana<br/>interrupt: PAUSA/]
    ANA -->|baja o media| SUP
    APR -->|aprobado: abre incidente| SUP
    APR -->|rechazado| SUP
    RED --> SUP
```

- **Supervisor:** decide quién trabaja ahora (con el LLM y salida estructurada `Decision`). Tiene un límite de pasos para no quedar en bucle.
- **Investigador:** busca los 3 fragmentos más parecidos en ChromaDB.
- **Analista:** completa el formulario `AnalisisTecnico` (la pre-entrega 2) con reintentos.
- **Aprobación (human-in-the-loop):** si la criticidad es alta, el grafo **se pausa** con `interrupt()`. Abrir un incidente despierta a la guardia: lo decide una persona.
- **Redactor:** responde usando solo la documentación encontrada.

## 🔁 Cómo fluye un pedido

```mermaid
sequenceDiagram
    participant C as Cliente
    participant API as FastAPI
    participant R as Redis
    participant W as Worker (asyncio)
    participant G as Grafo + checkpointer
    C->>API: POST /tasks {consulta}
    API->>R: job PENDING
    API-->>C: 202 {job_id}
    API->>W: create_task (no bloquea)
    W->>R: RUNNING
    W->>G: ainvoke(thread_id=job_id)
    G-->>W: pausa (criticidad alta)
    W->>R: WAITING_APPROVAL + pregunta
    C->>API: GET /tasks/{id} (polling)
    C->>API: POST /tasks/{id}/approve {aprobado: true}
    API->>W: create_task(Command(resume=...))
    W->>G: retoma desde el checkpoint
    W->>R: DONE + resultado (o FAILED + error)
```

## 📡 La API

| Método | Ruta | Qué hace |
|---|---|---|
| `POST` | `/tasks` | Crea la tarea, responde `202` con el `job_id` al instante |
| `GET` | `/tasks/{job_id}` | Estado: `PENDING`, `RUNNING`, `WAITING_APPROVAL`, `DONE` o `FAILED` |
| `POST` | `/tasks/{job_id}/approve` | Aprueba o rechaza una tarea crítica (`409` si no está esperando) |
| `GET` | `/health` | Chequeo de vida (proveedor y Redis) |

Ejemplo completo con `curl`:

```bash
curl -X POST localhost:8000/tasks -H "content-type: application/json" \
     -d '{"consulta": "La API de pagos en FastAPI devuelve 503 y los clientes no pueden pagar"}'
# {"job_id":"c5fd78...","estado":"PENDING"}

curl localhost:8000/tasks/c5fd78...
# {"estado":"WAITING_APPROVAL","pregunta_aprobacion":{"pregunta":"Criticidad ALTA. ¿Abrir un incidente...?", ...}}

curl -X POST localhost:8000/tasks/c5fd78.../approve -H "content-type: application/json" -d '{"aprobado": true}'

curl localhost:8000/tasks/c5fd78...
# {"estado":"DONE","resultado":{"respuesta":"...","incidente":"INC-6859",
#   "fuentes":["01_api_pagos_503.md", ...],"pasos":["investigador","analista","aprobacion","redactor"]}}
```

## ✅ Pruebas

```bash
python -m pytest -v                 # 5 tests, en modo mock: sin keys ni Redis real
python scripts/prueba_carga.py      # 5 consultas a la vez contra la API levantada
```

Los tests cubren: consulta normal, pausa y aprobación, rechazo, un fallo que deja el job en `FAILED`, y el recorrido completo por la API (incluida la validación de entrada con Pydantic).

## 🔭 Observabilidad

Con Phoenix levantado, cada pedido genera una traza con **cada agente, cada búsqueda y cada llamada al LLM** (tokens, latencia y costo). Capturas en [`screenshots/`](./screenshots):

| Captura | Qué muestra |
|---|---|
| `phoenix_trazas.png` | Las trazas de las 5 consultas concurrentes, con latencias P50 y P99 |
| `phoenix_traza_agentes.png` | Una traza por dentro: `LangGraph` → `supervisor` → `investigador` → `analista` → ... |

## 🗂️ Estructura

```
entrega-final-solucion/
├── app/
│   ├── main.py            # FastAPI: endpoints + arranque (Redis, checkpointer, RAG, trazas)
│   ├── worker.py          # corre/retoma el grafo en segundo plano y actualiza el estado
│   ├── jobs.py            # estado de los jobs en Redis
│   ├── grafo.py           # el grafo de LangGraph (supervisor en el centro)
│   ├── agentes.py         # supervisor, investigador, analista, aprobación (HITL), redactor
│   ├── rag.py             # chunking + ChromaDB + búsqueda
│   ├── modelos.py         # LLM y embeddings según el .env
│   ├── schemas.py         # todos los modelos Pydantic (API y agentes)
│   ├── observabilidad.py  # Arize Phoenix
│   └── config.py          # lee el .env
├── docs/                  # base de conocimiento (runbooks en Markdown)
├── scripts/prueba_carga.py
├── tests/
├── screenshots/
├── Dockerfile · docker-compose.yml · run.sh
├── requirements.txt · .env.example
└── README.md
```

## 🧩 Decisiones técnicas

- **Todo async:** endpoints `async`, `ainvoke` en el grafo y en las cadenas, `redis.asyncio`, y la carga inicial del RAG en `asyncio.to_thread` para no bloquear el event loop.
- **Worker con `asyncio.create_task`:** alcanza para este volumen y no suma infraestructura. Para producción real, el paso siguiente es una cola dedicada (Arq o Celery) usando el mismo Redis.
- **Checkpointer en SQLite** (`data/checkpoints.db`, montado como volumen): las conversaciones y las pausas de aprobación **sobreviven a un reinicio** del servidor. Funciona con cualquier Redis. Se puede cambiar por `AsyncRedisSaver` (paquete `langgraph-checkpoint-redis`), que necesita Redis 8 o Redis Stack.
- **Redis para el estado de los jobs:** simple, rápido y compartido si se levantan varias réplicas de la API.
- **Nada hardcodeado:** modelos, URLs y keys salen del `.env`.
- **Modo mock:** todo el sistema corre sin keys (reglas simples en vez del LLM). Sirve para desarrollar, para los tests y como plan B.
