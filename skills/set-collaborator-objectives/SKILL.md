---
name: set-collaborator-objectives
description: >-
  Guía al Engineering Manager, paso a paso, a través del proceso de definición de objetivos
  individuales de un colaborador: alinear con los KRs del squad, los objetivos de Vertical, y los
  objetivos personales del propio EM (cascada), revisar la historia del colaborador (feedbacks/
  objetivos previos), tomar como base el Skill Matrix según su seniority, y generar 2-3 propuestas
  de objetivo en el formato obligatorio del formulario "Agregar objetivo" (Métrica, Meta, Período/
  Frecuencia). Usar cuando el usuario pida setear objetivos de un colaborador, definir el
  performance plan de alguien del equipo, armar el seteo de objetivos individuales, cascadear
  objetivos propios del EM al equipo, o mencione Skill Matrix, KRs de squad/vertical aplicados a
  una persona, o el formulario de "Agregar objetivo".
---

# Set Collaborator Objectives

Skill cross-team basada en el rol Engineering Manager (`rules/roles/engineering-manager.mdc`). Es agnóstica al equipo: el contexto de squad (KRs, stack, Jira) lo aporta la rule del equipo activo (`rules/teams/<equipo>/`).

## Contexto

Antes de empezar, tener en cuenta:

- **KRs del squad activo**: `rules/teams/<equipo>/krs-roadmap.mdc` si existe (ej. `mobile-core`). Si el equipo no tiene ese archivo, pedirlos al usuario.
- **Objetivos de Vertical vigentes** (objetivos del área/organización por encima del squad): leerlos de `docs/objetivos-vertical-<año>.md`. Si no existe, pedirlos al usuario y ofrecer guardarlos ahí. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports). Ver [reference.md](reference.md) sección 1.
- **Objetivos personales del EM**: si el usuario ya los documentó localmente (convención: `docs/objetivos-personales-em-<año>.md`), leerlos de ahí antes de preguntar. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports). Ver [reference.md](reference.md) sección 6 para cómo detectar candidatos de cascada.
- **Skill Matrix por seniority**: `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/{jr,ssr,sr,tl,em}.md`. `~` es el home del usuario: expandirlo a ruta absoluta antes de usar herramientas de archivos. Crear la carpeta si falta. Si la herramienta no tiene permiso para escribir ahí, pedirlo; nunca guardar en la carpeta de la skill como alternativa. Es el marco de carrera de la organización (estructura en `skill-matrix/_template.md`). Leer **solo** el archivo del seniority del colaborador, no todos.
  - Buscar cada archivo así:
    1. Buscar primero en `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/`.
    2. Si no está, mirar `skill-matrix/` (archivo local) dentro de la carpeta desde donde se cargó la skill. Si está: leerlo y usarlo, avisar que `skills add` o `skills update` lo borran, y ofrecer moverlo a la carpeta nueva.
    3. Si está en las dos: usar el de la carpeta nueva, avisar que quedó uno viejo, y nunca pisar el nuevo.
    4. Nunca mover ni borrar sin confirmación explícita. Si el usuario dice que no, seguir con el archivo donde está.
    5. Si no está en ninguna, pedir el documento de carrera y ofrecer guardarlo en la carpeta nueva con la estructura del template.
- **Template obligatorio de salida**: [reference.md](reference.md) sección 2 — no negociable, respetar los 5 campos y sus valores permitidos exactamente.

## Workflow

Ejecutar paso a paso. **Esperar confirmación del usuario antes de avanzar al siguiente paso.** Nunca inventar KRs, objetivos de Vertical, feedback, seniority o metas — si falta info, preguntar.

---

### Paso 1 — Objetivos Clave (KRs) del squad

Preguntar o confirmar cuáles son los KRs del squad para el ciclo vigente.

- Si `rules/teams/<equipo>/krs-roadmap.mdc` existe: leerlo y presentar los KRs (pilares + KPI ajustado + North Star) como referencia.
- Si no existe o el usuario indica que están desactualizados: pedir al usuario que los provea (pegados, o un link) antes de continuar.

Confirmar con el usuario cuáles de estos KRs son relevantes para el squad/colaborador en cuestión.

---

### Paso 2 — Objetivos de Vertical

Presentar los objetivos de Vertical vigentes (de `docs/objetivos-vertical-<año>.md`, ver [reference.md](reference.md) sección 1). Si el archivo no existe, pedirlos al usuario (pegados o por link) y ofrecer guardarlos ahí. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).

Preguntar: "¿Estos objetivos de Vertical siguen vigentes o hay una actualización?". Si el usuario aporta una versión distinta, usarla para esta sesión y ofrecer actualizar `docs/objetivos-vertical-<año>.md` al cierre. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).

---

### Paso 3 — Objetivos personales del EM (cascada)

Preguntar: "¿Tenés objetivos personales asignados a vos como EM para este ciclo que puedan condicionar o cascadear en objetivos de tu equipo?" (ej. si al EM le piden medir sus productos por un objetivo de observabilidad, es probable que algunos colaboradores necesiten objetivos de métricas, logs o dashboards).

- Si existe un documento local con estos objetivos (convención: `docs/objetivos-personales-em-<año>.md`), leerlo directamente en vez de repreguntar.
- Si no existe, pedir que los comparta (pegados o por archivo) y ofrecer guardarlos en esa ruta para reutilizarlos en próximos ciclos y con otros colaboradores. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).
- Si el usuario indica que no tiene objetivos personales relevantes, o que ninguno cascadea, continuar sin este insumo — no es bloqueante.

Para cada objetivo personal del EM, identificar si tiene un componente delegable o reflejable en el colaborador en curso (ver [reference.md](reference.md) sección 6 para señales típicas de cascada). No forzar una relación si no la hay.

---

### Paso 4 — Historia del colaborador

Preguntar por el nombre del colaborador y pedir contexto histórico:

- "¿Tenés feedbacks anteriores o el seteo de objetivos previo de esta persona para compartir?"
- Si el usuario los pega, los adjunta, o referencia un documento (Confluence, Drive, etc.), usarlos como contexto de crecimiento y continuidad.
- Si no hay historia previa (colaborador nuevo o primer ciclo de objetivos formales), continuar sin este insumo — no es bloqueante.

Extraer de esta historia (si existe): fortalezas ya reconocidas, áreas de mejora señaladas, y objetivos previos ya cumplidos (para no repetirlos sin evolución).

---

### Paso 5 — Seniority y Skill Matrix

Preguntar el seniority del colaborador (`Jr`, `Ssr`, `Sr`, `Technical Lead`, `Engineering Manager`) si no surge de la documentación del Paso 4.

Leer únicamente el archivo correspondiente (búsqueda en sección Contexto; si falta, pedir el documento de carrera):

| Seniority | Archivo |
|---|---|
| Jr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/jr.md` |
| Ssr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/ssr.md` |
| Sr Engineer | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/sr.md` |
| Technical Lead | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/tl.md` |
| Engineering Manager | `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/em.md` |

Si el seniority no está cubierto por esta lista, preguntar al usuario qué matriz usar como referencia más cercana (ver [reference.md](reference.md) sección 5).

---

### Paso 6 — Generación de propuestas de objetivo

Antes de generar nada, **indagar contexto adicional basado en la experiencia del EM**: preguntar cosas como

- "¿Hay algo puntual que quieras reforzar en esta persona este ciclo (una debilidad a trabajar, una fortaleza a explotar)?"
- "¿Hay algún proyecto o iniciativa concreta del squad donde esta persona vaya a tener protagonismo?"

Con todo lo anterior (KRs de squad, objetivos de Vertical, objetivos personales del EM que cascadean, historia del colaborador, Skill Matrix del seniority, contexto adicional del EM), generar **2 o 3 propuestas de objetivo**. Cada propuesta debe:

- Estar trazada a **al menos un KR de squad, un objetivo de Vertical, o un objetivo personal del EM (cascada)** (indicar cuál, fuera del bloque de formato, como justificación).
- Reflejar expectativas de la sección "Específicos del seniority" del Skill Matrix correspondiente — no genéricas.
- Ser medible y cerrable al final del período elegido.

**Formato de salida obligatorio** (no negociable, ver [reference.md](reference.md) secciones 2 y 3 para el template completo y un ejemplo desarrollado):

```markdown
### Objetivo N — <nombre corto de referencia interna>

**Nombre del Indicador a Evaluar:** <máx. 250 caracteres>

**Breve descripción del indicador:** <1-2 líneas>

**Métricas a evaluar:** <Porcentaje | Numérico | Selección simple>

**Meta:** <valor concreto>

**Período o Frecuencia:** <Mensual | Bimestral | Trimestral | Cuatrimestral | Semestral | Anual>
```

Mostrar las 2-3 propuestas completas y esperar la revisión del usuario. Iterar (agregar, sacar, ajustar meta o período) hasta que el usuario apruebe explícitamente la selección final.

---

### Paso 7 — Cierre

Una vez que el usuario aprueba los objetivos finales (los que va a cargar en el formulario "Agregar objetivo" del sistema correspondiente):

1. Mostrar, por cada objetivo, **un único bloque combinado** que empieza con "Métricas impulsadas" (trazabilidad: `Key Metrics <equipo>`, `Feedback <año>` opcional, `Skill Matrix <Seniority>` con cita textual —una línea por cita, nunca combinadas con "/"—, `Contexto` opcional) seguido, en el mismo bloque, del template obligatorio de 5 campos listo para copiar/pegar en el formulario. Formato exacto en [reference.md](reference.md) sección 7. No presentar la trazabilidad como una tabla ancha, como un párrafo que mezcle fuentes en una sola línea, ni como una sección separada del bloque final.
2. Preguntar si se guarda un registro del ciclo en el repo. Si sí, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y guardar en `reports/objetivos-colaboradores/{colaborador-slug}-{periodo}.md` con: colaborador, seniority, squad, KRs y objetivos de Vertical usados como base, objetivos personales del EM usados como cascada (si aplica), fuente de historia consultada, y los bloques combinados (trazabilidad + template) del punto 1.
3. Cerrar el proceso — no ejecutar ninguna carga automática en el sistema externo (no hay integración): el envío final al formulario lo hace el usuario manualmente.

## Reglas

- **Nunca inventar** KRs de squad, objetivos de Vertical, objetivos personales del EM, feedback histórico, seniority, o metas numéricas. Si falta, preguntar.
- **El formato de los 5 campos es obligatorio** y no se debe alterar (nombres de campo, valores permitidos de `Métricas a evaluar` y `Período o Frecuencia`).
- **Nunca saltear el Paso 6 de indagación**: siempre buscar contexto adicional del EM antes de generar los objetivos, no solo derivarlos mecánicamente de KRs + Skill Matrix.
- **No forzar cascada**: un objetivo personal del EM solo se refleja en un colaborador si hay una relación real (ver señales en [reference.md](reference.md) sección 6); si no aplica, dejarlo explícito.
- **Esperar aprobación explícita** antes de considerar cerrado el ciclo de un colaborador.
- **El cierre (Paso 7) siempre combina "Métricas impulsadas" (trazabilidad) y el template obligatorio en un único bloque por objetivo** (formato de [reference.md](reference.md) sección 7) — nunca como presentaciones separadas.
- Si el usuario va a repetir el proceso para varios colaboradores en la misma sesión, correr el workflow completo por cada uno (los Pasos 1, 2 y 3 pueden reutilizarse sin repreguntar si no cambiaron).

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Dentro de un repo, correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo. Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después, volver a chequear.
3. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
4. Si el archivo ya está versionado (`git ls-files --error-unmatch <ruta>`), decir que la línea en `.gitignore` no alcanza porque git lo sigue registrando, y que para sacarlo del índice hace falta `git rm --cached <ruta>`. No correrlo sin confirmación.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.

## Ver también

- Template de formulario, ejemplo completo, señales de cascada y anti-patrones: [reference.md](reference.md)
- Skill Matrix por seniority: un archivo por nivel en `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/` (`jr.md`, `ssr.md`, `sr.md`, `tl.md`, `em.md`). Se arman copiando `skill-matrix/_template.md`.
- Rol EM: `rules/roles/engineering-manager.mdc`
- KRs de squad (ejemplo): `rules/teams/mobile-core/krs-roadmap.mdc`
- Objetivos de Vertical: `docs/objetivos-vertical-<año>.md` (este repo los ignora; en otro proyecto depende de su `.gitignore` y la skill lo chequea)
- Objetivos personales del EM: `docs/objetivos-personales-em-<año>.md` (este repo los ignora; en otro proyecto depende de su `.gitignore` y la skill lo chequea)
- Estructura del Skill Matrix: `skill-matrix/_template.md`
