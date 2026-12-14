"""Configuración: todo sale del .env (nada de keys ni nombres de modelos en el código)."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Proveedor del LLM: openai | anthropic | mock (mock no necesita key)
    llm_provider: str = "mock"
    openai_api_key: SecretStr | None = None
    openai_model: str = "gpt-6-luna"
    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-haiku-5-5"
    embeddings_model: str = "text-embedding-3-small"  # solo si hay OPENAI_API_KEY

    # Infraestructura
    redis_url: str = "redis://localhost:6379/0"
    checkpoints_db: str = "data/checkpoints.db"  # memoria del grafo (sobrevive reinicios)
    chroma_dir: str = "data/chroma"  # base vectorial del RAG
    docs_dir: str = "docs"  # documentos de la base de conocimiento

    # Observabilidad (Arize Phoenix). Vacío = sin trazas.
    phoenix_collector_endpoint: str = ""
    phoenix_project_name: str = "intelligence-system"


settings = Settings()
