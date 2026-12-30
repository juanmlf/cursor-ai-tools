# `jira-ticket-generator`

**Tipo:** skill global (se instala para todos los equipos).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill jira-ticket-generator -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/`; esas rules siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Convierte contexto informal (requisitos de producto, hilos de Slack, notas de reunión, diagramas, debates técnicos) en tickets de Jira accionables con una estructura fija: **Objetivo → Alcance → Fuera de Alcance → Criterios de Aceptación**. Opcionalmente los crea o edita en Jira vía el MCP de Atlassian, siempre con aprobación previa.

## Cuándo se activa

Cuando pedís tickets de Jira, ítems de backlog, user stories desglosadas en tareas o criterios de aceptación, o cuando el input es contexto desordenado que tiene que volverse trabajo de ingeniería. También la invocan otras skills (sprint planning, seguimiento de objetivos) para crear tickets.

## Requisitos

- Para crear/editar en Jira: MCP de Atlassian instalado y autenticado (ver README principal → "Integración con Jira / Atlassian").
- Recomendado: `rules/teams/<equipo>/jira-standards.mdc` del equipo activo (ids de custom fields y formato de sprint).

## Paso a paso

1. **Lee las reglas del equipo:** si existe `jira-standards.mdc` (y su `jira-standards.local.mdc`), las aplica por encima del comportamiento genérico.
2. **Lee todo el contexto** que le pasaste (texto, links, archivos).
3. **Pide lo que falta:** épica, sprint, story points o alcance técnico crítico (contratos de API, métricas, estados de error). No inventa.
4. **Muestra el borrador completo** del ticket: título, las cuatro secciones y los campos.
5. **Espera tu aprobación explícita** antes de tocar Jira.
6. **Crea o edita** el issue en una sola operación.
7. **Verifica** releyendo el issue creado: si Jira pisó la descripción con un template, la corrige al borrador aprobado.

## Qué genera

Borradores de tickets en Markdown estándar (sin emojis) y, si lo aprobás, los issues en Jira.

## Límites

- Nunca crea ni edita sin aprobación explícita.
- Si falta información crítica, pregunta; solo avanza con supuestos si se lo pedís, y en ese caso agrega una sección "Dudas Técnicas a Definir".
