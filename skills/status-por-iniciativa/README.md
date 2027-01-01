# `status-por-iniciativa`

**Tipo:** skill global (se instala para todos los equipos).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill status-por-iniciativa -g -a cursor
```

Esa instalación copia la carpeta de la skill. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Analiza una o varias épicas y/o user stories a la fecha de ejecución y arma un informe de avance, desvíos, riesgos por miembro, motivos de atraso y carry over proyectado del sprint.

## Cuándo se activa

Cuando pedís el status de una iniciativa, el riesgo de un sprint, desvíos de estimación, carry over proyectado o un semáforo de épicas / user stories en curso.

## Requisitos

- MCP de Jira (o Trello / la herramienta donde estén las épicas y tareas) con lectura del tablero, changelog y comentarios.
- Tabla de story points a horas en las rules del proyecto o del equipo (un número de horas por story point, no un rango). Si falta, la skill la pide y no calcula hasta que la confirmes. Si falta un valor, lo pide; no inventa equivalencias. Detalle en [reference.md](reference.md).
- `resources/tablaEstimacion.txt` es solo un ejemplo de rangos; no se usa para calcular.
- Opcional: skill `calculo-fte` para capacidad real por miembro (reuniones, BAU, feriados). Si no está, usa factor de foco 0.7 y lo declara en el informe.

## Paso a paso

1. **Busca la tabla de story points a horas** en las rules del proyecto o del equipo. Si no hay una tabla usable, te pide un número de horas por cada story point, muestra preview y guarda solo con tu OK.
2. **Recolecta datos** de cada ticket de las iniciativas (estado, asignado, estimación, fechas de inicio/cierre, sprints, comentarios, bloqueos) y convierte estimaciones con esa tabla.
3. **Evalúa tareas terminadas:** tiempo real en días hábiles (lunes a viernes, inicio y fin incluidos, menos feriados) vs estimado; marca desfasadas y carry over previo.
4. **Proyecta pendientes:** días hábiles restantes desde la fecha de ejecución hasta el fin del sprint (ambas incluidas); trabajo restante vs capacidad por miembro, riesgo alto/medio/bajo y tareas que no entrarían.
5. **Lee motivos de atraso** en comentarios y evalúa propagación a pendientes (como inferencia).
6. **Estima carry over** en dos escenarios (sin rebalancear / rebalanceando) e impacto sobre la épica.
7. **Cubre iniciativas sin iniciar:** riesgos por demoras previas y opciones de paralelización.

## Qué genera

Informe en español con semáforo por iniciativa, tablas de desvíos y riesgo por miembro, motivos con propagación, carry over proyectado y hasta 5 acciones sugeridas.

## Límites

- Solo lectura: no modifica ni comenta tickets sin que lo pidas.
- Diferencia hechos del tablero de inferencias (propagación, remanentes asumidos).
- No juzga personas: presenta carga y riesgo como situación del plan.
- No convierte story points con la tabla de rangos empaquetada. Si falta la tabla del equipo, no calcula horas.
- Dónde se guarda la tabla, después de preview y confirmación: si hay `rules/teams/<equipo>/`, en `rules/teams/<equipo>/project-context.local.mdc` bajo `## Tabla de story points a horas` (se crea el `.local.mdc` si falta; git lo ignora). Si no hay carpeta de equipo, en `.cursor/rules/tabla-estimacion.mdc` del proyecto. Nunca dentro de la carpeta de la skill ni bajo `~/.agent-skills-data/`. `npx skills update` no borra esas ubicaciones.
- Conteo de días: lunes a viernes, inicio y fin incluidos, menos feriados listados. Ejemplo: 2026-12-21 a 2026-12-24 = 4 días hábiles = 32 h. Los días restantes del sprint van de la fecha de ejecución al fin del sprint, ambos incluidos.
