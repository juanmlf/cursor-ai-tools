# Status por iniciativa — referencia

Detalle de la tabla de story points a horas y del conteo de días. Si algo choca con `SKILL.md`, manda `SKILL.md`.

## Tabla de story points a horas

Antes de convertir estimaciones a horas, buscar una tabla usable. Una tabla usable asigna a cada valor de story point **un solo número de horas**. Una tabla con rangos (`hasta 2 hs`, `de 2 a 4 hs`, `16–40`) no es usable: no elegir mínimo, máximo ni punto medio.

### Dónde buscar (en este orden)

Detenerse en la primera tabla usable. En el informe, decir de qué archivo salió.

1. Rules del proyecto en el workspace actual: `.cursor/rules/`, `.claude/rules/` y `rules/` (incluidas `rules/teams/<equipo>/`). En esas carpetas leer, si existen, `project-context.mdc`, `project-context.local.mdc`, `jira-standards.mdc`, `jira-standards.local.mdc` y un archivo dedicado como `tabla-estimacion.mdc`.
2. Rules de equipo instaladas por este repo: `~/.cursor/rules/` y las rutas del repo clonado a las que apunten esos archivos (seguir el symlink). Incluir `project-context.mdc`, `project-context.local.mdc`, `jira-standards.mdc` y `jira-standards.local.mdc`.
3. Un archivo dedicado, si está, por ejemplo `.cursor/rules/tabla-estimacion.mdc` o `rules/teams/<equipo>/tabla-estimacion.mdc`.

Las corridas siguientes buscan en las mismas ubicaciones, incluidas las de guardado.

### Si no hay tabla usable

No calcular horas. No adivinar un valor a partir de `resources/tablaEstimacion.txt`.

Preguntar:

> No encontré una tabla usable de story points a horas en las rules del proyecto o del equipo. Definí **un** valor de horas (un solo número, no un rango) para cada story point que uses. No calculo horas hasta que confirmes esa tabla.

Se puede ofrecer `resources/tablaEstimacion.txt` como ejemplo. Ese archivo usa rangos. Aunque se ofrezca, el usuario tiene que confirmar un número de horas por cada story point. No convertir los rangos.

Si la tabla existe pero falta un valor que aparece en un ticket, pedir ese valor antes de convertir ese ticket.

### Guardado

Cuando el usuario defina la tabla, mostrar un preview y pedir confirmación explícita antes de escribir. No escribir nada sin ese OK.

Dónde guardar (nunca dentro de la carpeta de la skill; nunca bajo `~/.agent-skills-data/`):

- Si el workspace o las rules de equipo instaladas tienen `rules/teams/<equipo>/`, guardar en `rules/teams/<equipo>/project-context.local.mdc` bajo el encabezado `## Tabla de story points a horas`. Crear el `.local.mdc` si no existe. Ese archivo lo ignora git (`*.local.mdc`) y no vive en la carpeta de la skill, así que `npx skills update` no lo borra.
- Si no hay esa carpeta de equipo, guardar en `.cursor/rules/tabla-estimacion.mdc` del proyecto actual. Crear la carpeta si falta.

Formato: cada fila es un story point y un número de horas.

```markdown
## Tabla de story points a horas

| Story points | Horas |
|---|---|
| <valor> | <horas> |
```

## Conteo de días

Aplica a todo rango de fechas de esta skill (tiempo real de una tarea, días restantes del sprint y cualquier otro intervalo):

- Contar solo lunes a viernes.
- Incluir la fecha de inicio y la fecha de fin.
- Restar los feriados / días no laborables listados que caigan en esos días de semana.
- Horas = días hábiles × 8, salvo que las rules del equipo definan otra duración de jornada.

Ejemplo: una tarea iniciada el 2026-12-21 y cerrada el 2026-12-24 son 4 días hábiles = 32 h. El día de inicio cuenta.

Días hábiles restantes del sprint: desde la fecha de ejecución hasta la fecha de fin del sprint, ambas incluidas, con las mismas reglas de días de semana y feriados.
