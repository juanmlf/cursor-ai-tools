# `review-prd-readiness`

**Tipo:** skill global. Usa el contexto del equipo activo para definir la audiencia.

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill review-prd-readiness -g -a cursor
```

Esa instalación copia la carpeta de la skill. Esta skill lee `rules/`; esas rules siguen necesitando `./setup.sh` o esos archivos instalados de otra forma. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Revisa un PRD (o un borrador) con lente de Product Manager y dice si está listo para alinear: completitud contra un template canónico, gaps de producto, inconsistencias y redundancias reales, score 0–100 con status (Listo / Casi listo / No listo), preguntas abiertas y recomendaciones de edición puntuales. No evalúa diseño técnico: eso corresponde al RFC.

## Cuándo se activa

Cuando pedís revisar, validar, auditar o chequear un PRD, un product requirements document o un borrador de iniciativa.

## Requisitos

- El PRD como texto pegado, Markdown local, Google Doc (MCP de Google Drive), página de Confluence o ticket de Jira (MCP de Atlassian).
- Equipo activo con `project-context.mdc`, idealmente con la sección "Stakeholders". Si existe, también usa `krs-roadmap.mdc`.
- Documentos de calibración en `docs/prd-calibracion.md`. Este repo ignora `docs/`; en otro proyecto depende de su `.gitignore`, y la skill lo chequea antes de escribir. Si el archivo no está, la skill lo pide y no sigue hasta tenerlo, salvo que indiques que revise sin calibrar.

## Paso a paso

1. **Calibra, antes que nada.** Lee `docs/prd-calibracion.md`. Si no existe, te pide dos o tres PRDs de referencia (o el criterio de qué es exigible según el tipo) y ofrece guardarlos ahí. No carga el PRD a revisar hasta cerrar este paso, salvo que le digas que siga sin calibrar.
2. **Carga el contexto del equipo** (stakeholders, stack, KRs). Si no puede determinar el equipo, pregunta.
3. **Carga el PRD completo** desde la fuente indicada. Si no tiene acceso, te pide el contenido.
4. **Identifica tipo de iniciativa y estado** desde la metadata.
5. **Evalúa contra el template** sección por sección, con el criterio del paso 1. No penaliza títulos distintos que cumplan el mismo rol ni secciones N/A justificadas (adopción, roadmap, evolución).
6. **Detecta inconsistencias y redundancias** reales, citando sección por número y título.
7. **Calcula el score:** completitud (0–50), calidad PM (0–30) y coherencia (0–20).
8. **Emite el reporte** en español con veredicto, gaps, inconsistencias, preguntas abiertas, recomendaciones y "Señal RFC" (solo si el cómo aparece como decidido).

## Qué genera

Un reporte de review en Markdown en el chat.

## Límites

- No reescribe el PRD completo ni lo edita.
- No crea tickets ni páginas, y no dispara otras skills.
- No inventa audiencias, contenido ni datos del equipo.
