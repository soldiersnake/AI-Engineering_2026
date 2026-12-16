# Clase 02 · Encadenar pasos con LangChain (+ specs con IA)

LangChain en 3 piezas (**prompt | modelo | parser**), salidas validadas con Pydantic y cómo trabajar con un agente de IA a partir de una **spec**.

## Qué hay en esta carpeta

| Carpeta / archivo | Qué es | ¿Se comparte con los alumnos? |
|---|---|---|
| `Clase_02_Slides_Coderhouse.pptx` / `.pdf` | Deck con la plantilla de Coderhouse (43 slides) | Sí, el PDF después de la clase |
| `Clase_02_Slides.pdf` | Deck genérico (41 slides) | Opcional |
| `Clase_02_Guia_Profesor.pdf` | Guía paso a paso: qué decir, comandos, plan B y preguntas probables | **No** |
| `demo-clase/` | Demo 1 (primera cadena) y Demo 2 (paralelo) | Sí |
| `demo-clase/extra/` | Material extra para casa: 03 secuencia, 04 plan B (`with_fallbacks`), 05 streaming (`astream`) | Sí |
| `ejercicios/alumno/` | #FindTheBug sin pistas | Sí, durante la clase |
| `ejercicios/profesor/` | El mismo ejercicio con 🐛 BUG / ✅ ARREGLO | **No** |
| `ejercicios/solucion/` | Solución comentada | Sí, después del ejercicio |
| `Guia_OpenCode_Gratis.pdf` | Guía rápida con capturas: crear la cuenta, instalar OpenCode, conectarlo y elegir un modelo gratis | Sí |
| `kit-opencode/` | Todo lo de OpenCode para copiar y pegar en la pre-entrega 2: `AGENTS.md`, `SPEC.md`, `PLAN.md` (sin marcar) y `.opencode/skills/` | Sí |
| `pre-entrega-2-solucion/` | La pre-entrega resuelta, con `SPEC.md`, `PLAN.md`, `AGENTS.md` y las skills de OpenCode | La spec, el plan, `AGENTS.md` y las skills sí; el código, después de la entrega |

## Cómo correr las demos y el ejercicio

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install langchain-core
python demo-clase/01_primera_cadena.py
python demo-clase/02_paralelo.py
python demo-clase/extra/03_secuencia.py   # extras: también 04_plan_b.py y 05_streaming.py
python ejercicios/alumno/ej1_traductor.py
```

Las demos usan un modelo **falso** (`FakeListChatModel`): no hace falta key ni gastar tokens.

## Agenda (120 min)

| Min | Bloque | Slides |
|---|---|---|
| 0–10 | Repaso y qué construimos hoy | 1–7 |
| 10–35 | LangChain en 3 piezas + 2 demos | 8–16 |
| 35–45 | #FindTheBug y solución | 17–18 |
| 45–55 | Break | 19 |
| 55–75 | Trabajar con IA: spec, plan y reglas | 20–27 |
| 75–105 | Construimos la pre-entrega paso a paso | 28–34 |
| 105–120 | Pre-entrega, rúbrica y cierre | 35–43 |

## Trabajar con IA: los 4 archivos

| Archivo | Qué responde | En una obra sería… |
|---|---|---|
| `SPEC.md` | ¿Qué construimos? | Los planos de la casa |
| `PLAN.md` | ¿En qué orden, paso a paso y con qué verificación? | El cronograma de la obra |
| `AGENTS.md` | ¿Cómo se escribe el código? (simple y comentado, para alumnos) | El reglamento de la obra |
| `.opencode/skills/` | ¿Cómo se hace cada tarea? | Las instrucciones de cada oficio |

Las skills se usan escribiendo `@nombre` en OpenCode, en este orden:

| Skill | Qué hace |
|---|---|
| `@spec` | Escribe `SPEC.md` (qué hace el programa) a partir de una idea. No programa. |
| `@plan` | Lee la spec y escribe `PLAN.md`: pasos chicos, cada uno con su verificación. Conviene conversarlo antes en **modo Plan** (Tab en OpenCode) y escribirlo en **modo Build**. No programa. |
| `@spec-paso N` | Escribe `specs/spec-NN.md`: la spec de **un** paso, con criterios de aceptación y `Estado: PENDIENTE`. No programa. |
| *(vos)* | Revisás la spec y, si está bien, cambiás a `Estado: APROBADO`. |
| `@spec-implement N` | Si la spec está `APROBADO`, implementa **solo** ese paso, con código simple y comentado, verifica los criterios, la deja en `IMPLEMENTADO` y **sugiere el commit** con su descripción. Si no está aprobada, no hace nada. |
| *(vos)* | Hacés el commit con el mensaje sugerido y seguís con `@spec-paso` del paso siguiente. |
| `@testear` | Escribe un test por cada caso de prueba de la spec y los corre. |

Para usarlas en la pre-entrega 2: copiá **todo el contenido de `kit-opencode/`** dentro del proyecto (ojo: `.opencode/` es una carpeta oculta en Windows). Para otro proyecto alcanza con `.opencode/` y `AGENTS.md`.
