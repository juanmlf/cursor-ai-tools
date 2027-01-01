---
name: calculo-fte
description: Calcula el FTE y la capacidad de un sprint de Jira y valida si cada miembro del equipo puede cumplir las tareas asignadas o si hay sobrecarga, considerando reuniones del calendar, BAU y días no laborables. Usar cuando se pida calcular FTE, capacidad del sprint, carga del equipo o detectar sobrecarga.
---

# Cálculo y validación del FTE del equipo

## Requisitos para el uso
- Tener configurado el MCP de Jira.
- Tener configurado el MCP de Outlook Calendar o Google Calendar. Es opcional: solo se necesita si se quieren contemplar las reuniones.
- Quien ejecute el skill debe tener permisos de lectura sobre el tablero a validar.

## Datos de entrada (argumentos)

| Argumento | Obligatorio | Valores / valor por defecto |
|---|---|---|
| `id tablero` | Sí | ID numérico del tablero (board) de Jira, no la clave del proyecto |
| `nombre de sprint` | Sí | Nombre exacto del sprint o `"actual"` para el sprint activo |
| `calendar usado` | No | `"google"`, `"outlook"` o `"no usar"`. Por defecto: `"no usar"` |
| `bau` | No | Porcentaje. Por defecto: `0%` |
| `días no laborables` | No | Cantidad de días. Por defecto: `0` |

Los argumentos se indican siempre con nombre. El skill también acepta una descripción en lenguaje natural y extrae los valores de ella.

## Recomendación de uso
`/calculo-fte id tablero = {id tablero}, nombre de sprint = "{nombre del sprint}", calendar usado = "{google|outlook|no usar}", bau = {porcentaje}, días no laborables = {cantidad}`

Ejemplos:
- `/calculo-fte id tablero = 1, nombre de sprint = "Q3 sprint 2", calendar usado = "google", bau = 20%`
- `/calculo-fte id tablero = 1, nombre de sprint = "actual", calendar usado = "no usar", bau = 20%`
- `/calculo-fte id tablero = 3, nombre de sprint = "Q3 sprint 1", calendar usado = "no usar", bau = 20%, días no laborables = 2`
- Quisiera calcular el FTE del tablero "3" de Jira del sprint "Q1 sprint 2", leyendo las reuniones desde el calendar de Outlook, teniendo en cuenta que existen 2 días no laborables/feriados y que se destine un 20% de BAU.
- Quisiera calcular el FTE del tablero "3" de Jira del sprint "Q1 sprint 2", sin leer reuniones, teniendo en cuenta que existen 2 días no laborables/feriados y que se destine un 20% de BAU.

## Recursos
- Mapper Jira → correo: `~/.agent-skills-data/calculo-fte/mapperUsuarios.txt`. `~` es el home del usuario: expandirlo a ruta absoluta antes de usar herramientas de archivos. Crear la carpeta si falta. Si la herramienta no tiene permiso para escribir ahí, pedirlo; nunca guardar en la carpeta de la skill como alternativa.
  - Buscar el archivo así:
    1. Buscar primero en `~/.agent-skills-data/calculo-fte/mapperUsuarios.txt`.
    2. Si no está, mirar `resources/mapperUsuarios.txt` (archivo local) dentro de la carpeta desde donde se cargó la skill. Si está: leerlo y usarlo, avisar que `skills add` o `skills update` lo borran, y ofrecer moverlo a la carpeta nueva.
    3. Si está en las dos: usar el de la carpeta nueva, avisar que quedó uno viejo, y nunca pisar el nuevo.
    4. Nunca mover ni borrar sin confirmación explícita. Si el usuario dice que no, seguir con el archivo donde está.
    5. Si no está en ninguna, ofrecer crearlo en la carpeta nueva desde `resources/mapperUsuarios.template.txt`. Si el usuario no quiere, seguir con 0 hs de reuniones y decirlo.
  - Una línea por usuario, con el formato `nombre visible o accountId de Jira = correo@dominio.com` (usar placeholders o correos reales solo en la copia local).
  - Si un usuario con tareas en el sprint no aparece en el archivo, avisarlo en el resultado y contar 0 hs de reuniones para esa persona.
  - Este archivo contiene correos personales: no incluirlo en el resultado ni compartirlo fuera del equipo; no versionarlo.
- Tabla de story points a horas: buscarla en las rules del proyecto o del equipo **antes** de convertir estimaciones. Orden: `.cursor/rules/`, `.claude/rules/` y `rules/` del workspace; después `~/.cursor/rules/` y las rutas del repo clonado a las que apunten, incluidas `project-context.mdc`, `project-context.local.mdc`, `jira-standards.mdc` y `jira-standards.local.mdc`; también un archivo dedicado como `tabla-estimacion.mdc`. El procedimiento, el pedido si falta y el guardado están en [reference.md](reference.md). Si hay una tabla usable, usarla y decir de qué archivo salió.
- Guardado de la tabla (solo con preview y confirmación): si hay `rules/teams/<equipo>/`, en `rules/teams/<equipo>/project-context.local.mdc` bajo `## Tabla de story points a horas` (crear el `.local.mdc` si falta). Si no, en `.cursor/rules/tabla-estimacion.mdc` del proyecto. Nunca dentro de la carpeta de la skill ni bajo `~/.agent-skills-data/`. Las corridas siguientes buscan esas mismas ubicaciones.
- `resources/tablaEstimacion.txt` (ruta relativa a la carpeta del skill): **ejemplo** de rangos. No usarlo para calcular. Si se ofrece, el usuario igual tiene que confirmar un número de horas por cada story point; no convertir los rangos.

## Miembros del equipo
- Se calcula el FTE de los miembros que tengan tareas asignadas al sprint a validar.

## Reglas de cálculo

### Conteo de días
Aplica a todo rango de fechas de esta skill (sprint, reuniones y cualquier otro intervalo). Detalle en [reference.md](reference.md).
- Contar solo lunes a viernes.
- Incluir la fecha de inicio y la fecha de fin.
- Restar los feriados / días no laborables listados que caigan en esos días de semana. Si `días no laborables` es una cantidad, restar esa cantidad.
- Horas = días hábiles × 8, salvo que las rules del equipo definan otra duración de jornada.
- Ejemplo: una tarea iniciada el 2026-12-21 y cerrada el 2026-12-24 son 4 días hábiles = 32 h. El día de inicio cuenta.

### Tiempo del sprint
- Tomar las fechas de inicio y fin del sprint desde el tablero, buscándolo por nombre.
- Días laborables = días de lunes a viernes entre el inicio y el fin del sprint (ambos incluidos), menos los días no laborables indicados.
- Tiempo bruto del sprint por miembro = días laborables × 8 hs, salvo que las rules del equipo definan otra duración de jornada.

### Estimación de tickets
- Antes de convertir, resolver la tabla de story points a horas según [reference.md](reference.md). Si no hay una tabla usable, pedirla y no calcular horas de tickets hasta que el usuario confirme un número de horas por cada story point usado.
- La estimación sale del campo **story points** de cada ticket y se convierte a horas con esa tabla (un valor de horas por story point). No usar rangos ni `resources/tablaEstimacion.txt` para calcular.
- El campo de story points es un `customfield_*` distinto en cada sitio de Jira: descubrirlo por nombre ("Story Points" o "Story point estimate"), sin asumir un ID fijo.
- Se cuentan los tickets del sprint en cualquier estado (carga planificada, no trabajo restante).
- **Epics:** no se cuentan.
- **Subtareas:** si un ticket padre tiene subtareas con estimación, se cuentan solo las subtareas y se ignora la estimación del padre. Si las subtareas no tienen estimación y el padre sí, se cuenta el padre. Esto evita contar dos veces el mismo trabajo.
- **Sin estimar:** un ticket con story points vacío o en 0 se considera sin estimar. Aparece en la lista de tickets sin estimar y, si tiene responsable, también en la lista de ese miembro marcado como "sin estimar".

### Reuniones (solo si hay calendar)
- Se obtienen según el correo de cada miembro (ver el mapper de la sección Recursos) entre la fecha de inicio y la de fin del sprint.
- Solo se cuentan las reuniones **aceptadas**. Se excluyen las rechazadas, tentativas y canceladas.
- Solo se cuentan reuniones que caigan en días laborables del sprint.
- Las reuniones que se solapan se cuentan una sola vez (se toma la unión de los intervalos).
- Un día no puede sumar más horas de reuniones que la jornada (8 hs, salvo que las rules del equipo definan otra duración).
- Los eventos de todo el día (vacaciones, fuera de oficina) no se cuentan como reunión, pero se mencionan en el resultado para que el usuario revise si hay que ajustar los días no laborables.
- Se respeta la zona horaria del calendar de cada miembro.

### BAU
- BAU de cada miembro = (tiempo bruto del sprint − horas de reuniones) × porcentaje de BAU.
- No se consideran los tickets asignados para este cálculo.
- Si el BAU es 0%, el tiempo de BAU es 0.

### Resultado por miembro
- Capacidad destinada a tareas = tiempo bruto − reuniones − BAU.
- Tiempo restante = capacidad destinada a tareas − horas de tareas asignadas.
- Si el tiempo restante es negativo, el miembro tiene **FTE excedido** y el valor absoluto es el tiempo excedido. Si no, tiene **FTE correcto** y el valor es el tiempo que le sobra.
- Utilización = (tareas + reuniones + BAU) / tiempo bruto, expresada en porcentaje.

## Validaciones
- Si no se ingresó porcentaje de BAU, usar 0%. Si no se ingresaron días no laborables, usar 0.
- Si no se indicó calendar, usar `"no usar"`.
- Si se indica `"actual"`, tomar el sprint activo del tablero. Si hay más de uno activo, preguntar cuál.
- Si el nombre de sprint no coincide con ninguno o coincide con varios, preguntar cuál usar.
- Si el usuario tiene acceso a más de un sitio de Atlassian, preguntar cuál usar.
- Si se pidió un calendar y su MCP no está configurado, avisarlo y continuar sin reuniones, indicando al inicio del resultado que fue "calculado sin reuniones".
- Si no hay una tabla usable de story points a horas, preguntar: "No encontré una tabla usable de story points a horas en las rules del proyecto o del equipo. Definí un valor de horas (un solo número, no un rango) para cada story point que uses. No calculo horas hasta que confirmes esa tabla." No calcular horas de tickets hasta esa confirmación.

## Flujo de ejecución
1. Validar los permisos para poder ejecutar las tareas. Preguntar solo por los datos obligatorios que falten (`id tablero` y `nombre de sprint`) o por las ambigüedades descritas en Validaciones.
2. Obtener el sprint y sus fechas de inicio y fin, y calcular los días laborables y el tiempo bruto del sprint.
3. Leer los tickets del sprint y convertir la estimación de cada uno a horas.
4. Si se indicó un calendar, resolver el mapper (sección Recursos) y obtener según el correo de cada miembro las horas de reuniones entre el inicio y el fin del sprint.
5. Calcular para cada miembro el BAU, el tiempo restante y la utilización, y determinar si puede cumplir las tareas asignadas.
6. Recolectar los tickets sin asignar y los tickets sin estimar.
7. Armar el resumen. Si todos los miembros tienen FTE correcto y no quedan tickets sin asignar ni sin estimar, indicarlo al final del resultado.

## Output
Se entrega un resumen en español con los siguientes puntos, en este orden:
- Encabezado con el tablero, el sprint y el porcentaje de BAU. Si se calculó sin reuniones, indicarlo aquí.
- Archivo de rules del que salió la tabla de story points a horas.
- Nombre del sprint y fecha de inicio y fin.
- Tiempo bruto del sprint por miembro (días laborables × jornada; 8 hs salvo que las rules del equipo definan otra).
- Tickets sin asignar, con su estimación si la tienen.
- Tickets sin estimar.
- Por cada miembro del equipo:
    - 🟢 "FTE correcto" o 🔴 "FTE excedido".
    - Tiempo excedido (si no puede cumplir) o tiempo que le sobra (si puede).
    - Tiempo asignado en tareas, tiempo en reuniones, horas de BAU y utilización.
    - Tareas asignadas con su estimación y su tiempo en horas.
    - Reuniones: cantidad, y por cada una (o grupo) fecha, horario, duración, título y descripción si la tiene. Agrupar las que se repiten. Si hay más de 30 reuniones distintas, resumirlas por título.
- Conclusión final sobre el equipo: todo correcto, o lista de miembros con sobrecarga y tickets pendientes de asignar o estimar.

## Ejemplo de output
Resumen de cálculo de FTE, tablero 1, sprint "Q1 Sprint 1" con un BAU de 20%
- Sprint "Q1 Sprint 1" del 05/01/2026 al 16/01/2026
- Tiempo bruto del sprint por miembro: 80 hs (10 días laborables)
- 1 ticket sin asignar
    - DSC-115 "Generación de dashboards de métricas para el login" (20 hs)
- 2 tickets sin estimar
    - DSC-119 "Actualización del documento del proyecto en confluence"
    - DSC-120 "Crear presentación con las novedades"
- Miembro Roberto Pascal (rpascal@dominio.com):
    🟢 FTE correcto
    - Tiempo asignado en tareas: 40 hs
    - Tiempo destinado a reuniones: 8 hs
    - Horas destinadas a BAU: 14,4 hs ((80 − 8) × 20%)
    - Tiempo restante del sprint: 17,6 hs
    - Utilización: 78%
    - Tareas asignadas
        - DSC-124 "Creación endpoint para update de cliente" (20 hs)
        - DSC-129 "Creación de test unitarios" (10 hs)
        - DSC-132 "Generación de documentación y swagger" (10 hs)
    - 12 reuniones planificadas para el sprint
        - Del 5 al 16 de enero (días laborables), de 10:00 hs a 10:30 hs (5 hs en total), reunión de "Daily equipo Web Core"
        - 7 de enero, de 14:30 hs a 15:30 hs, reunión de "sync con stake holders"
        - 12 de enero, de 15:00 hs a 17:00 hs, reunión de "definición de arquitectura nueva web"
- Miembro Alberto Ramirez (aramirez@dominio.com):
    🔴 FTE excedido
    - Tiempo asignado en tareas: 52 hs
    - Tiempo destinado a reuniones: 20 hs
    - Horas destinadas a BAU: 12 hs ((80 − 20) × 20%)
    - Tiempo excedido del sprint: 4 hs
    - Utilización: 105%
    - Tareas asignadas
        - DSC-133 "Crear pantalla de login" (30 hs)
        - DSC-140 "Creación de test unitarios de pantalla de login" (10 hs)
        - DSC-141 "Generar comunicado con cambios a stakeholders" (2 hs)
        - DSC-142 "Corrección de defectos del login" (10 hs)
    - 17 reuniones planificadas para el sprint
        - Del 5 al 16 de enero (días laborables), de 10:00 hs a 10:30 hs (5 hs en total), reunión de "Daily equipo Web Core"
        - 7 de enero, de 14:30 hs a 15:30 hs, reunión de "sync con stake holders"
        - 12 de enero, de 15:00 hs a 18:00 hs, reunión de "definición de arquitectura nueva web"
        - 5 de enero, de 9:00 hs a 13:00 hs, reunión de "planning del sprint"
        - 8 y 14 de enero, de 11:00 hs a 13:00 hs, reunión de "refinamiento del backlog"
        - 16 de enero, de 10:30 hs a 12:00 hs, reunión de "retrospectiva"
        - 16 de enero, de 15:00 hs a 16:30 hs, reunión de "demo a stakeholders"
- Conclusión: el FTE del equipo no es correcto. Se detectó sobrecarga en Alberto Ramirez (aramirez@dominio.com), con 4 hs excedidas. Además hay 1 ticket sin asignar y 2 sin estimar.
