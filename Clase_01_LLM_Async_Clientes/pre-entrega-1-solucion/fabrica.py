"""Fábrica de clientes (patrón Factory) + reintentos ante errores."""

import asyncio

import anthropic
import openai

from base import BaseLLMClient
from cliente_anthropic import AnthropicClient
from cliente_mock import MockClient
from cliente_openai import OpenAIClient
from config import settings
from schemas import ModelResponse


def crear_cliente() -> BaseLLMClient:
    """Mira LLM_PROVIDER en el .env y devuelve el cliente que corresponde."""
    proveedor = settings.llm_provider

    if proveedor == "openai":
        if not settings.openai_api_key:
            raise ValueError("Falta OPENAI_API_KEY en el .env")
        return OpenAIClient()

    if proveedor == "anthropic":
        if not settings.anthropic_api_key:
            raise ValueError("Falta ANTHROPIC_API_KEY en el .env")
        return AnthropicClient()

    if proveedor == "mock":
        return MockClient()

    raise ValueError(f"Proveedor desconocido: {proveedor}. Usá openai, anthropic o mock")


# Errores "temporales": vale la pena esperar y volver a intentar
ERRORES_TEMPORALES = (
    openai.RateLimitError,  # 429: demasiados pedidos
    openai.APIConnectionError,  # problema de red (incluye timeouts del SDK)
    anthropic.RateLimitError,
    anthropic.APIConnectionError,
    TimeoutError,  # nuestro propio timeout
)


async def generar_con_reintentos(cliente, messages, params, intentos=3) -> ModelResponse | None:
    """Pide la respuesta; si hay un error temporal, espera y reintenta. Nunca rompe el programa."""
    for intento in range(1, intentos + 1):
        try:
            async with asyncio.timeout(30):  # si tarda más de 30 s, cortamos
                return await cliente.generate(messages, params)

        except ERRORES_TEMPORALES as error:
            print(f"⚠️  Error temporal ({type(error).__name__}). Intento {intento} de {intentos}")
            if intento < intentos:
                espera = 2**intento  # 2, 4 segundos... (backoff exponencial: cada vez esperamos el doble)
                await asyncio.sleep(espera)

        except (openai.APIError, anthropic.APIError) as error:
            # Ej.: API key inválida. Reintentar no sirve: avisamos y seguimos
            print(f"❌ Error del proveedor: {type(error).__name__}: {error}")
            return None

    print("❌ No hubo respuesta después de varios intentos")
    return None
