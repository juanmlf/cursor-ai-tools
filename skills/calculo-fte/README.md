# `calculo-fte`

**Tipo:** skill global (se instala para todos los equipos).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill calculo-fte -g -a cursor
```

Esa instalación copia la carpeta de la skill. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Calcula el FTE y la capacidad de un sprint de Jira y valida si cada miembro puede cumplir las tareas asignadas o si hay sobrecarga, contemplando reuniones del calendar, BAU y días no laborables.

## Cuándo se activa

Cuando pedís calcular FTE, capacidad del sprint, carga del equipo o detectar sobrecarga por persona.

## Requisitos

- MCP de Jira con lectura del tablero.
- Opcional: MCP de Google Calendar u Outlook Calendar para contar reuniones.
- Tabla de story points a horas en las rules del proyecto o del equipo (un número de horas por story point, no un rango). Si falta, la skill la pide y no calcula hasta que la confirmes. Detalle en [reference.md](reference.md).
- `resources/tablaEstimacion.txt` es solo un ejemplo de rangos; no se usa para calcular.
- `resources/mapperUsuarios.txt` (local, gitignored): mapeo Jira → correo. Copiar desde `resources/mapperUsuarios.template.txt` y completar con datos del equipo.

## Paso a paso

1. **Valida argumentos:** `id tablero` y `nombre de sprint` (obligatorios); `calendar usado`, `bau` y `días no laborables` (opcionales).
2. **Busca la tabla de story points a horas** en las rules del proyecto o del equipo. Si no hay una tabla usable, te pide un número de horas por cada story point, muestra preview y guarda solo con tu OK.
3. **Obtiene el sprint** y calcula días laborables (lunes a viernes, inicio y fin incluidos, menos feriados) y tiempo bruto (× 8 hs, salvo otra jornada en las rules del equipo).
4. **Lee tickets del sprint**, convierte estimaciones con esa tabla y agrupa por miembro (sin doblar epics/subtareas).
5. **Si hay calendar**, suma reuniones aceptadas por correo del mapper (máx. la jornada por día laborable).
6. **Aplica BAU**, calcula tiempo restante / excedido y utilización por miembro.
7. **Lista tickets sin asignar y sin estimar**, y arma el resumen del equipo.

## Qué genera

Resumen en español por miembro (FTE correcto o excedido, tareas, reuniones, BAU, utilización) más tickets pendientes de asignar o estimar y una conclusión del equipo.

## Límites

- No modifica tickets ni calendarios; es solo lectura.
- Sin calendar o sin mapper completo, continúa con 0 hs de reuniones y lo declara.
- El mapper con correos reales no se versiona: solo el template va al repo.
- No convierte story points con la tabla de rangos empaquetada. Si falta la tabla del equipo, no calcula horas de tickets.
- Dónde se guarda la tabla, después de preview y confirmación: si hay `rules/teams/<equipo>/`, en `rules/teams/<equipo>/project-context.local.mdc` bajo `## Tabla de story points a horas` (se crea el `.local.mdc` si falta; git lo ignora). Si no hay carpeta de equipo, en `.cursor/rules/tabla-estimacion.mdc` del proyecto. Nunca dentro de la carpeta de la skill ni bajo `~/.agent-skills-data/`. `npx skills update` no borra esas ubicaciones.
- Conteo de días: lunes a viernes, inicio y fin incluidos, menos feriados listados. Ejemplo: 2026-12-21 a 2026-12-24 = 4 días hábiles = 32 h.
