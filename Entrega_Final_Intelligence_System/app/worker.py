"""Corre el grafo en segundo plano y va actualizando el estado del job en Redis.

La API no espera a los agentes: crea el job, lanza esta función con asyncio.create_task y responde al toque.
"""

import logging

from langgraph.types import Command

from app.jobs import JobStore
from app.schemas import Estado

log = logging.getLogger("worker")


async def ejecutar(grafo, jobs: JobStore, job_id: str, entrada) -> None:
    """Corre (o retoma) el grafo para un job. Nunca deja el job colgado: si falla, queda en FAILED."""
    config = {"configurable": {"thread_id": job_id}}  # el thread_id une el job con su memoria en el checkpointer
    try:
        await jobs.actualizar(job_id, Estado.RUNNING)
        salida = await grafo.ainvoke(entrada, config=config)

        if "__interrupt__" in salida:  # el grafo se pausó en el nodo de aprobación
            await jobs.actualizar(job_id, Estado.WAITING_APPROVAL, pregunta=salida["__interrupt__"][0].value)
            log.info("⏸️  Job %s esperando aprobación", job_id)
            return

        resultado = {
            "respuesta": salida.get("respuesta", ""),
            "analisis": salida.get("analisis"),
            "fuentes": salida.get("fuentes", []),
            "incidente": salida.get("incidente"),
            "pasos": [p for p in salida.get("pasos", []) if p != "supervisor"],
        }
        await jobs.actualizar(job_id, Estado.DONE, resultado=resultado)
        log.info("✅ Job %s terminado", job_id)
    except Exception as error:  # cualquier error: lo guardamos para que el cliente no espere para siempre
        log.exception("❌ Job %s falló", job_id)
        await jobs.actualizar(job_id, Estado.FAILED, error=f"{type(error).__name__}: {error}")


def entrada_nueva(consulta: str) -> dict:
    return {"consulta": consulta, "pasos": []}


def entrada_reanudar(aprobado: bool, comentario: str) -> Command:
    # Command(resume=...) es lo que devuelve interrupt() dentro del nodo de aprobación
    return Command(resume={"aprobado": aprobado, "comentario": comentario})
