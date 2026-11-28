# `hotfix-monthly-metrics`

**Tipo:** skill del equipo `mobile-core` (se instala con `./setup.sh --team mobile-core`).

## Para qué sirve

Produce el resumen mensual de solicitudes de hotfix a partir del canal de Slack donde corre el workflow de solicitudes: clasifica cada solicitud por el último estado de su hilo y publica métricas de volumen, aprobación, squads, plataforma, severidad, tickets creados y acumulado anual.

## Cuándo se activa

Cuando pedís el resumen mensual de hotfixes, métricas de HF, un dry-run del reporte, o mantener/ejecutar la automation del día 1 de cada mes.

## Requisitos

- MCP de Slack con acceso de lectura al canal fuente y de escritura al canal de resumen.
- `rules/teams/mobile-core/project-context.mdc` → "Recursos del equipo": `<CANAL_HOTFIX_SOLICITUDES>`, `<CANAL_HOTFIX_RESUMEN>`, `<CANAL_HOTFIX_EXCLUIDO>` (con sus IDs) y `<FECHA_CORTE_HOTFIX>`.
- Opcional: una Automation de Cursor programada el día 1 de cada mes.

## Paso a paso

1. **Mes a reportar:** el mes anterior, o el que indiques.
2. **Relevamiento:** lee las solicitudes del canal fuente en ese rango, ignorando todo lo previo a la fecha de corte y el canal excluido.
3. **Estado final:** por cada solicitud lee el hilo y toma el último estado (Ticket creado, Aprobado, Rechazado, Pendiente de aprobación, En análisis, Solicitado).
4. **Métricas:** snapshot del mes (aprobados y tickets creados por separado), por squad, plataforma, severidad, tickets del mes y acumulado anual.
5. **Destino:** en dry-run, solo DM al operador; en productivo, canal de resumen + DM.
6. **Publicación:** mensaje principal con la plantilla y el detalle línea por línea en el hilo.

## Qué genera

Un mensaje de resumen en Slack (más el detalle en el hilo) y una copia por DM.

## Límites

- No publica en canales que no estén configurados.
- No incluye datos anteriores a la fecha de corte.
