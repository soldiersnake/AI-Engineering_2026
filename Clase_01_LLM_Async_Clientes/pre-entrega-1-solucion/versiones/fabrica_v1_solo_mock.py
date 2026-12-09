"""fabrica.py · VERSIÓN 1 (temporal): solo existe el cliente mock.

Es la que se escribe en vivo en el Paso 4, para poder correr main.py
antes de tener los clientes reales de OpenAI y Anthropic.
En el Paso 7 se reemplaza por la versión 2 (fabrica.py, la definitiva).

Para usarla: copiá este contenido en fabrica.py (en la raíz del proyecto).
"""

from cliente_mock import MockClient


def crear_cliente():
    # Siempre devuelve el mock: todavía no hay otros clientes
    return MockClient()


async def generar_con_reintentos(cliente, messages, params):
    # Por ahora sin reintentos: solo pide la respuesta y la devuelve
    return await cliente.generate(messages, params)
