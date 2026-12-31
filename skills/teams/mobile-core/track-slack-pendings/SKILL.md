---
name: track-slack-pendings
description: >-
  Chequea y consolida pedidos pendientes del EM / Mobile Core en Slack
  (menciones, canales, DMs/GDMs) y mantiene el registro must-track en
  docs/mobile-core/pendientes-slack.md. Usar cuando el usuario pide
  "pendientes", "pedidos pendientes", "chequeo de Slack", "qué me deben",
  "análisis de las últimas N semanas", o cuando pide agregar/guardar un
  pendiente a partir de un link de Slack.
---

# Track Slack Pendings — Mobile Core

## Objetivo

Mantener un inventario accionable de **pedidos abiertos** hacia el EM (usuario de la skill) y/o el equipo Mobile Core, combinando:

1. **Barrido fresco de Slack** (ventana temporal que indique el usuario; default: últimas 2 semanas)
2. **Registro must-track** en un documento dedicado (no mezclar con contexto de proyecto)

No crear tickets Jira ni enviar mensajes a Slack salvo que el usuario lo pida explícitamente.

## Fuentes (orden fijo)

| # | Fuente | Path / ID | Rol |
|---|---|---|---|
| 1 | Registro de pendientes | `docs/mobile-core/pendientes-slack.md` | Must-track + historial; **leer siempre primero** |
| 2 | Slack (MCP) | Workspace del usuario (`slack_search_public_and_private`, `slack_read_thread`, `slack_read_channel`) | Hallazgos frescos |
| 3 | Contexto de proyecto (solo referencia) | `rules/teams/mobile-core/project-context.mdc` (+ `.local.mdc`) | Stack, canales base, contactos — **nunca** guardar pendientes ahí |

### Identidad y anclas Slack

Resolver estos valores desde `rules/teams/mobile-core/project-context.mdc` (o su `.local.mdc`). Si faltan, preguntarlos y ofrecer guardarlos en el `.local.mdc`:

- **Usuario:** el EM — `<SLACK_USER_ID_EM>`
- **Canal equipo:** `<CANAL_EQUIPO>` — `<CHANNEL_ID_EQUIPO>`
- **Canal pedidos:** `<CANAL_PEDIDOS>` — `<CHANNEL_ID_PEDIDOS>`
- Ampliar a GDMs, DMs, canales temporales del equipo, trackers de pedidos, y hilos must-track del doc

## Cuándo aplicar

| Pedido del usuario | Modo |
|---|---|
| "pendientes" / "chequeo Slack" / "últimas N semanas" | **Chequeo** — barrido + consolidar |
| "agregá / guardá este pendiente" + link Slack (o descripción) | **Registro** — actualizar el md |
| "cerrá / resolví este pendiente" | **Cierre** — mover a Cerrados en el md |
| "pasame los pendientes" (sin pedir canvas) | Lista clara en chat; canvas solo si el volumen lo justifica o lo piden |

## Reglas duras

1. **Desacople:** los pendientes viven solo en `docs/mobile-core/pendientes-slack.md`. No editar `project-context.mdc` para guardar pendientes. Antes de crear o actualizar ese archivo, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).
2. **Must-track primero:** todo chequeo debe incluir los ítems Abiertos del doc, aunque el barrido Slack no los re-encuentre.
3. **No inventar:** si un hilo no tiene respuesta o el estado es ambiguo, marcarlo abierto / watch; no asumir cierre.
4. **Sin Jira automático:** chequeo ≠ crear tickets. Ofrecer crear Jira solo al final si el usuario quiere.
5. **Consentimiento Slack:** búsquedas private/DM usan `slack_search_public_and_private` (el usuario ya autorizó este flujo).
6. **Skill Slack Search:** seguir el skill de búsqueda Slack (keywords + filters + NL; no usar `AND`/`OR` booleanos).

---

## Modo A — Chequeo

Ejecutar en orden.

### A1. Leer el registro

Abrir `docs/mobile-core/pendientes-slack.md`. Si no existe, crearlo con la estructura de abajo; antes de crearlo, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports). Extraer todos los ítems con estado **Abierto** (tabla + detalles). Anotar permalinks y ETAs.

### A2. Definir ventana

- Si el usuario dice "últimas dos semanas" / "N días" → calcular `after:YYYY-MM-DD` con la fecha de hoy del contexto.
- Si no especifica → default **14 días**.

### A3. Barrido Slack (paralelo)

Correr en paralelo, ventana `after:`:

1. Menciones al EM: keywords `["<@SLACK_USER_ID_EM>"]`, sort `timestamp` desc; paginar si hace falta.
2. Pedidos semánticos: `with:<@SLACK_USER_ID_EM>` + NL *"open requests or pending decisions for <nombre del EM> or Mobile Core"*.
3. Canales clave: `<CANAL_EQUIPO>`, `<CANAL_PEDIDOS>`, y canales/tmp citados en must-track.
4. Releer **cada permalink Abierto** del doc con `slack_read_thread` / `slack_read_channel` para ver si hubo avance o cierre.

Profundizar hilos donde:

- El EM fue mencionado y **no respondió**, o dijo "me lo llevo" / "lo reviso" sin cierre
- Hay pregunta explícita, pedido de ETA, OK, acceso, review o owner
- Un tercero re-pingea el mismo tema

Descartar ruido: bots de alerta, buenos días, calendar, anuncios ya cerrados en el mismo hilo.

### A4. Consolidar

Unificar must-track + hallazgos nuevos. Por cada ítem abierto:

| Campo | Contenido |
|---|---|
| Tema | Título corto |
| Prioridad | alta / media / baja (impacto + antigüedad + ball en el EM/Core) |
| Ball | Quién debe mover (EM/Core, Data, externo, etc.) |
| Próximo paso | Acción concreta |
| Dónde + link | Canal + permalink Slack si existe |
| Desde | Fecha / ventana |

Clasificar aparte: **En curso / casi cerrado** y **Cerrados en la ventana**.

### A5. Entregar

- Respuesta en chat: lista priorizada, directa, en español si el usuario escribe en español.
- Incluir **siempre** los must-track del doc (aunque ya los haya visto).
- Canvas opcional para análisis profundos / muchas filas; si se usa canvas, no reemplazar el resumen corto en chat (evitar confusión).
- Ofrecer: actualizar el md con hallazgos nuevos, o crear Jira — solo si el usuario quiere.

### A6. Actualizar el registro (si hubo novedades)

Antes de crear o actualizar `docs/mobile-core/pendientes-slack.md`, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).

Tras el chequeo, si hay ítems nuevos claros o cambios de estado:

- Agregar filas a Must-track o mover a Cerrados
- Refrescar `Última actualización: YYYY-MM-DD`
- No borrar detalle histórico sin pedirlo; al cerrar, mover a sección Cerrados con fecha

---

## Modo B — Registrar un pendiente (pedido del usuario)

Cuando el usuario pasa un link Slack o describe un pendiente a guardar:

Antes de crear o actualizar `docs/mobile-core/pendientes-slack.md`, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).

1. Si hay link: parsear `archives/C…/p…` → `channel_id` + `message_ts` (insertar `.` en el ts: `p1792605583572159` → `1792605583.572159`).
2. Leer el hilo completo (`slack_read_thread`) y contexto del canal si hace falta.
3. Agregar fila en la tabla Must-track + sección `### Detalle — …` con accionables concretos.
4. Confirmar en chat en 1–2 líneas (qué quedó guardado).

Si el pendiente es **interno** (sin hilo Slack), igual registrarlo en el md con permalink `—` y notas claras.

---

## Modo C — Cerrar un pendiente

Antes de actualizar `docs/mobile-core/pendientes-slack.md`, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).

1. Ubicar el ítem en el md.
2. Confirmar en Slack si hace falta que realmente cerró.
3. Mover a **Cerrados** con fecha y nota breve; quitar de Must-track (o marcar Estado = Cerrado y luego archivar).

---

## Formato del registro (`pendientes-slack.md`)

Mantener esta estructura:

```markdown
# Pendientes Slack — Mobile Core
…intro desacople…
Última actualización: YYYY-MM-DD

## Must-track (incluir siempre hasta cerrar)
| Estado | Tema | Canal | Permalink | Notas |
| Abierto | … | … | … | … |

### Detalle — <Tema> (…)
- accionables numerados / contexto

## Cómo mantener este doc
…

## Cerrados / casi cerrados
| Ítem | Nota |
```

---

## Ejemplos de disparadores

- "Necesito un chequeo de temas pendientes en Slack"
- "Análisis profundo de las últimas dos semanas"
- "Pasame los pendientes"
- "Esto también debería ser un pedido: \<link Slack\>"
- "Agregar un pendiente: <descripción breve>"

## Anti-patrones

- Guardar pendientes dentro de `project-context.mdc` u otras rules de stack/Jira
- Entregar solo el barrido fresco e **olvidar** el must-track del md
- Crear Jira / responder en Slack sin que lo pidan
- Usar un canvas como única entrega sin resumen en chat
- Marcar cerrado porque "hubo meet" sin evidencia de resolución en el hilo o confirmación del usuario

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Dentro de un repo, correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo. Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después, volver a chequear.
3. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
4. Si el archivo ya está versionado (`git ls-files --error-unmatch <ruta>`), decir que la línea en `.gitignore` no alcanza porque git lo sigue registrando, y que para sacarlo del índice hace falta `git rm --cached <ruta>`. No correrlo sin confirmación.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.
