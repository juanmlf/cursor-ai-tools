---
name: status-por-iniciativa
description: >-
  Analiza el status, desvíos y riesgo de una o varias épicas o user stories
  (Jira/Trello) a la fecha de ejecución: cumplimiento de estimaciones, tareas
  desfasadas, riesgo por miembro, motivos de atraso en comentarios y carry over
  proyectado del sprint.
---

# Status por iniciativa

Analiza una o varias épicas y/o user stories a la fecha en que se ejecuta la skill y devuelve un informe de avance, desvíos, riesgos y carry over proyectado.

## Requisitos
- MCP de Jira (o Trello / la herramienta donde estén las épicas y tareas) conectado, con permisos de lectura sobre el tablero, historial de cambios (changelog) y comentarios.
- Tabla de story points a horas en las rules del proyecto o del equipo, **antes** de convertir estimaciones. Orden: `.cursor/rules/`, `.claude/rules/` y `rules/` del workspace; después `~/.cursor/rules/` y las rutas del repo clonado a las que apunten, incluidas `project-context.mdc`, `project-context.local.mdc`, `jira-standards.mdc` y `jira-standards.local.mdc`; también un archivo dedicado como `tabla-estimacion.mdc`. El procedimiento, el pedido si falta y el guardado están en [reference.md](reference.md). Si hay una tabla usable, usarla y decir de qué archivo salió. Si no cubre un valor, pedirlo; no inventar equivalencias.
- Guardado de la tabla (solo con preview y confirmación): si hay `rules/teams/<equipo>/`, en `rules/teams/<equipo>/project-context.local.mdc` bajo `## Tabla de story points a horas` (crear el `.local.mdc` si falta). Si no, en `.cursor/rules/tabla-estimacion.mdc` del proyecto. Nunca dentro de la carpeta de la skill ni bajo `~/.agent-skills-data/`. Las corridas siguientes buscan esas mismas ubicaciones.
- `resources/tablaEstimacion.txt` es solo un **ejemplo** de rangos. No usarlo para calcular. Si se ofrece, el usuario igual tiene que confirmar un número de horas por cada story point; no convertir los rangos.
- Opcional: si está disponible la skill `calculo-fte`, usarla para obtener la capacidad real por miembro (reuniones, BAU, feriados). Si no, usar el supuesto simple indicado en el paso 3 y declararlo en el informe.

## Argumentos de entrada
- **Tablero/proyecto** a leer.
- **Ids de épicas y/o user stories** (una o varias, pueden mezclarse). Para cada id detectar el tipo (épica o story) y, si es épica, traer todas sus tareas hijas (incluidas subtareas si el equipo las estima).
- **Sprint** (opcional): por defecto el sprint activo. Si hay tareas de las iniciativas en otros sprints, incluirlas y marcarlas.
- **Fecha de ejecución**: siempre la fecha actual al correr la skill (obtenerla con la herramienta de fecha/hora, no asumirla). Todos los cálculos de "tiempo transcurrido" y "tiempo restante" salen de esta fecha.

## Procedimiento

Antes de cualquier cálculo de horas, resolver la tabla de story points a horas ([reference.md](reference.md)). Si no hay una tabla usable, pedirla y no calcular hasta que el usuario confirme un número de horas por cada story point usado.

### Conteo de días
Aplica a todo rango de fechas de esta skill. Detalle en [reference.md](reference.md).
- Contar solo lunes a viernes.
- Incluir la fecha de inicio y la fecha de fin.
- Restar los feriados / días no laborables listados que caigan en esos días de semana.
- Horas = días hábiles × 8, salvo que las rules del equipo definan otra duración de jornada.
- Ejemplo: una tarea iniciada el 2026-12-21 y cerrada el 2026-12-24 son 4 días hábiles = 32 h. El día de inicio cuenta.

### 1. Recolección de datos
Para cada ticket de las iniciativas obtener: id, título, tipo, prioridad, estado, asignado, estimación, fecha de inicio (primera transición a "En progreso" según el changelog), fecha de cierre (transición a estado final), sprint(s) en los que estuvo (más de uno = carry over previo), fecha de fin del sprint, comentarios completos y links/bloqueos.
Convertir toda estimación a horas con la tabla usable de las rules (un valor de horas por story point). No usar rangos ni `resources/tablaEstimacion.txt` para calcular. Si hay tareas sin estimar, listarlas aparte como "sin estimación" y excluirlas del cálculo de riesgo (avisarlo).

### 2. Tareas ejecutadas: ¿cumplieron la estimación?
Para cada tarea terminada:
- Tiempo real = días hábiles desde la fecha de inicio hasta la fecha de cierre, ambas incluidas (lunes a viernes, menos feriados listados). Convertir a horas con la jornada del equipo (8 h salvo que las rules definan otra). El día de inicio cuenta: 2026-12-21 a 2026-12-24 = 4 días hábiles = 32 h.
- Clasificar: **dentro de estimación** (real ≤ estimado) o **desfasada** (real > estimado).
- Para las desfasadas calcular el desvío: horas y % sobre lo estimado.
- Marcar también las que terminaron con **carry over** (estuvieron en más de un sprint).

### 3. Tareas pendientes: tiempo restante vs. trabajo restante
- Tiempo restante del sprint = días hábiles desde la fecha de ejecución hasta el fin del sprint, ambas incluidas (lunes a viernes; descontar feriados y ausencias conocidas si están disponibles).
- Capacidad por miembro = días hábiles restantes × horas de jornada × factor de foco (usar el resultado de `calculo-fte` si está disponible; si no, 0.7 y decirlo explícitamente).
- Trabajo restante por tarea:
  - Sin iniciar: estimación completa.
  - En progreso o posterior: estimación − tiempo ya transcurrido desde que comenzó (mínimo 0). Si ya superó la estimación, marcarla como **excedida** y asumir un remanente mínimo del 25 % de la estimación hasta que haya información mejor (declarar el supuesto).
- Agrupar por **miembro asignado** y sumar su trabajo restante; comparar con su capacidad.
- Clasificar el riesgo por tarea y por miembro:
  - **Alto**: trabajo restante > capacidad, o tarea excedida, o bloqueada.
  - **Medio**: ocupación entre 80 % y 100 % de la capacidad.
  - **Bajo**: ocupación < 80 %.
- Las tareas se asignan a la capacidad del miembro en orden de prioridad (alta primero) para identificar **cuáles tareas concretas** quedarían sin entrar. Incluir tareas sin asignar como riesgo propio.

### 4. Motivos de atraso en comentarios
Para cada tarea desfasada, excedida, bloqueada o en riesgo alto:
- Leer los comentarios y extraer el motivo si existe (dependencia externa, falta de definición, bug/retrabajo, ambiente, reunión/ausencia, subestimación, etc.). Citar autor y fecha, y parafrasear; no copiar comentarios largos.
- Si no hay motivo documentado, decir explícitamente "sin motivo registrado" y sugerir pedirlo.
- **Propagación**: evaluar si el mismo motivo puede afectar a otras tareas pendientes (mismo componente/servicio, misma dependencia o equipo externo, mismo miembro, mismo ambiente, misma historia o bloqueo en común). Listar las tareas pendientes potencialmente afectadas y por qué. Marcarlo como inferencia, no como hecho.

### 5. Carry over proyectado
Si hay tareas que no entran en la capacidad restante:
- Déficit por miembro = trabajo restante − capacidad (solo si > 0).
- Carry over por miembro, en horas y en días hábiles (déficit ÷ horas efectivas por día).
- Carry over del sprint en dos escenarios, siempre con ambos:
  - **Sin rebalancear**: el mayor retraso entre miembros (el sprint se extiende lo que tarde el más cargado).
  - **Rebalanceando**: déficit total ÷ capacidad diaria total del equipo (si hay miembros con holgura que puedan tomar tareas).
- Listar las tareas concretas que pasarían al próximo sprint y su impacto sobre la épica / user story (fecha estimada de cierre desplazada).
- Si no hay déficit, indicar "sin carry over proyectado".

### 6. Épicas / stories sin iniciar
Si alguna iniciativa aún no empezó:
- Riesgos por demoras de las iniciativas previas o en curso (dependencias, mismos miembros, mismo motivo de atraso).
- Tareas que se podrían paralelizar si se sumara un dev más, y cuántas horas se recuperarían.

## Formato del informe
Responder en español, primero el resumen y luego el detalle. Usar tablas para comparar.

1. **Encabezado**: fecha de ejecución, sprint, días hábiles restantes, archivo de rules del que salió la tabla de story points a horas, supuestos usados (jornada, factor de foco, tareas sin estimar).
2. **Semáforo general** por iniciativa (verde / amarillo / rojo) con una línea de motivo.
3. **Por iniciativa**:
   - Épicas finalizadas: tareas desfasadas o con carry over, con desvío y motivo registrado.
   - Épicas en curso: totales, terminadas (dentro / fuera de estimación), pendientes (en progreso dentro / excedidas, sin iniciar), tareas de prioridad alta destacadas, impacto del retraso sobre la épica.
   - Épicas sin iniciar: riesgos y opciones de paralelización.
4. **Tareas desfasadas** (tabla): tarea, responsable, estimado, real, desvío, motivo.
5. **Riesgo por miembro** (tabla): miembro, trabajo restante, capacidad, ocupación, riesgo, tareas que no entrarían.
6. **Motivos y propagación**: motivos detectados y tareas pendientes que podrían verse afectadas.
7. **Carry over proyectado**: ambos escenarios, tareas que se corren e impacto.
8. **Acciones sugeridas** (máx. 5): rebalanceo, desbloqueos, renegociación de alcance.

## Reglas
- Solo lectura: no modificar ni comentar tickets sin que el usuario lo pida.
- Diferenciar hechos (datos del tablero) de inferencias (propagación, remanentes asumidos).
- No juzgar personas: presentar la carga y el riesgo como situación del plan, no como desempeño.
- Si faltan datos clave (tabla de estimación, fecha de fin del sprint, asignados), pedirlos o declararlo antes de concluir.
- Si no hay una tabla usable de story points a horas, preguntar: "No encontré una tabla usable de story points a horas en las rules del proyecto o del equipo. Definí un valor de horas (un solo número, no un rango) para cada story point que uses. No calculo horas hasta que confirmes esa tabla." No calcular horas hasta esa confirmación. Tras definirla, mostrar preview y guardar solo con confirmación explícita.
