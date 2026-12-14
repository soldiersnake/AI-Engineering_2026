"""Demo extra 4 · Plan B: si un modelo falla, usá otro

QUÉ HACE: le pide la respuesta a un modelo principal. Si ese modelo da error,
prueba automáticamente con un modelo de respaldo. El usuario no se entera.
    Entra:   {"tema": "la entropía"}
    Modelo principal:  ❌ falla (simulamos el error de temperature de la clase 01)
    Sale:    la respuesta del modelo de respaldo

Como un restaurante que se quedó sin carne: te ofrece pollo en vez de cerrar la cocina.

    with_retry()     → vuelve a intentar con el MISMO modelo (sirve si el error es pasajero)
    with_fallbacks() → prueba con OTRO modelo (sirve si el modelo no funciona)

Correr:  python 04_plan_b.py
"""

import asyncio

from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda


def modelo_que_falla(_mensaje):
    """Simula un modelo roto: siempre tira error (como OpenAI con temperature=0.5)."""
    print("⚠️  El modelo principal falló → usando el de respaldo")
    raise RuntimeError("Unsupported value: 'temperature' does not support 0.5 with this model")


# El modelo principal (falso, siempre falla). En la vida real: ChatOpenAI(...)
modelo_principal = RunnableLambda(modelo_que_falla)

# El modelo de respaldo (falso, funciona). En la vida real: ChatAnthropic(...)
modelo_respaldo = FakeListChatModel(responses=["La entropía es cuánto desorden hay: tu cuarto siempre tiende a desordenarse."])

# with_fallbacks: "si el principal falla, probá con estos, en orden"
modelo = modelo_principal.with_fallbacks([modelo_respaldo])

cadena = ChatPromptTemplate.from_template("Explicá {tema} en una oración.") | modelo | StrOutputParser()


async def main():
    respuesta = await cadena.ainvoke({"tema": "la entropía"})
    print("Respuesta:", respuesta)


if __name__ == "__main__":
    asyncio.run(main())
