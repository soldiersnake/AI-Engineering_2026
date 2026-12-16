# AI Engineering · Material de clases

Repositorio con el material para dictar el curso **AI Engineering** de Coderhouse: slides, guía del profesor, demos, ejercicios y la solución de referencia de cada pre-entrega.

Es genérico: sirve para cualquier comisión del curso.

## El curso en una línea

En 8 módulos se construye, de a una pieza por semana, un **“Intelligence System”**: un sistema en Python que habla con LLMs (OpenAI y Anthropic), responde con documentos propios (RAG), usa agentes que colaboran entre sí y se expone con una API lista para producción.

**Stack:** Python 3.12 · asyncio · Pydantic · SDKs de OpenAI y Anthropic · LangChain (LCEL) · ChromaDB · Pinecone · LangGraph · FastAPI · Redis · Arize Phoenix / LangSmith

## Clases

| Clase | Tema | Pre-entrega | Carpeta |
|---|---|---|---|
| 01 | Conexión y abstracción de LLMs (asyncio + cliente unificado) | PE1 · Cliente de LLM robusto y asíncrono | `Clase_01_LLM_Async_Clientes/` |
| 02 | Encadenamiento lógico: orquestación con LangChain (LCEL) | PE2 · Pipeline de procesamiento validado | `Clase_02_LangChain_LCEL/` |
| 03 | Persistencia de datos y bases vectoriales (embeddings, ChromaDB) | PE3 · Sistema de recuperación semántica local (RAG) | `Clase_03_Embeddings_ChromaDB/` |
| 04 | Escalabilidad documental: RAG avanzado y Pinecone | PE4 · Sistema RAG escalable en la nube | `Clase_04_RAG_Pinecone/` |
| 05 | Razonamiento autónomo: agentes con LangGraph | PE5 · Agente cíclico con memoria persistente | `Clase_05_Agentes_LangGraph/` |
| 06 | Sistemas multi-agente: colaboración y especialización | PE6 · Orquestador multi-agente | `Clase_06_MultiAgente_Produccion/` |
| — | Módulo 7 · Producción: observabilidad, costos y despliegue *(sin clase en vivo; se presenta al final de la clase 06)* | PE7 · API de producción y monitoreo | — |
| — | Módulo 8 · Capstone *(sin clase en vivo)* | Entrega final · Intelligence System | `Entrega_Final_Intelligence_System/` |

Cada pre-entrega se apoya en la anterior. La entrega final integra todo en un solo repositorio que se levanta con un comando.

## Qué hay en cada carpeta de clase

Todas siguen la misma estructura:

| Archivo / carpeta | Para qué | ¿Se comparte con alumnos? |
|---|---|---|
| `README.md` | Resumen de la clase: objetivos, agenda y archivos | — |
| `Clase_NN_Slides_Coderhouse.pptx` / `.pdf` | Presentación con la plantilla de Coderhouse | Sí, después de la clase (incluye las soluciones) |
| `Clase_NN_Slides.pdf` | La misma presentación, versión genérica | Opcional |
| `Clase_NN_Guia_Profesor.pdf` | Guía paso a paso: qué decir, comandos, código para copiar y qué hace cada parte | No |
| `EJERCICIOS.md` | Consignas de los ejercicios y tabla de errores y arreglos (si la clase lo tiene) | Sí, sin la tabla de arreglos |
| `demo-clase/` | Ejemplos cortos que se muestran en vivo | Sí |
| `demo-clase/extra/` | Demos de más, para leer en casa o si sobra tiempo (desde la clase 02) | Sí |
| `ejercicios/alumno/` | Ejercicios para resolver | Sí |
| `ejercicios/profesor/` | Los mismos ejercicios con pistas (`🐛 BUG` / `✅ ARREGLO`) | No |
| `ejercicios/solucion/` | Soluciones comentadas | Después de la clase |
| `pre-entrega-N-solucion/` | Solución de referencia de la pre-entrega (lo que se construye en vivo) | Después de la fecha de entrega |
| `pre-entrega-N-solucion/SPEC.md`, `PLAN.md`, `AGENTS.md` y `.opencode/skills/` | Archivos para construir la pre-entrega con un agente de IA (desde la clase 02, ver abajo) | Sí |

En la raíz:

- `Guia_Python_para_devs_TS.pdf`: Python explicado para quien viene de TypeScript/Node (instalación en Windows, venv, asyncio, Pydantic). **Se puede compartir con los alumnos.** Además, las slides de cada clase incluyen tablas de equivalencias TypeScript → Python.

## Trabajar con IA (desde la clase 02)

Desde la clase 02, cada pre-entrega se puede construir con un agente de IA (OpenCode u otro) a partir de 4 archivos:

| Archivo | Qué responde | En una obra sería… |
|---|---|---|
| `SPEC.md` | ¿Qué construimos? | Los planos de la casa |
| `PLAN.md` | ¿En qué orden? Pasos chicos, cada uno con su verificación | El cronograma de la obra |
| `AGENTS.md` | ¿Cómo se escribe el código? (simple y comentado, para alumnos) | El reglamento de la obra |
| `.opencode/skills/` | `@spec`, `@plan`, `@spec-paso N`, `@spec-implement N`, `@testear` | Las instrucciones de cada oficio |

El agente hace **un paso del plan por vez**: escribe su spec (`specs/spec-NN.md`), espera a que el profesor la apruebe, la implementa, la verifica, sugiere el commit y para. Así, si algo falla, se sabe en qué paso fue. Para usarlo en otro proyecto, alcanza con copiar `AGENTS.md` y la carpeta `.opencode/`.

## Entrega final resuelta

`Entrega_Final_Intelligence_System/` es una solución de referencia de la entrega final: un asistente de incidentes técnicos con RAG (ChromaDB), agentes con supervisor (LangGraph), aprobación humana, API asíncrona (FastAPI + Redis), memoria persistente y trazas (Arize Phoenix). Se levanta con `docker compose up --build` y su `README.md` explica la arquitectura con diagramas. **No se comparte con los alumnos** antes de la entrega.

## Cómo correr el código

Cada proyecto es independiente y tiene su propio `requirements.txt`.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env      # completar las API keys
python main.py
```

**macOS / Linux:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Si PowerShell no deja activar el entorno: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## API keys y seguridad

- Las demos usan las APIs de **OpenAI** y **Anthropic**. Son de pago por uso: una clase cuesta centavos, pero hay que cargar crédito (mínimo 5 USD) en cada plataforma.
- Las keys van **solo** en archivos `.env`, que nunca se suben (están en el `.gitignore`). Cada proyecto trae un `.env.example` con las variables necesarias, sin valores.
- Para practicar sin keys ni costo, los proyectos traen un cliente de prueba: `LLM_PROVIDER=mock`.
- Si una key se sube por error, hay que revocarla en la web del proveedor y crear una nueva. Borrarla del repositorio no alcanza: queda en el historial.

## Convenciones

- Carpetas de clase: `Clase_NN_Tema` (dos dígitos, para que se ordenen bien).
- Todo el código es Python 3.12+, asíncrono (`async`/`await`) y con comentarios en español.
- No se manda `temperature` a OpenAI ni a Anthropic: los modelos nuevos de OpenAI solo aceptan el valor por defecto (1) y la API de Anthropic ya no lo acepta.
- Los modelos de LLM se configuran en el `.env` (`OPENAI_MODEL`, `ANTHROPIC_MODEL`), nunca en el código. Conviene verificar antes de cada clase que sigan vigentes.
