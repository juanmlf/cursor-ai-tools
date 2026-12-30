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
- `resources/tablaEstimacion.txt` para convertir estimaciones a horas. Si falta un valor, la skill lo pide; no inventa equivalencias.
- Opcional: skill `calculo-fte` para capacidad real por miembro (reuniones, BAU, feriados). Si no está, usa factor de foco 0.7 y lo declara en el informe.

## Paso a paso

1. **Recolecta datos** de cada ticket de las iniciativas (estado, asignado, estimación, fechas de inicio/cierre, sprints, comentarios, bloqueos) y convierte estimaciones con `tablaEstimacion.txt`.
2. **Evalúa tareas terminadas:** compara tiempo real vs estimado, marca desfasadas y carry over previo.
3. **Proyecta pendientes:** trabajo restante vs capacidad por miembro, riesgo alto/medio/bajo y tareas que no entrarían.
4. **Lee motivos de atraso** en comentarios y evalúa propagación a pendientes (como inferencia).
5. **Estima carry over** en dos escenarios (sin rebalancear / rebalanceando) e impacto sobre la épica.
6. **Cubre iniciativas sin iniciar:** riesgos por demoras previas y opciones de paralelización.

## Qué genera

Informe en español con semáforo por iniciativa, tablas de desvíos y riesgo por miembro, motivos con propagación, carry over proyectado y hasta 5 acciones sugeridas.

## Límites

- Solo lectura: no modifica ni comenta tickets sin que lo pidas.
- Diferencia hechos del tablero de inferencias (propagación, remanentes asumidos).
- No juzga personas: presenta carga y riesgo como situación del plan.
