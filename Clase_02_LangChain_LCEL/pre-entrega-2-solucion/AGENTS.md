# Reglas del proyecto (para el agente de IA)

Este proyecto es para **alumnos que están aprendiendo**. El profesor tiene que poder explicar cada línea en clase.
Por eso, lo más importante es que el código sea **simple, corto y fácil de leer**.

## Cómo trabajar

1. Antes de programar, leé `SPEC.md` (qué hay que hacer) y `PLAN.md` (en qué orden).
2. Hacé **un paso del plan por vez**. Al terminar, corré su verificación y pará: no sigas sin que te lo pidan.
3. Si algo de la spec no está claro, **preguntá** en vez de inventar.

## Cómo escribir el código

- Python 3.12+, async (`async def` / `await`), Pydantic para los datos, LangChain con LCEL (`prompt | modelo | parser`).
- **Lo más simple que funcione.** Nada de clases, patrones, decoradores ni dependencias que la spec no pida.
- Funciones cortas (menos de 30 líneas), con nombres claros en español.
- Nada de "trucos": si una línea hace muchas cosas, partila en varias.
- Nunca escribas API keys en el código: se leen del `.env` con `config.py`.

## Cómo comentar (obligatorio)

- **Un comentario arriba de cada bloque** que diga qué hace y para qué, en una frase corta.
- Cada función lleva un docstring de una línea.
- Español simple, sin jerga. Si usás un término técnico, explicalo en el mismo comentario.
- Si hay algo parecido en JavaScript/TypeScript, mencionalo (los alumnos vienen de JS).
- Numerá los bloques cuando siguen un orden (`# 1) PROMPT`, `# 2) MODELO`...).

Ejemplo del estilo que buscamos:

```python
# 1) PROMPT: arma el mensaje que le mandamos al modelo.
#    {texto} es un hueco que se completa al llamar a la cadena (como `${texto}` en JS).
prompt = ChatPromptTemplate.from_messages([...])
```

## Tests

- Usan modelos falsos (`RunnableLambda` o `FakeListChatModel`): **nunca** gastan tokens.
- Se corren con `python -m pytest -v`.
