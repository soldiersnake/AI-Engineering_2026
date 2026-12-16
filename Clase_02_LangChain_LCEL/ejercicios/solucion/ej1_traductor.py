"""Ejercicio · FindTheBug: el traductor que no traduce  (SOLUCIÓN)

Los 2 errores eran:
  1. El diccionario mandaba "frase", pero el prompt espera {texto}.
     Regla: las claves del diccionario se llaman IGUAL que los huecos del prompt.
  2. Faltaba el parser al final. Sin él, la cadena devuelve un objeto AIMessage
     y no el texto. Regla: si querés texto, terminá la cadena con StrOutputParser().
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("Traducí al {idioma}: {texto}")
modelo = FakeListChatModel(responses=["Hello, how are you?"])

cadena = prompt | modelo | StrOutputParser()  # ✅ con parser: devuelve texto


async def main():
    # ✅ la clave "texto" coincide con el hueco {texto} del prompt
    resultado = await cadena.ainvoke({"idioma": "inglés", "texto": "Hola, ¿cómo estás?"})
    print(resultado)  # Hello, how are you?


if __name__ == "__main__":
    asyncio.run(main())
