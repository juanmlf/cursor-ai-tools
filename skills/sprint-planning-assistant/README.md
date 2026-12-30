# `sprint-planning-assistant`

**Tipo:** skill global (se instala para todos los equipos). Toma la configuración concreta del equipo activo.

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill sprint-planning-assistant -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/`; esas rules siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Guía al Engineering Manager por un flujo de sprint planning de 9 pasos, ejecutando cada operación en Jira (y Slack al cierre) con confirmación previa: sprint, roadmap, BAU, soporte productivo, métricas mensuales, capacidad, objetivo del sprint y comunicación al equipo.

## Cuándo se activa

Cuando pedís preparar un sprint, hacer sprint planning, configurar un sprint nuevo o correr el flujo de planning.

## Requisitos

- MCP de Atlassian autenticado. Opcional: MCP de Slack (Paso 9) y acceso a la planilla de días libres.
- Equipo activo con `project-context.mdc` y `jira-standards.mdc`. Lo que la skill usa de ahí: sitio y cloudId de Jira, proyecto, formato de nombre de sprint, board ID, custom fields, tareas BAU, catálogo de labels BAU, tickets de referencia, jerarquía de épicas, promedios de capacidad, fuente de días libres y canal de Slack.
- Si algún dato no está en las rules, la skill lo pregunta en el paso correspondiente.

## Paso a paso

1. **Sprint objetivo:** confirma si el sprint existe (y obtiene su `sprintId`) o lo crea vía API con el formato y board del equipo.
2. **Roadmap y refinamiento:** lee las iniciativas planificadas para el sprint, verifica o crea sus épicas, carga tickets de refinamiento y avisa si una iniciativa comprometida no tiene tickets (si se difiere, actualiza "Sprint planeado").
3. **Tareas BAU:** clona o crea las BAU recurrentes y les asigna exactamente un label del catálogo del equipo. Excluye la revisión de tickets productivos.
4. **Tickets DER / ROOT:** pregunta si hay soporte productivo y arma los borradores con el ticket de referencia del equipo.
5. **Métricas mensuales:** si el sprint incluye la primera semana del mes, propone crear la tarea de métricas.
6. **Capacidad y carryover:** en una sola consulta al sprint anterior muestra SP finalizados/carryover por persona, detalle del carryover y capacidad ajustada por días off.
7. **Promedios de capacidad:** recalcula los promedios históricos (metodología "Paso 8.5" del equipo) y muestra la variación antes de escribir.
8. **Objetivo del sprint:** agrupa tickets por épica según la jerarquía estratégica (`Ready to deploy` → Salida a Producción, `Spike` → Investigación, resto → Desarrollo Completo; BAU nunca entra) y lo publica en Jira tras tu OK.
9. **Comunicación:** ofrece publicar el objetivo en el canal de Slack del equipo, con preview y aprobación.

## Qué genera

Sprint configurado en Jira (tickets, labels, goal), actualización de capacidad y roadmap en `project-context.local.mdc` (archivo del equipo que git ignora) y, si lo pedís, un mensaje en Slack.

## Límites

- Nunca crea ni edita sin mostrar el borrador y recibir aprobación.
- Escribe datos de personas, IDs o roadmap solo en `project-context.local.mdc` (no versionado), nunca en el archivo público.
