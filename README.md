# cursor-ai-tools.

Configuración de IA para [Cursor](https://www.cursor.com) orientada a equipos de ingeniería: **sub-agentes**, **rules** y **skills** que se instalan una sola vez y quedan disponibles en todos tus proyectos. Se adapta por **rol** (Engineering Manager, Product Manager, Tech Lead) y por **equipo** (stack, Jira, rituales).

El repo es público y genérico: los datos propios de tu organización (URLs internas, ids, personas, roadmap) no se versionan. Viven en archivos locales (ver [Configuración local](#configuración-local-datos-privados)). La licencia es [MIT](LICENSE).

Este repositorio se creó con la colaboración de Lucas Sequeira, Juan Leruga, Eric Fumarola, Eric Faijoo, Nicolas Romagnoli y Alan Mayo Landolfi.

---

## Qué incluye

| Componente | Qué es | Dónde se instala |
|---|---|---|
| **Sub-agentes** (`agents/`) | Especialistas que Cursor invoca cuando la tarea encaja con su descripción (backend, frontend, PR review, tickets, sprints). | `~/.cursor/agents/` |
| **Rules** (`rules/`) | Instrucciones persistentes: comportamiento base, rol y contexto del equipo. | `~/.cursor/rules/` |
| **Skills** (`skills/`) | Flujos paso a paso que el agente carga bajo demanda (sprint planning, objetivos, review de PRDs…). | `~/.agents/skills/` |

La instalación completa (`./setup.sh`) deja todo como **symlinks** al repo: un `git pull` actualiza lo que Cursor usa. También podés instalar **una skill sola** con el CLI de skills; ver [Instalar una skill](#instalar-una-skill).

---

## Comunidad y feedback

Si llegaste desde LinkedIn u otra red: este repo es el lugar para continuar la conversación.

| Querés… | Usá |
|---|---|
| Preguntar cómo instalarlo o adaptarlo a tu equipo | [Discussions → Q&A](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=q-a) |
| Proponer una skill o mejora | [Discussions → Ideas](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=ideas) |
| Mostrar cómo lo usaste en tu contexto | [Discussions → Show and tell](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=show-and-tell) |
| Reportar un bug concreto (setup, skill, docs) | [Issues](https://github.com/juanmlf/cursor-ai-tools/issues/new/choose) |
| Contribuir código o docs | [CONTRIBUTING.md](CONTRIBUTING.md) ([EN](CONTRIBUTING.en.md)) |

Preferimos **Discussions** para dudas e ideas. Los **Issues** quedan para trabajo accionable ya acotado.

---

## Requisitos

- **[Cursor Desktop](https://www.cursor.com/download)**.
- **Git**.
- **macOS o Linux** (en Windows, usar WSL2): el setup es un script bash que crea symlinks.
- Para instalar una skill sola: **Node.js** (el CLI de skills pide 22.20 o superior) y `npx`.
- Opcional, según las skills que uses: MCP de **Atlassian** (Jira/Confluence), **Slack**, **Google Drive** y un **browser MCP** (por ejemplo Playwright). Ver [Integraciones](#integraciones-mcp).

---

## Instalación paso a paso

**1. Clonar el repo en una carpeta permanente** (los symlinks apuntan ahí; no lo muevas después):

```bash
git clone https://github.com/juanmlf/cursor-ai-tools.git ~/cursor-ai-tools
cd ~/cursor-ai-tools
```

**2. Dar permisos de ejecución al setup:**

```bash
chmod +x setup.sh
```

**3. Correr el setup:**

```bash
./setup.sh
```

El script hace `git pull`, instala la base (agentes, rules core y skills globales), instala los roles y te pide elegir un equipo. Para instalar solo tu rol o un equipo concreto, ver [Opciones del setup](#opciones-del-setup).

**4. Si tu equipo no existe todavía, crearlo** (ver [Agregar un equipo nuevo](#agregar-un-equipo-nuevo)):

```bash
./setup.sh --init-team mi-equipo
```

**5. Cargar tus datos privados** en los archivos `*.local.mdc` del equipo (ver [Configuración local](#configuración-local-datos-privados)) y volver a correr `./setup.sh --team <equipo>` para enlazarlos.

**6. Conectar las integraciones** que necesiten tus skills (como mínimo Atlassian si vas a trabajar con Jira). Ver [Integraciones](#integraciones-mcp).

**7. Verificar:**

```bash
ls -l ~/.cursor/agents ~/.cursor/rules ~/.agents/skills
```

Deberías ver symlinks apuntando a `~/cursor-ai-tools/...`. En Cursor, abrí el chat en modo **Agent** y pedí, por ejemplo, "armame un mensaje de commit": se debería activar `commit-formatter`.

---

## Instalar una skill

Para probar o usar **una** skill sin clonar el repo, instalala con el CLI de skills. El comando queda disponible en todos tus proyectos (`-g`) y apunta a Cursor (`-a cursor`). Ejemplo con `commit-formatter`:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill commit-formatter -g -a cursor
```

Antes de correr `skills add` o `skills update` sobre una instalación existente de `calculo-fte` o `set-collaborator-objectives`, copiá `mapperUsuarios.txt` y los archivos de Skill Matrix a `~/.agent-skills-data/calculo-fte/` y `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/`. El CLI borra lo que haya dentro de la carpeta de la skill, y esta versión no puede proteger las copias que ya están ahí.

Cambiá `commit-formatter` por el nombre de la skill. Cada README de skill trae el comando con su nombre real. Las skills de un equipo usan el mismo repo y el mismo `--skill <nombre>`.

`skills@latest` es la última versión del CLI en npm. El repo público alcanza: no hace falta publicarlo en un registro ni listarlo antes de instalar.

Esa instalación copia la carpeta de esa skill (`SKILL.md`, `README.md` y sus recursos) a `~/.agents/skills/`. No instala agentes, rules ni el contexto del equipo. Las skills que leen `rules/` siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa (agentes, rules, skills y contexto de equipo) sigue siendo [Instalación paso a paso](#instalación-paso-a-paso).

Los dos caminos usan `~/.agents/skills/<nombre>`. Si ya tenés el symlink de `setup.sh`, una instalación posterior con el CLI puede reemplazarlo. `setup.sh` no restaura el symlink mientras la copia del CLI siga en `~/.agents/skills/<nombre>`; para recuperarlo, mové esa carpeta fuera de `~/.agents/skills` y volvé a correr `./setup.sh`. Para el flujo de equipo completo, usá `setup.sh`.

---

## Opciones del setup

| Comando | Qué instala |
|---|---|
| `./setup.sh` | Base + todos los roles + pregunta el equipo |
| `./setup.sh all` | Todo sin preguntas (equipo: `mobile-core`) |
| `./setup.sh --role em` | Base + solo el rol EM + pregunta el equipo |
| `./setup.sh --role pm` | Base + solo el rol PM + pregunta el equipo |
| `./setup.sh --role tech-lead` | Base + solo el rol Tech Lead + pregunta el equipo |
| `./setup.sh --team <equipo>` | Base + todos los roles + ese equipo (rules y skills del equipo) |
| `./setup.sh --role em --team <equipo>` | Base + rol EM + ese equipo |
| `./setup.sh --init-team <nombre>` | Crea `rules/teams/<nombre>/` desde `_template/` (no instala nada) |
| `./setup.sh --help` | Ayuda |

La base es invariable: agentes, `rules/core` y skills globales se instalan siempre. Las skills de `skills/teams/<equipo>/` solo se instalan con ese equipo activo.

El script es idempotente: los symlinks correctos no se tocan y los symlinks rotos que apuntaban al repo (por ejemplo, de una skill renombrada) se eliminan solos.

---

## Configuración local (datos privados)

Las rules y skills versionadas usan placeholders del estilo `<EMPRESA>`, `<ORG>.atlassian.net`, `<BOARD_ID>` o `<CHANNEL_ID_EQUIPO>`. Los valores reales se cargan en archivos locales que este repo no versiona; `setup.sh` instala igual los `*.local.mdc`:

| Archivo / carpeta local | Para qué |
|---|---|
| `rules/teams/<equipo>/project-context.local.mdc` | Valores reales del contexto del equipo: sitio y proyecto de Jira, board, contactos, URLs, canales de Slack, capacidad por persona, roadmap. |
| `rules/teams/<equipo>/jira-standards.local.mdc` | Ids propios del sitio de Jira, como el custom field de story points. |
| `rules/teams/<equipo>/krs-roadmap.local.mdc` | KRs y capacidad vigentes del equipo, si no querés publicarlos. |
| `~/.agent-skills-data/set-collaborator-objectives/skill-matrix/{jr,ssr,sr,tl,em}.md` | Marco de carrera de tu organización (se crean desde `_template.md`). Quedan fuera de la carpeta de la skill. |
| `~/.agent-skills-data/calculo-fte/mapperUsuarios.txt` | Mapeo Jira → correo para FTE (se crea desde `mapperUsuarios.template.txt`). Queda fuera de la carpeta de la skill. |
| `docs/` | Documentos personales que leen las skills (objetivos de Vertical, objetivos del EM, registro de pendientes). Este repo los ignora; en otro proyecto depende de su `.gitignore`. |
| `reports/` | Salidas de las skills (planning del quarter, objetivos y seguimiento por colaborador). Este repo los ignora; en otro proyecto depende de su `.gitignore`. |
| `skills/local/`, `skills/teams/<equipo>/local/` | Skills internas que no querés publicar; `setup.sh` las instala igual. |

Cómo lo usa el agente: ante un placeholder, toma el valor del `*.local.mdc` si existe; si no, lo pregunta. Las skills que actualizan datos (por ejemplo, promedios de capacidad o el roadmap en sprint planning) escriben en el `.local.mdc`, nunca en el archivo versionado.

Ejemplo mínimo de `rules/teams/mobile-core/project-context.local.mdc`:

```markdown
---
description: Valores privados del equipo Mobile Core (no versionado).
alwaysApply: false
---

# Mobile Core — valores locales

- <ORG>: mi-empresa
- <JIRA_CLOUD_ID>: 00000000-0000-0000-0000-000000000000
- <PROYECTO_JIRA>: MOB
- <BOARD_ID>: 123
- <CANAL_EQUIPO> / <CHANNEL_ID_EQUIPO>: #mobile-equipo / C0123456789
```

---

## Estructura del repo

```
cursor-ai-tools/
├── agents/                         # Sub-agentes (siempre disponibles)
├── rules/
│   ├── core/                       # Rules activas para todos
│   ├── roles/                      # Una rule por rol (EM, PM, Tech Lead)
│   └── teams/                      # Contexto por equipo (se activa uno)
│       ├── _template/              # Starter para equipos nuevos
│       ├── mobile-core/            # project-context, jira-standards, krs-roadmap
│       ├── backoffice-core/
│       ├── web-core/               # (pendiente de completar)
│       └── ds-core/                # (pendiente de configurar)
├── skills/
│   ├── <skill>/                    # Skills globales: SKILL.md + README.md (+ reference.md)
│   └── teams/<equipo>/<skill>/     # Skills propias de un equipo
├── tests/                          # Suite de regresión (estructura, contratos, fixtures, setup)
├── .github/workflows/              # CI en cada PR
├── setup.sh
└── README.md
```

Cada skill tiene un `SKILL.md` (lo que lee el agente) y un `README.md` (la explicación para personas).

---

## Roles

| Rol | Flag | Qué aporta al agente |
|---|---|---|
| Engineering Manager | `--role em` | Desglose en tickets, criterios técnicos, estimación, dependencias, Definition of Done. |
| Product Manager | `--role pm` | Valor de negocio, user stories, stakeholders, priorización por valor. |
| Tech Lead | `--role tech-lead` | Observabilidad, arquitectura, tickets técnicos, decisiones de diseño. |

Los roles son universales entre equipos; lo que cambia por equipo es el contexto (`rules/teams/`).

---

## Equipos

| Equipo | Stack | Estado |
|---|---|---|
| `mobile-core` | Flutter, Node.js/Fastify, AWS | Configurado (con skills propias) |
| `backoffice-core` | Next.js, React, NestJS, Fastify, TypeScript | Configurado |

Archivos de cada equipo en `rules/teams/<equipo>/`:

| Archivo | Qué define |
|---|---|
| `project-context.mdc` | Stack, contactos, Jira/Confluence, observabilidad, BAU, capacidad, jerarquía de épicas, canal de Slack y recursos que usan las skills del equipo. |
| `jira-standards.mdc` | Formato de tickets, campos obligatorios, preview y aprobación. |
| `krs-roadmap.mdc` *(opcional)* | KRs del equipo y framework de scoring trimestral. |

---

## Agentes

| Agente | Cuándo se activa | Qué hace |
|---|---|---|
| `backend-architect` | Tareas backend, features o decisiones de arquitectura. | Especialista en NestJS, TypeScript, PostgreSQL, TypeORM, Redis y AWS: análisis de impacto, arquitectura modular/hexagonal, testing y seguridad (OWASP). |
| `frontend-specialist` | Tareas frontend, arquitectura UI, performance, seguridad web o UX. | Especialista en React, Next.js, Vite/Webpack, Material UI y Module Federation. |
| `pr-reviewer` | Revisar un PR, una branch o cambios recientes. | Review full-stack enfocado en anti-patrones, seguridad, performance y malas prácticas. |
| `generacion-de-tickets` | Crear tickets a partir de contexto informal. | Genera descripciones Jira con estructura obligatoria. Complementa la skill `jira-ticket-generator`. |
| `creador-de-sprints` | Preparar un sprint rápido. | Versión corta del flujo de sprint; para el flujo completo usar la skill `sprint-planning-assistant`. |

---

## Skills

Las skills se activan solas cuando la conversación encaja con su descripción; también podés nombrarlas explícitamente. Cada una tiene su propio README con el paso a paso y el comando para instalarla sola.

### Globales (todos los equipos)

| Skill | Para qué |
|---|---|
| [`calculo-fte`](skills/calculo-fte/README.md) | FTE y capacidad de un sprint de Jira (reuniones, BAU, sobrecarga por miembro). |
| [`commit-formatter`](skills/commit-formatter/README.md) | Mensajes de commit con Conventional Commits a partir del diff. |
| [`jira-ticket-generator`](skills/jira-ticket-generator/README.md) | Tickets de Jira estructurados desde contexto informal, con creación vía MCP tras aprobación. |
| [`pr-explain`](skills/pr-explain/README.md) | Explica/documenta un PR (niveles básica, con-stack, tutorial) en Markdown o PDF. |
| [`review-prd-readiness`](skills/review-prd-readiness/README.md) | Review de PRDs con lente PM: gaps, inconsistencias, score y status. |
| [`set-collaborator-objectives`](skills/set-collaborator-objectives/README.md) | Definición de objetivos individuales alineados a KRs, Vertical y Skill Matrix. |
| [`sprint-planning-assistant`](skills/sprint-planning-assistant/README.md) | Flujo guiado de sprint planning en 9 pasos (Jira + Slack). |
| [`status-por-iniciativa`](skills/status-por-iniciativa/README.md) | Status, desvíos y riesgo de épicas/stories con carry over proyectado. |
| [`track-collaborator-objectives`](skills/track-collaborator-objectives/README.md) | Seguimiento mensual de objetivos: baseline, valor del mes y accionables. |

### Equipo `mobile-core`

| Skill | Para qué |
|---|---|
| [`prioritize-quarter-initiatives`](skills/teams/mobile-core/prioritize-quarter-initiatives/README.md) | Armado del quarter: capacidad, scoring contra KRs, dependencias y MoSCoW. |
| [`track-slack-pendings`](skills/teams/mobile-core/track-slack-pendings/README.md) | Inventario de pedidos pendientes en Slack con registro must-track. |
| [`hotfix-monthly-metrics`](skills/teams/mobile-core/hotfix-monthly-metrics/README.md) | Resumen mensual de solicitudes de hotfix desde un workflow de Slack. |

---

## Agregar un equipo nuevo

**1. Inicializar la carpeta** (copia `_template/`):

```bash
./setup.sh --init-team mi-equipo
```

**2. Completar los archivos** `rules/teams/mi-equipo/project-context.mdc` y `jira-standards.mdc`. Dejá en el archivo versionado lo que es compartible (stack, convenciones, formato de tickets) y mové los datos privados a `project-context.local.mdc` / `jira-standards.local.mdc`.

**3. (Opcional) Agregar skills propias** en `skills/teams/mi-equipo/<skill>/` con su `SKILL.md` y `README.md`.

**4. Commitear y activar:**

```bash
git add rules/teams/mi-equipo/ skills/teams/mi-equipo/
git commit -m "feat: add mi-equipo team context"
./setup.sh --team mi-equipo
```

Antes de commitear, revisá que no se cuelen datos privados: `git diff --cached`.

---

## Integraciones (MCP)

### Atlassian (Jira / Confluence)

Necesario para las skills que crean o leen tickets.

1. En Cursor, abrí el Command Palette (`Cmd/Ctrl + Shift + P`), buscá **"Install Plugin"** e instalá **Atlassian**.
2. En **Cursor Settings → MCP**, buscá Atlassian y hacé clic en **Authenticate**.
3. Iniciá sesión y, cuando te pregunte el sitio, elegí el de tu organización (`<org>.atlassian.net`), no uno personal o de pruebas.
4. Verificá en el chat (modo **Agent**): "¿Cuál es mi sitio de Jira activo?".

### Slack, Google Drive y browser

- **Slack:** lo usan `sprint-planning-assistant` (Paso 9) y las skills de `mobile-core` que leen o publican en canales. El bot o usuario del MCP tiene que ser miembro de los canales.
- **Google Drive:** lo usan `review-prd-readiness` y `track-collaborator-objectives` para leer documentos.
- **Browser MCP** (por ejemplo `npx @playwright/mcp@latest` con `--user-data-dir` persistente): lo usan las skills que leen planillas de Google Sheets. La primera vez iniciás sesión en Google en esa ventana.

---

## Seguridad

- Nunca commitees tokens, archivos `.env`, exportaciones (`.csv`, `.xlsx`) ni datos de personas: están ignorados por `.gitignore`, pero revisá `git diff --cached` antes de cada commit.
- Mantené los IDs internos, URLs privadas y nombres en los `*.local.mdc`.
- Las skills nunca crean, editan ni publican en Jira o Slack sin mostrar una preview y recibir tu aprobación.
