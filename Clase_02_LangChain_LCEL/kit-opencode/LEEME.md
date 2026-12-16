# Kit OpenCode · Pre-entrega 2

Todo lo necesario para construir la pre-entrega 2 con **OpenCode**, en vivo.

## Qué hay acá

| Archivo | Para qué sirve |
|---|---|
| `AGENTS.md` | Las **reglas** del proyecto: código simple, comentado en español, con los nombres del plan |
| `SPEC.md` | **Qué** tiene que hacer el programa |
| `PLAN.md` | **En qué orden** se construye: 8 pasos, cada uno con su verificación |
| `.opencode/skills/` | Las skills `@spec`, `@plan`, `@implementar` y `@testear` |

> `.opencode` empieza con punto: si no lo ves en el explorador, activá "Elementos ocultos".

## Cómo usarlo

1. Copiá la carpeta de la **pre-entrega 1** como `pre-entrega-2`.
2. Pegá **todo el contenido de esta carpeta** (incluido `.opencode/`) dentro de `pre-entrega-2`. No hace falta copiar este `LEEME.md`.
3. Abrí la terminal en `pre-entrega-2` y corré `opencode`.
4. Pedile los pasos de a uno:

```
@implementar paso 1
@implementar paso 2
...
@testear
```

Después de cada paso: mirá el archivo, mostrá los comentarios y corré la verificación.

## Si querés mostrar el flujo completo desde cero

Borrá `SPEC.md` y `PLAN.md` antes del paso 2 de arriba, y empezá con:

```
@spec Quiero un extractor que reciba un texto técnico y devuelva tecnologías, criticidad y resumen, validado con Pydantic
@plan
```

Ojo: así la spec y el plan pueden salir distintos a los de la solución. Para la clase conviene usar los de este kit.
