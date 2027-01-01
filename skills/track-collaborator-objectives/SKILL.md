---
name: track-collaborator-objectives
description: >-
  Guía al Engineering Manager, mes a mes, en el control de avance de los objetivos individuales
  ya seteados de un colaborador: recupera los objetivos vigentes (del registro local de la skill
  `set-collaborator-objectives`, o cargándolos manualmente si nunca se usó esa skill con este
  colaborador), coteja que no se hayan modificado en la plataforma de objetivos de la empresa,
  define y registra la base (baseline) de cada objetivo si todavía no está seteada, selecciona el
  mes cumplido a cargar, y por cada objetivo consulta el valor del mes (con su fuente: Jira,
  Confluence, doc, etc.), revisa el cumplimiento del accionable definido el mes anterior, y define
  el accionable para el próximo mes. Usar cuando el usuario pida hacer el seguimiento mensual,
  control mensual, check-in mensual, cargar el status/avance de objetivos de un colaborador,
  setear la base o baseline de un objetivo, o revisar accionables de objetivos entre meses.
---

# Track Collaborator Objectives

Skill cross-team basada en el rol Engineering Manager (`rules/roles/engineering-manager.mdc`), complementaria a `set-collaborator-objectives`. Esa skill define los objetivos al inicio del ciclo; esta hace el seguimiento mes a mes (status + baseline + accionables). Ambas comparten la misma carpeta de datos local, que es el estándar entre las dos skills: `reports/objetivos-colaboradores/`. Git puede no ignorarla: chequear antes de escribir (ver [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports)).

## Contexto

- **Objetivos vigentes del colaborador**: buscar primero `reports/objetivos-colaboradores/{colaborador-slug}-{año}.md` (salida estándar de `set-collaborator-objectives`). Slug = primer nombre + primer apellido, minúsculas, guiones (ej. `nombre-apellido`).
- Si ese archivo no existe (nunca se corrió `set-collaborator-objectives` localmente con este colaborador), ver Paso 1b.
- **Registro de seguimiento mensual** de esta skill: `reports/objetivos-colaboradores/{colaborador-slug}-{año}-seguimiento.md` — mismo estándar de carpeta y slug. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports). Ver [reference.md](reference.md) sección 1 para su formato completo.
- **MCP de Google Drive** (si está configurado): usarlo para leer documentos de soporte cuando la carga manual (Paso 1b) o la búsqueda de un valor mensual (Paso 4) referencian un documento en Drive.
- **MCP de Atlassian** (Jira/Confluence): fuente habitual para obtener el valor mensual de un objetivo cuando se mide con tickets, epics o documentación de equipo.

## Workflow

Ejecutar paso a paso. **Esperar confirmación del usuario antes de avanzar al siguiente paso.** Nunca inventar objetivos, bases, valores mensuales ni accionables — si falta info, preguntar o buscarla en la fuente indicada.

---

### Paso 1 — Objetivos vigentes del colaborador

Preguntar el nombre del colaborador.

- Buscar `reports/objetivos-colaboradores/{slug}-{año}.md`.
- **Si existe**: extraer y presentar los objetivos finales aprobados (los bloques de 5 campos). Preguntar: "¿Estos objetivos siguen siendo los mismos que quedaron cargados en la plataforma de objetivos de la empresa, o se modificó algo (nombre, meta, período) al cargarlos?"
  - Si el usuario indica cambios: aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y actualizar el archivo con lo confirmado (dejar registro de qué cambió) antes de seguir.
  - Si confirma que no hubo cambios: continuar al Paso 2.
- **Si no existe**: ir al Paso 1b.

#### Paso 1b — Carga manual (nunca se usó `set-collaborator-objectives` localmente con este colaborador)

- Preguntar cómo se van a aportar los objetivos: texto pegado, capturas de pantalla, o un documento (si hay MCP de Google Drive configurado, ofrecer buscarlo/leerlo ahí con `search_files`/`read_file_content`).
- Procesar la información al **mismo template obligatorio de 5 campos** que usa `set-collaborator-objectives` (`skills/set-collaborator-objectives/reference.md` sección 2): Nombre del Indicador, Breve descripción, Métricas a evaluar, Meta, Período o Frecuencia. Si algún campo no se puede inferir con certeza de lo aportado, dejarlo marcado como pendiente de confirmar — no inventarlo.
- Mostrar el resultado procesado completo y esperar confirmación/ajustes del usuario.
- Aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y guardar en la ruta estándar `reports/objetivos-colaboradores/{slug}-{año}.md`, para que quede disponible también para `set-collaborator-objectives` en próximos ciclos con este colaborador.

---

### Paso 2 — Baseline de cada objetivo

Para cada objetivo, en el orden en que aparecen:

- Si el archivo de seguimiento (`...-seguimiento.md`) ya tiene la baseline registrada para este objetivo, mostrarla y confirmar que sigue siendo válida.
- Si no está registrada, pedirla al usuario. La baseline es el punto de partida concreto contra el que se mide el avance mes a mes:
  - Para objetivos **Porcentaje**: el valor de partida (%) y su fecha/fuente.
  - Para objetivos **Numérico**: el valor de partida y, además, preguntar si el avance mensual se va a cargar como **conteo directo** (ej. 3 de 10) o como **% de avance sobre la meta** (ej. 30%) — es una preferencia del EM/de cómo se lleva en la plataforma, no algo a asumir. Usar esa misma unidad todos los meses.
  - Para objetivos **Selección simple**: **no aplica una base porcentual ni numérica** — la baseline y cada carga mensual son directamente **Cumplido / No cumplido** (nunca "0%" ni "100%"). La definición operativa de qué constituye "Cumplido" (ej. lista de pendientes o fixes a resolver, hito concreto a validar) sí se registra como contexto de la baseline, pero el valor en sí es binario.
- Si el usuario no tiene ese detalle a mano, **pedir que lo releve antes de continuar** (ej. pendientes reportados por una persona/equipo puntual, tickets de un epic, un documento de referencia). No seguir sin la baseline definida: sostiene todas las cargas mensuales posteriores.
- Aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y registrar la baseline en la sección correspondiente del archivo de seguimiento (formato en [reference.md](reference.md) sección 2).

---

### Paso 3 — Selección del mes a cargar

Preguntar una sola vez, para todos los objetivos del colaborador: "¿Qué mes vas a cargar?" — debe ser un mes ya cumplido/cerrado.

- Si el archivo de seguimiento ya tiene una carga para ese mes en algún objetivo, avisar y confirmar si es una corrección antes de sobrescribirla.

---

### Paso 4 — Carga mensual por objetivo

Para cada objetivo, en orden:

1. **Revisión del accionable del mes anterior** (si hay una carga previa para este objetivo): mostrar el accionable definido en esa carga y preguntar si se cumplió, se cumplió parcialmente, o no se cumplió, con un comentario breve. Si es la primera carga de este objetivo, omitir este punto (`N/A — primera carga`).
2. **Valor del mes**: preguntar el valor a cargar como estado de este objetivo para el mes seleccionado, coherente con su `Métricas a evaluar` (Porcentaje, Numérico, o Selección simple) y relativo a la baseline del Paso 2.
   - Preguntar si el usuario ya tiene el valor o si hay que tomarlo de una fuente (Jira, Confluence, documento, etc.). Si hay que buscarlo, usar el MCP correspondiente (Atlassian para Jira/Confluence, Google Drive para documentos) y mostrar de dónde se obtuvo antes de darlo por confirmado. Ver [reference.md](reference.md) sección 4 para fuentes típicas por tipo de métrica.
3. **Accionable para el próximo mes**: preguntar si hay un accionable concreto a trabajar sobre este objetivo antes de la próxima carga mensual (se revisará en el punto 1 del próximo ciclo). Puede quedar vacío si el usuario indica que no aplica.
   - Si se define un accionable, preguntar: "¿Este accionable necesita una tarea de Jira?"
     - **Sí**: usar la skill `jira-ticket-generator` para redactarlo. Esa skill lee `rules/teams/<equipo>/jira-standards.mdc` del equipo activo si existe (ids de épica, sprint y story points, y el flujo de aprobación). No crear el ticket sin haber chequeado esas reglas. Mostrar el borrador completo y esperar aprobación explícita antes de crear. Guardar la key resultante junto al accionable.
     - **No**: continuar sin crear ticket — el accionable queda únicamente registrado en el archivo de seguimiento.
4. Aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y guardar la entrada de este mes para este objetivo en el archivo de seguimiento (formato en [reference.md](reference.md) sección 3), incluyendo la key de Jira del accionable si se creó un ticket.

Repetir para todos los objetivos del colaborador antes de cerrar.

---

### Paso 5 — Cierre

Mostrar un resumen de la carga del mes (objetivo, valor cargado, resultado del accionable anterior, accionable nuevo) y esperar aprobación explícita.

- Confirmar que se guardó en `reports/objetivos-colaboradores/{slug}-{año}-seguimiento.md` (si todavía no se escribió en este cierre, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) antes de guardar).
- No hay integración con la plataforma de objetivos de la empresa: la carga final en esa plataforma la hace el usuario manualmente.

## Reglas

- **Nunca inventar** objetivos, bases, valores mensuales, fuentes o accionables. Si falta info, preguntar o buscarla en una fuente citable.
- **La baseline es bloqueante**: no cargar el primer mes de un objetivo sin haber definido y registrado su baseline.
- **Un mes por sesión, para todos los objetivos del colaborador** — no mezclar cargas de distintos meses para distintos objetivos en la misma sesión salvo que el usuario lo pida explícitamente.
- **Revisar siempre el accionable del mes anterior antes de cargar el valor nuevo** (salvo primera carga de un objetivo).
- **Todo accionable nuevo pasa por la pregunta de si necesita una tarea de Jira** antes de guardarlo — nunca crear el ticket sin preguntar, y nunca saltear la pregunta asumiendo que no hace falta.
- **Compartir la misma carpeta y convención de slug que `set-collaborator-objectives`** (`reports/objetivos-colaboradores/`) — nunca guardar en otra ubicación. Antes de escribir ahí, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).
- **Esperar aprobación explícita** antes de dar por cerrada la carga del mes.
- Si el usuario va a repetir el proceso para varios colaboradores en la misma sesión, correr el workflow completo por cada uno.

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Correr `git ls-files --error-unmatch <ruta>`. Si ya está versionado, avisar que git lo sigue registrando y que una línea en `.gitignore` no alcanza sin `git rm --cached <ruta>`; no correrlo sin confirmación.
3. Correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo (relativa a esa raíz). Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después de agregarla, volver a chequear. Otra salida: no se pudo comprobar; avisarlo como si no estuviera ignorado.
4. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.

## Ver también

- Skill de seteo de objetivos (fuente de los objetivos vigentes y del template de 5 campos): `set-collaborator-objectives`
- Skill de generación de tickets de Jira (para accionables que requieren una tarea): `jira-ticket-generator`
- Template del archivo de seguimiento, formato de baseline, formato de entrada mensual, fuentes típicas por métrica y ejemplo completo: [reference.md](reference.md)
- Rol EM: `rules/roles/engineering-manager.mdc`
