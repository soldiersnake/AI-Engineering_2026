# Clase 01 · Conexión y abstracción de LLMs

**Curso:** AI Engineering · Coderhouse
**Clase en vivo:** 2 h
**Pre-entrega 1:** cliente de LLM asíncrono (se construye en vivo en esta clase)

## Qué hay en la carpeta

| Archivo / carpeta | Para qué | ¿Se comparte con alumnos? |
|---|---|---|
| `Clase_01_Slides_Coderhouse.pptx` / `.pdf` | Deck con plantilla Coderhouse (39 slides) | Sí, después de la clase (trae las soluciones) |
| `Clase_01_Slides.pdf` | Versión genérica del deck (37 slides) | Opcional |
| `Guia_API_Keys_Claude_OpenAI.pdf` | Paso a paso con capturas para obtener las API keys de Anthropic y OpenAI, cargar crédito y guardarlas en el `.env` | Sí, antes de la clase |
| `Clase_01_Guia_Profesor.pdf` | **Tu guía paso a paso:** qué decir, comandos, código para copiar y qué hace cada parte | No |
| `demo-clase/` | 2 demos cortas de async (la 1 trae un bonus con PokeAPI) | Sí |
| `ejercicios/alumno/` | Ejercicios para resolver (con errores o TODO) | Sí |
| `ejercicios/profesor/` | Los mismos ejercicios con pistas `🐛 BUG` y `✅ ARREGLO` | No |
| `ejercicios/solucion/` | Soluciones comentadas | Después de la clase |
| `pre-entrega-1-solucion/` | Lo que se construye en vivo: la pre-entrega completa | Después de la fecha de entrega |
| `_version_anterior/` | Material de la primera versión (más avanzado), por si lo necesitás | No |

La guía de apoyo `../Guia_Python_para_devs_TS.pdf` explica Python desde TypeScript.

## Agenda (120 min)

| Min | Bloque | Slides |
|---|---|---|
| 0–10 | Bienvenida, proyecto del curso y qué instalar | 1–7 |
| 10–30 | ¿Por qué async? + tabla TypeScript → Python + 2 demos (con bonus PokeAPI) | 8–14 |
| 30–40 | #FindTheBug y solución | 15–16 |
| 40–50 | Break | 17 |
| 50–100 | Construimos la pre-entrega en vivo (con tabla del proyecto TypeScript → Python) | 18–29 |
| 100–110 | Ejercicio 2 y solución (o de tarea) | 30–31 |
| 110–120 | Pre-entrega, rúbrica y cierre | 32–39 |

## Cómo correr todo (Windows, PowerShell)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install openai anthropic pydantic pydantic-settings httpx

python demo-clase\01_sync_vs_async.py
python ejercicios\solucion\ej1_find_the_bug_solucion.py

cd pre-entrega-1-solucion
copy .env.example .env        # con LLM_PROVIDER=mock no hacen falta keys
python main.py
```
