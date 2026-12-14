"""Tests del sistema completo en modo mock: no gastan tokens ni necesitan Redis real.

Correr:  python -m pytest -v
"""

import asyncio
import time

import fakeredis
from fastapi.testclient import TestClient
from langgraph.checkpoint.memory import InMemorySaver

from app.grafo import construir_grafo
from app.jobs import JobStore
from app.schemas import Estado
from app.worker import ejecutar, entrada_nueva, entrada_reanudar

NO_CRITICA = "El contenedor de Docker se reinicia en el entorno de prueba"
CRITICA = "La API de pagos en FastAPI devuelve 503 y los clientes no pueden pagar"


def preparar():
    return construir_grafo(InMemorySaver()), JobStore(fakeredis.FakeAsyncRedis(decode_responses=True))


def test_consulta_normal_termina_con_respuesta_y_fuentes():
    async def caso():
        grafo, jobs = preparar()
        await jobs.crear("j1", NO_CRITICA)
        await ejecutar(grafo, jobs, "j1", entrada_nueva(NO_CRITICA))
        return await jobs.obtener("j1")

    tarea = asyncio.run(caso())
    assert tarea.estado == Estado.DONE
    assert tarea.resultado.respuesta
    assert tarea.resultado.fuentes  # el RAG encontró documentos
    assert tarea.resultado.pasos == ["investigador", "analista", "redactor"]
    assert tarea.resultado.incidente is None


def test_consulta_critica_pausa_y_sigue_al_aprobar():
    async def caso():
        grafo, jobs = preparar()
        await jobs.crear("j2", CRITICA)
        await ejecutar(grafo, jobs, "j2", entrada_nueva(CRITICA))
        pausada = await jobs.obtener("j2")
        await ejecutar(grafo, jobs, "j2", entrada_reanudar(True, "ok"))
        return pausada, await jobs.obtener("j2")

    pausada, final = asyncio.run(caso())
    assert pausada.estado == Estado.WAITING_APPROVAL
    assert "pregunta" in pausada.pregunta_aprobacion
    assert final.estado == Estado.DONE
    assert final.resultado.incidente.startswith("INC-")
    assert "aprobacion" in final.resultado.pasos


def test_consulta_critica_rechazada_no_abre_incidente():
    async def caso():
        grafo, jobs = preparar()
        await jobs.crear("j3", CRITICA)
        await ejecutar(grafo, jobs, "j3", entrada_nueva(CRITICA))
        await ejecutar(grafo, jobs, "j3", entrada_reanudar(False, "es una falsa alarma"))
        return await jobs.obtener("j3")

    final = asyncio.run(caso())
    assert final.estado == Estado.DONE
    assert final.resultado.incidente is None


def test_si_el_grafo_falla_el_job_queda_en_failed():
    class GrafoRoto:
        async def ainvoke(self, *args, **kwargs):
            raise RuntimeError("se cayó el proveedor")

    async def caso():
        jobs = JobStore(fakeredis.FakeAsyncRedis(decode_responses=True))
        await jobs.crear("j4", NO_CRITICA)
        await ejecutar(GrafoRoto(), jobs, "j4", entrada_nueva(NO_CRITICA))
        return await jobs.obtener("j4")

    tarea = asyncio.run(caso())
    assert tarea.estado == Estado.FAILED
    assert "se cayó el proveedor" in tarea.error


def test_api_completa(monkeypatch):
    """POST /tasks → WAITING_APPROVAL → POST /approve → DONE, a través de la API."""
    import app.main as api

    monkeypatch.setattr(api.Redis, "from_url", lambda *a, **k: fakeredis.FakeAsyncRedis(decode_responses=True))

    def esperar(cliente, job_id, estados):
        for _ in range(100):
            tarea = cliente.get(f"/tasks/{job_id}").json()
            if tarea["estado"] in estados:
                return tarea
            time.sleep(0.05)
        raise AssertionError(f"Timeout esperando {estados}: {tarea}")

    with TestClient(api.app) as cliente:
        assert cliente.post("/tasks", json={"consulta": "corta"}).status_code == 422  # Pydantic valida la entrada
        job_id = cliente.post("/tasks", json={"consulta": CRITICA}).json()["job_id"]
        assert esperar(cliente, job_id, {"WAITING_APPROVAL"})["pregunta_aprobacion"]
        assert cliente.post(f"/tasks/{job_id}/approve", json={"aprobado": True}).status_code == 202
        final = esperar(cliente, job_id, {"DONE", "FAILED"})
        assert final["estado"] == "DONE"
        assert cliente.post(f"/tasks/{job_id}/approve", json={"aprobado": True}).status_code == 409
        assert cliente.get("/tasks/no-existe").status_code == 404
