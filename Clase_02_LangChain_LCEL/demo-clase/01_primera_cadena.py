"""Demo 1 · Mi primera cadena: un "explicador"

QUÉ HACE: le das un tema y te devuelve una explicación de una oración.
    Entra:  {"tema": "la entropía"}
    Sale:   "La entropía es cuánto desorden hay: ..."

Primero corremos cada pieza por separado para VER qué hace cada una,
y después las unimos con | en una cadena.

Como una cafetería:
    prompt = tomar el pedido   ·   modelo = la barista   ·   parser = servirlo en la taza

Correr:  python 01_primera_cadena.py
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 1) PROMPT: un mensaje con un hueco {tema} (como un template literal de JS: `Explicá ${tema}`)
prompt = ChatPromptTemplate.from_template("Explicá {tema} en una oración, para un chico de 10 años.")

# 2) MODELO: falso, gratis y sin key. Siempre responde lo mismo (como el mock de la clase 01)
modelo = FakeListChatModel(responses=["La entropía es cuánto desorden hay: tu cuarto siempre tiende a desordenarse."] * 2)
# Para usar uno real, descomentá UNA línea (necesitás la key en el .env):
# from langchain_openai import ChatOpenAI;        modelo = ChatOpenAI(model="gpt-6-luna")
# from langchain_anthropic import ChatAnthropic;  modelo = ChatAnthropic(model="claude-haiku-5-5")

# 3) PARSER: de la respuesta del modelo se queda solo con el texto
parser = StrOutputParser()


async def main():
    entrada = {"tema": "la entropía"}

    # ----- Pieza por pieza: así vemos qué sale de cada una -----
    mensaje = await prompt.ainvoke(entrada)
    print("1) El PROMPT arma el mensaje:")
    print("  ", mensaje.to_string(), "\n")

    respuesta = await modelo.ainvoke(mensaje)
    print("2) El MODELO responde con un objeto (AIMessage), no con un texto:")
    print("  ", repr(respuesta)[:90], "...\n")

    texto = await parser.ainvoke(respuesta)
    print("3) El PARSER saca solo el texto:")
    print("  ", texto, "\n")

    # ----- Lo mismo, en una sola línea: la CADENA -----
    # El | es la cinta transportadora: lo que sale de una pieza entra en la siguiente
    cadena = prompt | modelo | parser
    print("Todo junto con la cadena (prompt | modelo | parser):")
    print("  ", await cadena.ainvoke(entrada))


if __name__ == "__main__":
    asyncio.run(main())
