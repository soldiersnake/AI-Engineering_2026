# spec-03 · El prompt (`chain.py`, archivo nuevo)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 3 · **Archivos que toca:** `chain.py`

## Qué se hace
La plantilla con las instrucciones (system) y el hueco {texto} (human).

## Criterios de aceptación
- [x] Un `ChatPromptTemplate` con un mensaje *system* (las instrucciones) y uno *human* con el hueco `{texto}`.
- [x] La verificación da bien: `python -c "from chain import prompt; print(prompt.invoke({'texto': 'Redis no responde'}).to_string())"` → muestra los 2 mensajes.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add chain.py specs/spec-03.md PLAN.md
git commit -m "feat: prompt de la cadena (spec-03)"
```
La plantilla con las instrucciones (system) y el hueco {texto} (human).
