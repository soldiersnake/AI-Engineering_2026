"""Demo extra 3 · Cadena en secuencia: del producto al tweet

QUÉ HACE: escribe la descripción de un producto y después la resume en un tweet.
El resultado del paso 1 es la entrada del paso 2: el orden importa.
    Entra:   {"producto": "termo de acero 1 litro"}
    Paso 1:  "Termo de acero que mantiene el café caliente 12 horas y el agua fría 24."
    Paso 2:  "Frío 24 h o calor 12 h, donde vayas 🧊☕"

Como una fábrica de autos: el que pinta necesita que antes alguien haya armado el chasis.
(En la Demo 2 las tareas iban A LA VEZ; acá van UNA DESPUÉS DE LA OTRA.)

Correr:  python 03_secuencia.py
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

parser = StrOutputParser()

# PASO 1: escribir la descripción del producto
descripcion = (
    ChatPromptTemplate.from_template("Escribí una descripción de 1 oración para: {producto}")
    | FakeListChatModel(responses=["Termo de acero que mantiene el café caliente 12 horas y el agua fría 24."])
    | parser
)

# PASO 2: resumir la descripción en un tweet (su prompt espera el hueco {descripcion})
tweet = (
    ChatPromptTemplate.from_template("Resumí esto en un tweet corto con un emoji: {descripcion}")
    | FakeListChatModel(responses=["Frío 24 h o calor 12 h, donde vayas 🧊☕"])
    | parser
)

# El paso 1 devuelve un TEXTO, pero el paso 2 espera un DICCIONARIO {"descripcion": ...}.
# La lambda (una función de una línea, como una arrow function de JS) hace ese cambio.
# LangChain convierte cualquier función en una pieza de la cadena.
cadena = descripcion | (lambda texto: {"descripcion": texto}) | tweet


async def main():
    entrada = {"producto": "termo de acero 1 litro"}
    print("Paso 1 · descripción:", await descripcion.ainvoke(entrada))
    print("Paso 2 · tweet:      ", await cadena.ainvoke(entrada))


if __name__ == "__main__":
    asyncio.run(main())
