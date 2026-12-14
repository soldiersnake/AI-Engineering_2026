"""Mini script de prueba: analiza un log de error y muestra el JSON.

Correr:  python main.py
Cambiá LLM_PROVIDER en el .env (mock | openai | anthropic) y volvé a correr.
"""

import asyncio
import logging

from chain import process_text

logging.basicConfig(level=logging.INFO, format="%(levelname)s  %(message)s")

TEXTO = """
ERROR 503 en /api/pedidos: la API en FastAPI no responde en horario pico.
Redis devuelve timeouts y PostgreSQL llegó al máximo de conexiones (100/100).
Los clientes no pueden pagar.
"""


async def main():
    resultado = await process_text(TEXTO)
    if resultado:
        print(resultado.model_dump_json(indent=2))  # el objeto validado, como JSON


if __name__ == "__main__":
    asyncio.run(main())
