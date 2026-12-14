"""Ejercicio · FindTheBug: el traductor que no traduce

Esta cadena debería imprimir SOLO el texto traducido, por ejemplo:
    Hello, how are you?

Pero tiene 2 errores. Corré el archivo, leé el error y arreglalos.
Correr:  python ej1_traductor.py
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Traducí al {idioma}: {texto}")
modelo = FakeListChatModel(responses=["Hello, how are you?"])

cadena = prompt | modelo


async def main():
    resultado = await cadena.ainvoke({"idioma": "inglés", "frase": "Hola, ¿cómo estás?"})
    print(resultado)


if __name__ == "__main__":
    asyncio.run(main())
