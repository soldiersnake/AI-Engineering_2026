"""Estado de cada tarea en Redis: un "hash" por job (job:<id>) con su estado y su resultado."""

import json
from datetime import datetime, timezone

from redis.asyncio import Redis

from app.schemas import Estado, Resultado, TareaEstado


class JobStore:
    def __init__(self, redis: Redis):
        self.redis = redis

    async def crear(self, job_id: str, consulta: str) -> None:
        await self.redis.hset(f"job:{job_id}", mapping={
            "estado": Estado.PENDING.value,
            "consulta": consulta,
            "creado": datetime.now(timezone.utc).isoformat(),
        })

    async def actualizar(self, job_id: str, estado: Estado, **extra) -> None:
        """Cambia el estado. Los extras (resultado, pregunta, error) se guardan como JSON."""
        datos = {"estado": estado.value}
        for clave, valor in extra.items():
            datos[clave] = json.dumps(valor, ensure_ascii=False)
        await self.redis.hset(f"job:{job_id}", mapping=datos)

    async def obtener(self, job_id: str) -> TareaEstado | None:
        datos = await self.redis.hgetall(f"job:{job_id}")
        if not datos:
            return None
        cargar = lambda k: json.loads(datos[k]) if k in datos else None  # noqa: E731
        resultado = cargar("resultado")
        return TareaEstado(
            job_id=job_id,
            estado=Estado(datos["estado"]),
            consulta=datos["consulta"],
            pregunta_aprobacion=cargar("pregunta") if datos["estado"] == Estado.WAITING_APPROVAL.value else None,
            resultado=Resultado(**resultado) if resultado else None,
            error=cargar("error"),
        )
