"""Trazas con Arize Phoenix: cada llamada al LLM, cada agente y cada búsqueda queda registrada."""

import logging

from app.config import settings

log = logging.getLogger("observabilidad")


def iniciar_trazas() -> None:
    if not settings.phoenix_collector_endpoint:
        log.info("Trazas desactivadas (falta PHOENIX_COLLECTOR_ENDPOINT)")
        return
    from phoenix.otel import register

    # auto_instrument=True: instrumenta LangChain/LangGraph solo (OpenInference)
    register(
        project_name=settings.phoenix_project_name,
        endpoint=settings.phoenix_collector_endpoint,
        auto_instrument=True,
    )
    log.info("🔭 Trazas enviándose a Phoenix: %s", settings.phoenix_collector_endpoint)
