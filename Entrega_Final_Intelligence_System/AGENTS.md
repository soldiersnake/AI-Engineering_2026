# Reglas del proyecto (para el agente de IA)

Este proyecto es para alumnos que están aprendiendo. El código tiene que ser **simple y fácil de leer**.

- Python 3.12+, async (`async def` / `await`), Pydantic para los datos.
- LangChain con LCEL: `prompt | modelo | parser`.
- Comentarios y mensajes **en español**, cortos, explicando el *para qué*.
- Funciones cortas. Nada de clases o patrones que no hagan falta.
- No agregues dependencias que no estén en `requirements.txt` sin avisar.
- Nunca escribas API keys en el código: se leen del `.env` con `config.py`.
- Los tests usan modelos falsos (sin gastar tokens) y se corren con `python -m pytest -v`.
- Antes de programar, leé `SPEC.md`. Si algo no está claro en la spec, preguntá en vez de inventar.
