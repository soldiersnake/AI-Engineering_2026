"""Manda 5 consultas a la vez a la API y espera a que terminen (aprueba las que piden aprobación).

Correr (con la API levantada):  python scripts/prueba_carga.py
Después, mirá las trazas en Phoenix: http://localhost:6006
"""

import asyncio
import time

import httpx

API = "http://localhost:8000"
CONSULTAS = [
    "La API de pagos en FastAPI devuelve 503 y los clientes no pueden pagar",
    "Redis da timeouts desde que agregamos un KEYS * en el código",
    "El contenedor de Docker se reinicia en bucle en el entorno de prueba",
    "PostgreSQL llegó al máximo de conexiones en horario pico",
    "¿Qué hago si un deploy de prueba falla porque el puerto está en uso?",
]


async def una_consulta(cliente: httpx.AsyncClient, consulta: str) -> str:
    job = (await cliente.post(f"{API}/tasks", json={"consulta": consulta})).json()
    job_id = job["job_id"]
    while True:  # polling: preguntamos el estado cada medio segundo
        await asyncio.sleep(0.5)
        tarea = (await cliente.get(f"{API}/tasks/{job_id}")).json()
        if tarea["estado"] == "WAITING_APPROVAL":
            print(f"⏸️  {job_id[:8]} pide aprobación → apruebo")
            await cliente.post(f"{API}/tasks/{job_id}/approve", json={"aprobado": True, "comentario": "ok"})
        elif tarea["estado"] in ("DONE", "FAILED"):
            return f"{tarea['estado']:6} · {job_id[:8]} · {consulta[:50]}"


async def main():
    inicio = time.perf_counter()
    async with httpx.AsyncClient(timeout=120) as cliente:
        resultados = await asyncio.gather(*(una_consulta(cliente, c) for c in CONSULTAS))
    print("\n".join(resultados))
    print(f"5 consultas en {time.perf_counter() - inicio:.1f} s")


if __name__ == "__main__":
    asyncio.run(main())
