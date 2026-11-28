---
name: hotfix-monthly-metrics
description: >-
  Genera el resumen mensual de hotfixes productivos desde el canal Slack del
  workflow de solicitudes de hotfix, con métricas de volumen, resolución, squads,
  plataforma y severidad. Publica en el canal de resumen mensual y envía copia por DM. Usar cuando el
  usuario pida "resumen mensual de hotfixes", "métricas de HF", dry-run del
  reporte, o mantener/ejecutar el job del día 1 de cada mes.
---

# Hotfix Monthly Metrics

## Objetivo

Producir el resumen mensual de solicitudes de hotfix del flujo Slack de Mobile Core:

1. Relevar mensajes de `<CANAL_HOTFIX_SOLICITUDES>`
2. Clasificar por **último estado del hilo**
3. Armar el reporte con la plantilla acordada
4. Publicar en el canal de resumen + copia por DM
5. Dejar el detalle de auditoría **en el hilo** del mensaje principal

## Canales y IDs

Resolver desde `rules/teams/mobile-core/project-context.mdc` → "Recursos del equipo" (o su `.local.mdc`). Si falta alguno, preguntarlo.

| Rol | Canal | ID |
|-----|-------|-----|
| Fuente de datos | `<CANAL_HOTFIX_SOLICITUDES>` | `<CHANNEL_ID_HOTFIX_SOLICITUDES>` |
| Publicación del resumen | `<CANAL_HOTFIX_RESUMEN>` | `<CHANNEL_ID_HOTFIX_RESUMEN>` |
| Copia dry-run / operador | DM del operador que ejecuta la skill | — |
| Fuera de métricas (escalamiento / pruebas) | `<CANAL_HOTFIX_EXCLUIDO>` | `<CHANNEL_ID_HOTFIX_EXCLUIDO>` |

**No publicar** en canales de liderazgo ni otros canales salvo pedido explícito.

Excluir siempre `<CANAL_HOTFIX_EXCLUIDO>` del reporte productivo. El resumen mensual se publica **solo** en `<CANAL_HOTFIX_RESUMEN>`.

## Corte de datos (importante)

- **Ignorar todo mensaje anterior a `<FECHA_CORTE_HOTFIX>`** (los datos previos son pruebas del workflow; no van a resúmenes productivos ni al YTD).
- El primer mes productivo es el que empieza en esa fecha; el primer envío real es el día 1 del mes siguiente.

## Automation programada

| Campo | Valor |
|-------|-------|
| Nombre sugerido | `HF monthly metrics summary` |
| Trigger | Día **1** de cada mes a las **09:00 ART** (`0 12 1 * *` UTC) |
| Qué reporta | Mes calendario **anterior** |
| Destinos | `<CHANNEL_ID_HOTFIX_RESUMEN>` + DM del owner |
| Herramienta | Slack MCP |

Cómo verificar que funciona sin spamear canales sensibles:

1. Confirmar membresía en `<CHANNEL_ID_HOTFIX_RESUMEN>` (lectura OK)
2. Revisar **Runs** de la Automation en Cursor
3. La copia por DM siempre confirma ejecución aunque el post al canal falle

## Qué cuenta como solicitud

Mensaje del workflow/bot con título tipo:

```text
Solicitud de Hotfix — HF-...
```

Campos útiles del mensaje: Squad, App, Microapp, Plataforma, Severidad, Usuarios afectados, Impacto, Estado.

## Regla de estado final

Tomar el **último estado** publicado en el hilo:

| Prioridad de interpretación (último gana) | Estado |
|-------------------------------------------|--------|
| Terminal éxito con Jira | `TICKET CREADO` |
| Aprobado sin ticket | `APROBADO` |
| Rechazado | `RECHAZADO` |
| Escalado | `PENDIENTE APROBACIÓN` |
| En triage | `EN ANÁLISIS` |
| Recién creado | `SOLICITADO` |

### Opción A (mantener separada)

En el Snapshot:

- **Solicitados** — total del mes
- **Aprobados (final)** — último estado `APROBADO` **o** `TICKET CREADO`
- **Ticket Jira creado** — llegó a `TICKET CREADO` (subconjunto / métrica aparte)
- **Rechazados (final)** — último estado `RECHAZADO`
- **Pendientes aprobación** — último estado `PENDIENTE APROBACIÓN`

Así se ve el gap: aprobados vs. tickets efectivamente creados.

## Métricas del reporte

### Snapshot del mes

Solicitados, Aprobados, Ticket Jira creado, Rechazados, Pendientes, tasa aprobación, tasa rechazo.

### Por squad (mes)

Tabla: Squad × Solicitados / Aprobados / Rechazados / Pendientes.

### Plataforma y severidad

Conteos por `Android` / `iOS` / `Ambas` y por `Crítico` / `Alto` / `Medio`.

### Tickets Jira del mes

Listar keys con hipervínculo:

```text
https://<ORG>.atlassian.net/browse/<PROYECTO_JIRA>-XXXX
```

### Acumulado YTD (desde `<FECHA_CORTE_HOTFIX>`)

Tabla con **filas = squads (+ Total)** y **columnas = Solicitados / Aprobados / Rechazados / Pendientes**.

### Detalle (solo en hilo)

| # | Fecha/hora | HF | Squad | Plataforma | Severidad | Estado final |
|---|------------|----|-------|------------|-----------|--------------|

En Estado final, si hay ticket, usar hipervínculo al issue.

## Plantilla del mensaje principal

No incluir labels de versión (`v0.x`) ni `DRY-RUN` en productivo.

```text
**Resumen mensual de Hotfixes**
**{Mes YYYY}** · Fuente: `<CANAL_HOTFIX_SOLICITUDES>`

---

## :bar_chart: Snapshot del mes

| Métrica | Valor |
|---|---|
| :inbox_tray: Solicitados | **N** |
| :white_check_mark: Aprobados (final) | **N** |
| :ticket: Ticket Jira creado | **N** |
| :x: Rechazados (final) | **N** |
| :hourglass_flowing_sand: Pendientes aprobación | **N** |
| :chart_with_upwards_trend: Tasa aprobación | **X%** (a/s) |
| :chart_with_downwards_trend: Tasa rechazo | **Y%** (r/s) |

> Regla: **último estado del hilo**.

---

## :busts_in_silhouette: Por squad (mes)

| Squad | Solicitados | Aprobados | Rechazados | Pendientes |
|---|---|---|---|---|
| … | … | … | … | … |

---

## :iphone: Plataforma · :rotating_light: Severidad

**Plataforma**
- iOS → **N**
- Ambas → **N**
- Android → **N**

**Severidad**
- Crítico → **N**
- Alto → **N**
- Medio → **N**

---

## :ticket: Tickets Jira del mes

[<PROYECTO_JIRA>-XXXX](https://<ORG>.atlassian.net/browse/<PROYECTO_JIRA>-XXXX) · …

---

## :calendar: Acumulado {YYYY} (YTD hasta {mes abbr})

| Squad | :inbox_tray: Solicitados | :white_check_mark: Aprobados | :x: Rechazados | :hourglass_flowing_sand: Pendientes |
|---|---|---|---|---|
| … | … | … | … | … |
| **Total** | **N** | **N** | **N** | **N** |

---

:point_right: El **detalle línea a línea** va en el hilo de este mensaje.
```

Si el mes tiene **0** solicitudes, igual publicar el resumen en ceros con una nota breve.

## Workflow del agente

1. Determinar el mes a reportar (mes anterior, o el que indique el usuario).
2. Leer `<CANAL_HOTFIX_SOLICITUDES>` (`<CHANNEL_ID_HOTFIX_SOLICITUDES>`) en el rango del mes, con cutoff `>= <FECHA_CORTE_HOTFIX>`.
3. Para cada solicitud, leer el hilo y resolver estado final + ticket si existe.
4. Agregar métricas (snapshot, squad, plataforma, severidad, YTD, tickets).
5. Preguntar destino si es dry-run:
   - Default dry-run: **solo DM** del operador
   - Productivo: canal `<CHANNEL_ID_HOTFIX_RESUMEN>` + DM
6. Publicar mensaje principal → reply en hilo con detalle.
7. No postear en canales no listados.

## Relacionado

Flujo de intake/aprobación de hotfixes (workflow Slack): canal `<CANAL_HOTFIX_SOLICITUDES>`, botones En análisis / Solicitar aprobación / Aprobar / Rechazar / Crear ticket Jira.
