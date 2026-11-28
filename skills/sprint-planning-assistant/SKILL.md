---
name: sprint-planning-assistant
description: >-
  Guía al EM en el sprint planning en 9 pasos: identificar el sprint, cargar
  roadmap y refinamiento, BAU, tickets DER/ROOT, métricas mensuales, capacidad
  y carryover, promedios, objetivo del sprint y mensaje al canal. Usar cuando
  pidan preparar un sprint, hacer sprint planning o correr este flujo.
---

# Sprint Planning Assistant

## Contexto

Leer `project-context.mdc` y `jira-standards.mdc` del equipo activo antes de empezar. Tienen que estar definidos antes de cualquier operación en Jira. Si no están en las rules, preguntarlos en el paso que los necesita:

- Sitio de Jira y cloudId
- Clave del proyecto
- Formato del nombre de sprint
- Board ID (hace falta para crear sprints por API)
- Ids de los campos Story points, Epic Link y Sprint

Si existen `project-context.local.mdc` o `jira-standards.local.mdc`, sus valores pisan los `<PLACEHOLDER>` del archivo versionado. Toda escritura de este flujo (columnas Épica Jira y Sprint planeado, promedios de capacidad, id del canal de Slack) va a `project-context.local.mdc`. Si no existe, crearlo. No escribir personas, ids ni URLs internas en el archivo versionado.

## Workflow

Ejecutar cada paso en orden. Esperar confirmación antes de avanzar.

---

### Paso 1 — Verificación e identificación del sprint

Preguntar: "¿El sprint ya está creado en Jira?"

- **Sí:** pedir número o nombre, buscarlo en Jira, confirmar que existe y guardar su `sprintId`. Ese nombre y ese id son el objetivo del resto del flujo.
- **No:** pedir nombre, fecha de inicio y fecha de fin. Leer el formato de nombre y el boardId de las rules. Si falta alguno, preguntarlo. Después crear:

```
POST /rest/agile/1.0/sprint
{
  "name": "<nombre según el formato del equipo>",
  "startDate": "YYYY-MM-DDTHH:MM:00.000Z",
  "endDate": "YYYY-MM-DDTHH:MM:00.000Z",
  "originBoardId": <boardId>
}
```

Si el MCP de Atlassian no está disponible, usar la UI: backlog → "Crear sprint" → editar nombre y fechas.

Cerrar el paso confirmando: "El sprint objetivo es **[nombre completo]** (ID: `sprintId`). Todas las operaciones apuntan a este sprint."

---

### Paso 2 — Roadmap, refinamiento y compromisos

#### 2.1 — Iniciativas del roadmap para este sprint

Antes de los tickets sueltos, identificar qué iniciativas del roadmap quedan comprometidas para el sprint SN:

1. Leer la jerarquía en `project-context.mdc` (y el `.local.mdc`), sección "Jerarquía de épicas", con las columnas **Sprint planeado** y **Épica Jira**.
2. Si esas columnas no existen, o ninguna iniciativa tiene sprint: preguntar "¿Tenés un roadmap o una planilla con las iniciativas de este sprint, o me pasás el listado?". No inventar qué entra en SN.
3. Para cada iniciativa planificada para SN, mirar **Épica Jira**:
   - **Tiene key:** confirmar que la épica sigue en Jira y usarla.
   - **Vacía o `—`:** buscar en Jira por nombre o similitud (el mismo criterio que el Paso 8).
     - **Existe:** anotar la key en **Épica Jira** del `.local.mdc`.
     - **No existe:** ofrecer crearla con `jira-ticket-generator`, como incidencia **Épica** (sin story points ni sprint: resumen, descripción y nombre). Mostrar el borrador y esperar OK. Después anotar la key en el `.local.mdc`.

#### 2.2 — Tickets del refinamiento

Preguntar: "¿Los tickets del refinamiento ya están cargados en el sprint, o hay que agregar alguno?"

- Si ya están: confirmar y seguir.
- Si hay que agregar: ayudar a identificarlos y cargarlos antes de seguir.

#### 2.3 — Cierre: compromisos

Antes del Paso 3, mostrar:

1. Todas las épicas del sprint: las de 2.1 más las que aparezcan en los tickets de refinamiento ya cargados.
2. Tickets extra a agregar, si el refinamiento dejó alguno pendiente.
3. Iniciativas sin tickets: cada iniciativa con **Sprint planeado = SN** tiene que tener al menos un ticket en SN (por Epic Link).
   - Si no tiene: avisar, por ejemplo "⚠️ [Iniciativa] está comprometida para SN y todavía no tiene tickets."
   - Preguntar si se queda en SN (los tickets se cargan después) o pasa al sprint siguiente.
   - Si pasa: actualizar **Sprint planeado** a SN+1 en el `.local.mdc`.

---

### Paso 3 — Tareas BAU

Preguntar: "¿Las tareas BAU ya están creadas para este sprint?"

Leer "Tareas BAU recurrentes" en `project-context.mdc`. Si no está:

- Preguntar: "¿Hay BAU de sprints anteriores para clonar, o las creamos de cero?"
- Si existen en el sprint anterior: buscarlas en SN-1 y mostrar la lista antes de clonar.
- Si son nuevas: pedir nombres, asignados y SP antes de seguir.

**Exclusión:** las tareas de revisión de tickets productivos (DER/ROOT) no se clonan acá. Van en el Paso 4.

- **Ya creadas:** seguir.
- **Hay que crearlas:** crear cada BAU y asignarla al sprint objetivo. Tipo de issue, labels y sprint según `jira-standards.mdc`.

#### Labels de BAU

Si las rules definen un catálogo (sección "Labels de tareas BAU"):

- Asignar exactamente un label por tarea, con el mapeo del equipo.

Si no hay catálogo, no asignar labels o preguntar cuál corresponde. Si una tarea no entra en un solo label, preguntar.

---

### Paso 4 — Tickets DER / ROOT

Preguntar: "¿Hay tickets DER o ROOT de este sprint que haya que crear?"

- **Ya creados:** seguir.
- **Hay que crearlos:** pedir referencia o descripción. Si las rules definen un ticket de referencia, copiar ese formato. Redactar con `jira-standards.mdc` y `jira-ticket-generator`. Mostrar el borrador y esperar OK antes de crear.

---

### Paso 5 — Tarea de Definición de Métricas Mensuales

Mirar la fecha de fin del sprint:

- Si el sprint incluye la primera semana de un mes (días 1 a 7): preguntar "¿Creamos la tarea de Definición de Métricas Mensuales?"
  - Leer ticket de referencia, asignado, SP y label en "Tarea de Métricas Mensuales". Copiar la descripción del ticket de referencia tal cual.
  - Mostrar el borrador y esperar OK antes de crear.
- Si no incluye esa semana: saltear el paso sin comentarlo.

---

### Paso 6 — Capacidad y carryover de SN-1

Consultar una sola vez todos los tickets de SN-1 con asignado y que no estén en Cancelada / Cancelado. Con ese conjunto, mostrar tres vistas en la misma respuesta.

**Vista 1 — Capacidad por colaborador**

Sumar story points por persona (todos los estados) y ordenar de mayor a menor:

| Colaborador | SP Finalizados | SP Carryover | SP Total SN-1 |
|---|---|---|---|

- **Finalizados:** `Finalizada`, `Finalizado`, `Ready to deploy`.
- **Carryover:** cualquier otro estado (En curso, Code Review, Testing/QA, Blocked, Tareas por hacer, etc.).

**Vista 2 — Detalle de carryover**

Listar key, asignado, SP, estado y título, agrupado por persona.

Marcar:

- Quien tenga más de 10 SP de carryover: ser conservador al asignar trabajo nuevo.
- Tickets en **Blocked:** el EM tiene que resolver el bloqueo antes de que arranque el sprint.
- Quien tenga 0 de carryover: mayor disponibilidad para trabajo nuevo.

**Vista 3 — Capacidad ajustada para SN (días off)**

Después de SN-1, calcular la capacidad de cada persona para SN, descontando vacaciones, días off y feriados.

#### Fuente de días libres

1. Si las rules tienen "Días Libres y Feriados" (o equivalente), leer el documento que indiquen (URL, pestaña, columnas, filtro).
2. Si no hay fuente, preguntar: "¿Tenés vacaciones, días off o feriados de cada persona para este sprint?"
3. Si tampoco hay fuente, usar `dias_off = 0` para todos y aclarar que la capacidad es el baseline sin ajuste.

#### Cálculo

1. `total_dias_habiles` = lunes a viernes entre inicio y fin del sprint.
2. `dias_off` de cada persona en ese rango. Sin fuente, `dias_off = 0`.
3. `dias_disponibles = total_dias_habiles − dias_off`.
4. `capacity_ajustada = promedio_base × (dias_disponibles / total_dias_habiles)`, redondeada al 0.5 SP más cercano.

#### Presentación

| Colaborador | Promedio base | Días off | Días disponibles / Total | Capacidad ajustada SN |
|---|---|---|---|---|

- Si `dias_off = 0`: "Sin ausencias" y capacidad = promedio base.
- Marcar con ⚠️ a quien tenga `dias_off ≥ 3`.
- Usar esta capacidad ajustada como referencia en el resto del paso.

---

### Paso 7 — Actualización de promedios de capacidad

Leer **"Metodología Paso 8.5"** en `project-context.mdc` del equipo antes de ejecutar este paso.

Con el SP real de cada persona en SN-1, actualizar la tabla de promedios en `project-context.local.mdc`: recalcular con la fórmula del equipo, sumar 1 a `N` y actualizar "Última actualización". Mostrar la tabla antes de escribirla.

Incluir siempre una columna **Δ** (nuevo promedio − anterior):

- `↑ +X.X` si subió
- `↓ −X.X` si bajó
- `→ 0.0` si no cambió

---

### Paso 8 — Objetivo del sprint

Traer los tickets de SN con asignado y SP > 0, y los de SN-1 que estén en `Ready to deploy` (carryover pendiente de deploy). De cada uno, el nombre de la épica.

Armar el objetivo con este formato.

#### Formato

Agrupar por épica, en el orden de prioridad estratégica. Mapear el estado de cada ticket:

```markdown
### ÉPICA: [Nombre de la Épica]
* [Nombre de la Tarea]: [ESTADO]
```

#### Mapeo de estados

| Condición | Estado en el objetivo |
|---|---|
| Status = `Ready to deploy` | `Salida a Producción` |
| Tipo = `Spike` | `Investigación` |
| Cualquier otro tipo (Tarea, Error, Mejora) en estado activo | `Desarrollo Completo` |

Dentro de cada épica: primero `Salida a Producción`, después `Desarrollo Completo`, `Demo` e `Investigación`.

El estado de Jira no define el objetivo de una tarea regular: solo importa si está en `Ready to deploy`. `Investigación` sale del **tipo** `Spike`, no del estado.

#### Jerarquía

Leer "Jerarquía de épicas" en las rules. Si no está, ordenar épicas por SP total descendente.

#### Estilo

- Sin ids de ticket (PROJ-XXXX).
- Sin prefijos del estilo "Tarea a completar:". El nombre directo.
- Siempre en español técnico.
- Épicas que no están en la jerarquía: al final, por SP total descendente.
- **BAU no entra en el objetivo.**
- Los tickets en `Ready to deploy` al inicio del sprint sí entran, con milestone `Salida a Producción`.

Cuando el usuario apruebe el texto, cargarlo en Jira:

```
POST /rest/agile/1.0/sprint/{sprintId}
{
  "goal": "<texto del objetivo>"
}
```

Si hace falta, usar la UI: board → menú del sprint → "Editar sprint" → "Objetivo del sprint".

---

### Paso 9 — Compartir el objetivo en el canal del equipo

Cuando el objetivo esté cerrado, preguntar si lo quiere publicar en el canal de Slack del equipo.

Si sí:

1. **Canal.** Leer "Canal de comunicación del equipo" en las rules. Si falta, pedir el Channel ID y guardarlo en el `.local.mdc`.
2. **Acceso.** Leer un mensaje del canal con el MCP de Slack. Si no se puede, decir que hay que invitar a la app y reintentar cuando lo confirmen.
3. **Mensaje.** Dos partes: una línea de arranque del sprint, en el idioma del equipo, y un bloque de código con las épicas y los ítems. El nombre de la épica va como texto plano. Cada línea: `- [título]: [ESTADO]`. Sin ids de Jira dentro del bloque.
4. **Preview.** Mostrar el mensaje completo y esperar OK.
5. **Envío.** `slack_send_message` con `channel_id` y `message`.

---

## Reglas

- No crear ni editar tickets sin un OK explícito. Mostrar siempre el borrador.
- No inventar fechas, keys de épica, account ids ni board ids: preguntar.
- Campos de Jira (épica, sprint, story points) según `jira-standards.mdc`.
- Si las rules definen un valor del paso (boardId, formato de sprint, BAU, métricas, jerarquía), usarlo. Si no, preguntar en ese paso.
