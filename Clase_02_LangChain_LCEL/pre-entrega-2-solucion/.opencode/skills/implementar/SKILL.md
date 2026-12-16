---
name: implementar
description: Implementa UN paso de PLAN.md por vez, siguiendo SPEC.md y AGENTS.md, con código simple y comentado para alumnos. Usar como "@implementar paso N" o "@implementar el siguiente paso".
---

# Implementar un paso del plan

1. Leé `SPEC.md`, `PLAN.md` y `AGENTS.md` completos. Si falta `SPEC.md` o `PLAN.md`, pará y pedí que primero se use `@spec` o `@plan`.
2. Elegí el paso: el que pidió el usuario o, si no dijo, el primero sin marcar `[ ]`. **Hacé solo ese paso.**
3. Antes de escribir, contá en 2 líneas qué vas a hacer y en qué archivo.
4. Escribí el código **más simple** que cumpla el paso. Es para alumnos que están aprendiendo:
   - Usá **exactamente** los nombres de archivos, funciones y parámetros de la tabla "Nombres que hay que usar" de `PLAN.md`.
   - Sin clases, patrones ni dependencias que la spec no pida. Funciones cortas, nombres claros en español.
   - **Un comentario corto arriba de cada bloque** que explique qué hace y para qué, en español simple y sin jerga.
   - Un docstring arriba del archivo (qué tiene y en qué parte del flujo está) y uno de una línea en cada función.
   - Comentarios siguiendo la sección "Cómo comentar" de `AGENTS.md`.
   - Si hay algo parecido en JavaScript/TypeScript, mencionalo en el comentario.
   - Las keys siempre desde `config.py` / `.env`.
5. Antes de verificar, releé el archivo y chequeá: ¿cada bloque tiene su comentario? ¿se entiende leyendo solo los comentarios? Si no, completalos.
6. Corré la **verificación del paso** (está en `PLAN.md`) y mostrá lo que salió.
   - Si da bien: marcá el paso con `[x]` en `PLAN.md`.
   - Si da mal: explicá en una oración qué falló, arreglalo y volvé a verificar.
7. Terminá con un resumen de 3 líneas (qué archivo cambió, qué hace, cómo se verificó) y **pará**. No sigas con el próximo paso hasta que te lo pidan.
