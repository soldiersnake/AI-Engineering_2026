"""API (FastAPI). Ningún endpoint espera a los agentes: encolan el trabajo y responden al instante.

    POST /tasks                → crea la tarea y devuelve un job_id
    GET  /tasks/{job_id}       → consulta el estado (PENDING, RUNNING, WAITING_APPROVAL, DONE, FAILED)
    POST /tasks/{job_id}/approve → aprueba o rechaza una tarea crítica (human-in-the-loop)
    GET  /health               → para chequear que la API está viva

Documentación interactiva: http://localhost:8000/docs
"""

import asyncio
import logging
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver
from redis.asyncio import Redis

from app import rag
from app.config import settings
from app.grafo import construir_grafo
from app.jobs import JobStore
from app.observabilidad import iniciar_trazas
from app.schemas import Aprobacion, Estado, TareaCreada, TareaEstado, TareaIn
from app.worker import ejecutar, entrada_nueva, entrada_reanudar

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s · %(message)s")
tareas_en_curso: set[asyncio.Task] = set()  # referencias para que Python no borre las tareas a mitad de camino


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Al arrancar: trazas, base vectorial, Redis y checkpointer. Al apagar: cierra todo."""
    iniciar_trazas()
    await asyncio.to_thread(rag.iniciar_base)  # carga los documentos sin bloquear el event loop
    Path(settings.checkpoints_db).parent.mkdir(parents=True, exist_ok=True)
    app.state.redis = Redis.from_url(settings.redis_url, decode_responses=True)
    async with AsyncSqliteSaver.from_conn_string(settings.checkpoints_db) as checkpointer:
        app.state.grafo = construir_grafo(checkpointer)
        app.state.jobs = JobStore(app.state.redis)
        yield
    await app.state.redis.aclose()


app = FastAPI(title="Intelligence System", version="1.0", lifespan=lifespan)


def en_segundo_plano(job_id: str, entrada) -> None:
    tarea = asyncio.create_task(ejecutar(app.state.grafo, app.state.jobs, job_id, entrada))
    tareas_en_curso.add(tarea)
    tarea.add_done_callback(tareas_en_curso.discard)


@app.post("/tasks", response_model=TareaCreada, status_code=202)
async def crear_tarea(tarea: TareaIn):
    job_id = uuid.uuid4().hex
    await app.state.jobs.crear(job_id, tarea.consulta)
    en_segundo_plano(job_id, entrada_nueva(tarea.consulta))
    return TareaCreada(job_id=job_id, estado=Estado.PENDING)


@app.get("/tasks/{job_id}", response_model=TareaEstado)
async def ver_tarea(job_id: str):
    tarea = await app.state.jobs.obtener(job_id)
    if tarea is None:
        raise HTTPException(404, "No existe ese job_id")
    return tarea


@app.post("/tasks/{job_id}/approve", response_model=TareaCreada, status_code=202)
async def aprobar_tarea(job_id: str, aprobacion: Aprobacion):
    tarea = await app.state.jobs.obtener(job_id)
    if tarea is None:
        raise HTTPException(404, "No existe ese job_id")
    if tarea.estado != Estado.WAITING_APPROVAL:
        raise HTTPException(409, f"La tarea no está esperando aprobación (estado: {tarea.estado.value})")
    await app.state.jobs.actualizar(job_id, Estado.RUNNING)  # evita que se apruebe dos veces
    en_segundo_plano(job_id, entrada_reanudar(aprobacion.aprobado, aprobacion.comentario))
    return TareaCreada(job_id=job_id, estado=Estado.RUNNING)


@app.get("/health")
async def health():
    return {"ok": True, "llm": settings.llm_provider, "redis": await app.state.redis.ping()}
