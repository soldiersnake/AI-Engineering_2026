"""Demo extra 5 · Streaming: la respuesta de a pedacitos

QUÉ HACE: en vez de esperar la respuesta completa, la muestra a medida que llega,
como escribe ChatGPT.
    Entra:   {"tema": "la entropía"}
    Sale:    "La entropía es..." apareciendo de a poco en la terminal

Como ver una serie en streaming en vez de descargar la película entera:
empezás a ver al instante.

Es el mismo streaming de la clase 01. Allá lo programamos a mano con yield en cada cliente;
acá es un "botón" que ya trae cualquier cadena: astream en vez de ainvoke.

Correr:  python 05_streaming.py
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Modelo falso que manda la respuesta letra por letra (sleep: espera 0.03 s entre letras)
modelo = FakeListChatModel(
    responses=["La entropía es cuánto desorden hay: tu cuarto siempre tiende a desordenarse."],
    sleep=0.03,
)

cadena = ChatPromptTemplate.from_template("Explicá {tema} en una oración.") | modelo | StrOutputParser()


async def main():
    # astream devuelve los pedacitos a medida que llegan (async for = for await de JS)
    async for pedazo in cadena.astream({"tema": "la entropía"}):
        print(pedazo, end="", flush=True)  # end="": no salta de línea · flush: lo muestra ya
    print()


if __name__ == "__main__":
    asyncio.run(main())
