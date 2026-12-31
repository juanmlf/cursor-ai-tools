---
name: prioritize-quarter-initiatives
description: >-
  Guía al EM de Mobile Core a través del proceso de armado de un quarter (Q1/Q2/Q3/Q4):
  cierre del listado de candidatos, scoring de impacto contra los KRs, sizing T-shirt→SP,
  detección de dependencias con squads externos, y formalización en Jira/Roadmap.
  Usar cuando el usuario pida "armar el Q", "planificar el quarter", "priorizar iniciativas",
  "scoring de candidatos", "comparar contra KRs" o "definir dependencias del trimestre".
---

# Prioritize Quarter Initiatives — Mobile Core

## Contexto

Este skill orquesta el proceso de planificación trimestral del equipo Mobile Core. Antes de empezar, leer:

- **KRs y framework de scoring**: `rules/teams/mobile-core/krs-roadmap.mdc` (KAS, Confidence, T-shirt→SP, MoSCoW).
- **Roadmap Mobile Core (planilla)**: `<URL_ROADMAP_EQUIPO>` de `rules/teams/mobile-core/project-context.mdc` → sección "Recursos del equipo".
- **Sizing canónico**: `rules/teams/mobile-core/jira-standards.mdc` (escala Fibonacci de SP).
- **Capacidad histórica**: usar `sprint-planning-assistant` (Paso 7–8) sobre los sprints del quarter anterior para estimar throughput.

Si alguno de esos archivos no existe o falta info, **preguntar antes** de avanzar.

## Outputs esperados

Al final del proceso debe quedar. Antes de crear o actualizar cada archivo bajo `reports/`, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports):

1. **`reports/q{N}-{YYYY}-planning/candidates.md`** — catálogo deduplicado de candidatos.
2. **`reports/q{N}-{YYYY}-planning/scoring.md`** — matriz KR-Iniciativa con KAS, C, E, PriorityScore.
3. **`reports/q{N}-{YYYY}-planning/dependencies.md`** — dependencias internas y con squads externos.
4. **`reports/q{N}-{YYYY}-planning/proposal.md`** — propuesta final con buckets MoSCoW + capacidad asignada.
5. **Roadmap Mobile Core actualizado** (filas del quarter activo con estado, sizing y prioridad).
6. **Épicas creadas/actualizadas en Jira** para cada Must/Should con `Quarter` y prioridad.

---

## Workflow

Ejecutar paso a paso. **Esperar confirmación del usuario** antes de pasar al siguiente.

---

### Paso 1 — Definir alcance y capacidad

Recolectar/confirmar:

- **Quarter activo**: ej. `2026 Q3` — formato exacto que usa la planilla.
- **Sprints incluidos**: número de sprints del quarter (típicamente 6 sprints × 14 días = 12 semanas).
- **Capacidad por sprint**: tomar baseline de los últimos 2–3 sprints del quarter anterior usando `sprint-planning-assistant` (Paso 7–8). Calcular SP_promedio_por_sprint × N_sprints = **capacidad total del quarter**.
- **Reservas obligatorias**: BAU (Tren de Release, soporte, métricas mensuales) — descontar del total.

Mostrar tabla:

| Métrica | Valor |
|---|---|
| Quarter | … |
| Sprints | … |
| SP/sprint promedio (histórico) | … |
| SP totales | … |
| – Reserva BAU (~XX%) | … |
| **SP disponible para iniciativas** | … |

Confirmar con el usuario antes de continuar.

---

### Paso 2 — Recolectar candidatos

Fuentes en orden de prioridad:

1. **Roadmap Mobile Core** — filtrar filas del quarter activo + filas marcadas `WishList` que el equipo quiere considerar. Extraer: `Iniciativa`, `Detalle/Notas`, `Squad/Owner`, `Sizing original`, `Estado`, `Categoría/Pilar` (si existe).
2. **Backlog del proyecto Jira del equipo** (`<PROYECTO_JIRA>`) — épicas con label `quarter-candidate` o etiqueta acordada.
3. **Slack/Confluence** — items mencionados en kickoff de planning, retros, o discoveries del quarter anterior.
4. **Carryover** — iniciativas no terminadas del quarter previo. Marcarlas explícitamente.

Si hay screenshots o pegado manual del usuario, deduplicar contra las fuentes anteriores.

**Output**: aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y escribir `reports/q{N}-{YYYY}-planning/candidates.md` con la siguiente estructura:

```markdown
# Candidatos Q{N} {YYYY} — Mobile Core

## Resumen
- Total candidatos: N
- Carryover: N
- Nuevos: N
- WishList: N

## Catálogo

| # | Iniciativa | Origen | Carryover | Sizing original | Owner sugerido | Notas |
|---|---|---|---|---|---|---|
| 1 | … | Roadmap fila 199 | No | XXL | TBD | … |
```

Validar con el usuario que la lista está cerrada antes de scorearla.

---

### Paso 3 — Scoring KR Alignment

Para cada candidato, completar la matriz contra los **11 KRs** definidos en `krs-roadmap.mdc` (Pilar 1: 4 KRs, Pilar 2: 6 KRs, Pilar 3: 1 KR).

Usar la rúbrica de la rule:

- **3** = directo, **2** = indirecto, **1** = tangencial, **0** = nulo.

**Output**: aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y escribir `reports/q{N}-{YYYY}-planning/scoring.md`:

```markdown
# Scoring Q{N} {YYYY} — KR Alignment

## Matriz

| Iniciativa | 1.1 | 1.2 | 1.3 | 1.4 | 2.1 | 2.2 | 2.3 | 2.4 | 2.5 | 2.6 | 3.1 | KAS | C | T-shirt | SP | PriorityScore |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Iniciativa de ejemplo | 0 | 1 | 0 | 0 | 3 | 2 | 3 | 2 | 0 | 0 | 1 | 12 | 1.0 | XXL | 80 | 0.15 |
```

**Reglas para puntuar**:

- Justificar **toda casilla ≥ 2** en una nota al pie (`> Iniciativa X — KR 2.3: implementa el core multitenant directamente, mueve el % de reutilización`).
- Si el equipo discrepa en una puntuación, marcar `?` y agendar discusión separada.
- Confidence: leer la rúbrica de `krs-roadmap.mdc` (Alta=1.0, Media=0.7, Baja=0.5).
- PriorityScore = `(KAS × C) / SP`.

**Convención de redondeo**: SP usa el valor central del rango T-shirt (XS=1.5, S=4, M=8, L=20, XL=40, XXL=80).

Mostrar la matriz ordenada por **PriorityScore descendente**.

---

### Paso 4 — Detectar dependencias

Para cada candidato (especialmente Top 15 por PriorityScore):

1. **Dependencias internas Mobile Core** — orden de ejecución (¿X bloquea a Y?).
2. **Dependencias con squads externos** — listar squad, contacto, naturaleza de la dependencia, fecha tentativa de necesidad, y si ya hay confirmación.
3. **Dependencias técnicas/infra** — librerías core, foundations, plataforma de despliegue, AWS, etc.
4. **Dependencias regulatorias / compliance / seguridad** — flagear cuando aplique.

**Output**: aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y escribir `reports/q{N}-{YYYY}-planning/dependencies.md`:

```markdown
# Dependencias Q{N} {YYYY}

## Internas

| Iniciativa | Bloquea a | Nota |
|---|---|---|

## Externas (squads)

| Iniciativa | Squad externo | Contacto | Naturaleza | Necesario antes de | Confirmado |
|---|---|---|---|---|---|

## Técnicas / Infra

| Iniciativa | Componente | Riesgo | Mitigación |
|---|---|---|---|

## Regulatorias / Seguridad

| Iniciativa | Tipo | Deadline | Owner |
|---|---|---|---|
```

Marcar con **🔴** las que tienen dependencia externa **no confirmada** — son riesgo de slip.

---

### Paso 5 — Workshop de priorización (MoSCoW)

Llevar la matriz de scoring + dependencias al equipo. Asignar cada candidato a un bucket:

- **Must** — top de PriorityScore + commitments externos. Suma de SP ≤ ~70% de la capacidad disponible.
- **Should** — siguiente tier. Suma de SP llena hasta ~95% de la capacidad.
- **Could** — buffer (5%) o reemplazos si Must se descomprime.
- **Won't (this Q)** — fuera del quarter, vuelta al backlog.

**Reglas duras**:

- Ningún candidato con KAS = 0 puede entrar a Must o Should.
- Toda iniciativa Must con dependencia externa **no confirmada** dispara una **acción explícita de confirmación** (Slack/email a contacto cross-squad) que queda registrada antes de cerrar el quarter.
- Carryover entra en Must solo si se justifica que sigue alineado con KRs del nuevo quarter (no por inercia).

---

### Paso 6 — Validar capacidad

Suma de SP de Must + Should vs `SP disponible` del Paso 1:

| Bucket | SP | % capacidad |
|---|---|---|
| Must | … | … |
| Should | … | … |
| Buffer (Could) | … | … |
| **Total** | … | … |

Si excede 100%: pedir al usuario que mueva candidatos de Should a Won't, o que aumente Confidence/justifique reducir alcance de un Must.

Si está < 80%: revisar si quedaron candidatos relevantes en Won't que conviene subir.

---

### Paso 7 — Formalizar

Ejecutar **solo después de aprobación explícita** del usuario sobre la propuesta final.

#### 7.1 Generar `proposal.md`

Aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports) y escribir `reports/q{N}-{YYYY}-planning/proposal.md`:

```markdown
# Propuesta Q{N} {YYYY} — Mobile Core

## Capacidad
[tabla del Paso 1]

## Must
| # | Iniciativa | Owner | T-shirt | SP | KAS | KRs primarios | Dependencias |
|---|---|---|---|---|---|---|---|

## Should
…

## Could (buffer)
…

## Won't (this Q)
| Iniciativa | Motivo de descarte |
|---|---|

## Acciones de seguimiento
- [ ] Confirmar dependencia externa con squad X (responsable: …, deadline: …)
- [ ] Crear épica PROJ-XXX para Iniciativa Y
- [ ] Actualizar fila NN del Roadmap Mobile Core
```

#### 7.2 Crear/actualizar épicas en Jira

Para cada Must y Should:

- Si la épica ya existe: editar para asignar el quarter (label `quarter-2026Q3` o como lo defina el equipo) y la prioridad.
- Si no existe: crear épica siguiendo `jira-standards.mdc` y `generacion-de-tickets`. Marcar la épica con el quarter y MoSCoW como label.
- **Mostrar preview** y esperar OK antes de crear (regla de `jira-standards.mdc`).

#### 7.3 Actualizar Roadmap Mobile Core

Vía browser MCP, abrir `<URL_ROADMAP_EQUIPO>`:

- Marcar cada Must/Should como `Priorizado` con el sizing acordado.
- Mover los Won't a la sección WishList o quarter siguiente.
- Reportar cada celda actualizada al usuario.

#### 7.4 Comunicar dependencias externas

Generar borrador de mensaje (Slack o email) para cada squad externo con dependencia. Esperar OK antes de enviar.

```markdown
Hola <squad>, en Mobile Core estamos cerrando Q{N}.
Para la iniciativa **<X>** necesitamos <dep concreta> antes de <fecha>.
¿Podemos coordinar una sync esta semana para confirmar viabilidad?
```

---

### Paso 8 — Documentar y cerrar

- Dejar guardados los 4 archivos `.md` (`candidates`, `scoring`, `dependencies`, `proposal`) en `reports/q{N}-{YYYY}-planning/`. Antes de crearlos o actualizarlos, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports). Commitearlos solo si el usuario lo pide, avisando que tienen contactos y datos internos.
- Crear (o actualizar) entrada en Confluence del equipo con resumen ejecutivo (≤ 1 página). Si los archivos no están en el repo, no enlazarlos como si estuvieran versionados: referenciar la ruta local o pegar el resumen.
- Agendar checkpoint de mid-quarter review en el calendario del EM.

---

## Reglas

- **Nunca crear o editar tickets/épicas/celdas de roadmap sin aprobación explícita** (regla de `jira-standards.mdc`).
- **Nunca inventar candidatos, sizings, ni puntuaciones**: si falta info, preguntar al usuario o flagear como `?`.
- Toda iniciativa que entra al quarter debe tener KAS > 0 sobre al menos un KR.
- El sizing debe estar siempre en **dos unidades**: T-shirt (Roadmap) y SP equivalente (Jira), usando el mapping de `krs-roadmap.mdc`.
- Si el equipo cambia los KRs (renombre, agrega o elimina), **actualizar primero `krs-roadmap.mdc`** y luego volver a correr Paso 3 sobre los candidatos.

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Correr `git ls-files --error-unmatch <ruta>`. Si ya está versionado, avisar que git lo sigue registrando y que una línea en `.gitignore` no alcanza sin `git rm --cached <ruta>`; no correrlo sin confirmación.
3. Correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo (relativa a esa raíz). Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después de agregarla, volver a chequear. Otra salida: no se pudo comprobar; avisarlo como si no estuviera ignorado.
4. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.

## Ver también

- Rúbricas y ejemplos de scoring: [reference.md](reference.md)
- KRs y framework canónico: `rules/teams/mobile-core/krs-roadmap.mdc`
- Sizing y campos Jira: `rules/teams/mobile-core/jira-standards.mdc`
- Capacidad histórica: `skills/sprint-planning-assistant/SKILL.md` (Paso 7–8)
