"""Crea el LLM y los embeddings según el .env (como la fábrica de la clase 01)."""

import logging

from langchain_core.embeddings import DeterministicFakeEmbedding

from app.config import settings

log = logging.getLogger("modelos")


def crear_llm():
    """Devuelve el chat model del proveedor elegido, o None si es 'mock'."""
    if settings.llm_provider == "openai":
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
    if settings.llm_provider == "anthropic":
        from langchain_anthropic import ChatAnthropic

        return ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key)
    if settings.llm_provider == "mock":
        return None  # los agentes usan reglas simples en vez de un LLM
    raise ValueError(f"LLM_PROVIDER desconocido: {settings.llm_provider}")


def crear_embeddings():
    """Embeddings de OpenAI si hay key; si no, unos falsos (sirven para probar, no buscan por significado)."""
    if settings.openai_api_key:
        from langchain_openai import OpenAIEmbeddings

        return OpenAIEmbeddings(model=settings.embeddings_model, api_key=settings.openai_api_key), "openai"
    log.warning("Sin OPENAI_API_KEY: uso embeddings FALSOS (la búsqueda no entiende el significado)")
    return DeterministicFakeEmbedding(size=256), "fake"
