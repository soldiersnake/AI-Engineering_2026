# spec-02 · El formulario (`schemas.py`)

**Estado:** IMPLEMENTADO
<!-- PENDIENTE → APROBADO (lo cambia el profesor) → IMPLEMENTADO (lo cambia el agente) -->

**Paso del plan:** 2 · **Archivos que toca:** `schemas.py`

## Qué se hace
El contrato de datos: 3 campos que el modelo tiene que completar, validados como con Zod.

## Criterios de aceptación
- [x] Reemplazar el contenido por `AnalisisTecnico` con `tecnologias` (lista no vacía), `nivel_de_criticidad` (baja, media o alta) y `resumen_tecnico`.
- [x] La verificación da bien: crear uno con criticidad `"urgente"` tiene que dar `ValidationError`.
- [x] Cada bloque del código nuevo tiene su comentario en español simple (`AGENTS.md`).

## Fuera de este paso
Todo lo de los otros pasos de `PLAN.md`.

## Commit sugerido
```bash
git add schemas.py specs/spec-02.md PLAN.md
git commit -m "feat: formulario AnalisisTecnico con Pydantic (spec-02)"
```
El contrato de datos: 3 campos que el modelo tiene que completar, validados como con Zod.
