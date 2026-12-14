"""Ejercicio · FindTheBug: el traductor que no traduce  (VERSIÓN PROFESOR)

Esta cadena debería imprimir SOLO el texto traducido:  Hello, how are you?
Tiene 2 errores. Las pistas están marcadas con 🐛 BUG y ✅ ARREGLO.
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.prompts import ChatPromptTemplate

# ✅ ARREGLO 2: importar el parser
# from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template("Traducí al {idioma}: {texto}")
modelo = FakeListChatModel(responses=["Hello, how are you?"])

# 🐛 BUG 2: falta el parser. Sin él, el resultado es un objeto AIMessage(content='Hello...'),
#           no un texto limpio. Se ve recién cuando arreglás el bug 1.
# ✅ ARREGLO 2: cadena = prompt | modelo | StrOutputParser()
cadena = prompt | modelo


async def main():
    # 🐛 BUG 1: el prompt tiene el hueco {texto}, pero le mandamos la clave "frase".
    #           Error: KeyError "Input to ChatPromptTemplate is missing variables {'texto'}"
    #           Decir: "las claves del diccionario tienen que llamarse igual que los huecos del prompt".
    # ✅ ARREGLO 1: {"idioma": "inglés", "texto": "Hola, ¿cómo estás?"}
    resultado = await cadena.ainvoke({"idioma": "inglés", "frase": "Hola, ¿cómo estás?"})
    print(resultado)


if __name__ == "__main__":
    asyncio.run(main())
