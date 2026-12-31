# `prioritize-quarter-initiatives`

**Tipo:** skill del equipo `mobile-core` (se instala con `./setup.sh --team mobile-core`).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill prioritize-quarter-initiatives -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/teams/mobile-core/`; esas rules siguen necesitando `./setup.sh --team mobile-core` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../../../README.md).

## Para qué sirve

Orquesta el armado de un quarter: calcula la capacidad disponible, cierra la lista de candidatos, los puntúa contra los KRs del equipo, detecta dependencias, arma la propuesta MoSCoW validada contra capacidad y la formaliza en Jira y en la planilla de roadmap.

## Cuándo se activa

Cuando pedís "armar el Q", planificar el quarter, priorizar iniciativas, hacer scoring de candidatos, comparar contra KRs o definir dependencias del trimestre.

## Requisitos

- `rules/teams/mobile-core/krs-roadmap.mdc`: KRs y framework de scoring (KAS, Confidence, T-shirt → SP, PriorityScore, MoSCoW).
- `rules/teams/mobile-core/project-context.mdc` → "Recursos del equipo": `<URL_ROADMAP_EQUIPO>`; y sección Jira: `<PROYECTO_JIRA>`.
- Capacidad histórica de los últimos sprints (la calcula `sprint-planning-assistant`).
- MCP de Atlassian y un browser MCP con acceso a la planilla.

## Paso a paso

1. **Alcance y capacidad:** quarter, cantidad de sprints, SP por sprint histórico, reserva BAU → SP disponibles.
2. **Candidatos:** roadmap del equipo, backlog de Jira, Slack/Confluence y carryover, deduplicados → `candidates.md`.
3. **Scoring:** cada candidato contra cada KR (0–3), Confidence, sizing → PriorityScore = (KAS × C) / SP → `scoring.md`.
4. **Dependencias:** internas, con otros squads (marca las no confirmadas), técnicas y regulatorias → `dependencies.md`.
5. **Workshop MoSCoW:** Must ≤ ~70% de la capacidad, Should hasta ~95%, Could como buffer. Nada con KAS = 0 entra a Must/Should.
6. **Validar capacidad:** si se pasa del 100% o queda por debajo del 80%, propone ajustes.
7. **Formalizar (con aprobación):** `proposal.md`, épicas en Jira, filas del roadmap actualizadas y borradores de mensajes a squads externos.
8. **Documentar y cerrar:** deja los 4 archivos en `reports/q{N}-{YYYY}-planning/` (se commitean solo si lo pedís; tienen contactos y datos internos), resumen para Confluence y checkpoint de mid-quarter.

## Qué genera

`reports/q{N}-{YYYY}-planning/` con `candidates.md`, `scoring.md`, `dependencies.md` y `proposal.md` (que git los ignore depende del `.gitignore` de tu proyecto; la skill lo chequea antes de escribir). Se commitean solo si lo pedís, porque tienen contactos y datos internos. Épicas en Jira y celdas del roadmap actualizadas tras tu OK.

## Límites

- No crea ni edita épicas ni celdas sin aprobación explícita.
- No inventa candidatos, sizings ni puntuaciones: marca `?` lo que esté en duda.
