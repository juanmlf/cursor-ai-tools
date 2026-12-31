---
name: review-prd-readiness
description: >-
  Revisa un PRD o borrador de PRD con lente de Product Manager: completitud
  contra el template canónico, gaps de producto, inconsistencias y redundancias,
  score y status, preguntas abiertas y recomendaciones de edición. Soporta texto
  pegado, Google Docs, Confluence y tickets Jira. Usa el contexto del equipo
  activo (setup). Usar cuando el usuario pida revisar, validar, auditar o
  chequear un PRD, product requirements document, borrador de iniciativa, o
  mencione review-prd-readiness.
---

# Review PRD Readiness

Skill cross-team. Evalúa PRDs **solo desde Producto (PM)**. El detalle de
arquitectura, contratos, desglose técnico y plan de implementación pertenece al
**RFC**, no a este review — no armar checklist EM profundo. Si el PRD se mete
en diseño técnico (reemplazando al RFC) o deja ambigüedad de producto que
bloquearía un discovery/RFC, reportarlo como gap o recomendación de edición PM.

## Contexto de equipo (obligatorio)

Antes de analizar:

1. Cargar el contexto del **equipo activo** (el instalado via `./setup.sh --team …`):
   - `project-context.mdc` (stack, **stakeholders**, analytics, constraints)
   - `krs-roadmap.mdc` si existe (alineación con KRs / priorización del quarter)
2. Si no se puede determinar el equipo activo, **preguntar** antes de continuar.
3. **Stakeholders:** leer la sección del equipo activo (p. ej. `Stakeholders
   (producto / iniciativas)` en `project-context.mdc`). Esa lista es **por
   equipo**, no hardcodeada en esta skill.
   - Si el equipo **no** documenta stakeholders: inferir solo lo que el PRD
     nombra con claridad, o **preguntar al usuario** antes de evaluar adopción /
     audiencia. No inventar Care, soporte u otros roles.
   - Si el PRD nombra stakeholders distintos a los del contexto, priorizar el
     PRD para esa iniciativa y señalar la diferencia en el review.
4. Usar el resto del contexto para coherencia (stack, tenants, métricas, etc.).
   No inventar datos.

## Fuentes de entrada

Detectar el tipo de input y cargar el contenido completo antes de puntuar:

| Fuente | Cómo obtenerlo |
|---|---|
| Texto pegado / Markdown local | Usar el contenido tal cual |
| Google Doc (`docs.google.com/document/d/<id>/…`) | Extraer `fileId` de la URL → Google Drive `read_file` |
| Confluence (URL o page id) | Atlassian `getConfluenceContent` con `content_url` o `content_id` |
| Jira (key tipo `PROJ-123` o URL de issue) | Atlassian `getJiraIssue`; si el PRD está en descripción/adjunto/enlace, seguir ese enlace |

Si el acceso falla (permisos MCP, doc privado), pedir el contenido pegado o
acceso. No inventar el PRD.

## Paso 0 — Calibración (obligatorio, antes del resto)

No cargar el PRD a revisar ni puntuar hasta cerrar este paso.

1. Buscar `docs/prd-calibracion.md`. Git puede no ignorarlo: chequear antes de escribir (ver [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports)).
2. Si existe, leerlo entero. Es el criterio del equipo: PRDs de referencia y qué se exige, o queda N/A, según el tipo de iniciativa. Ese criterio pisa los patrones genéricos de [reference.md](reference.md) sección 4.
3. Si no existe, **detenerse** y pedirle al usuario los documentos de calibración antes de seguir: dos o tres PRDs que el equipo ya considere buenos (texto o links) y, si los tiene, qué secciones son exigibles según el tipo. Ofrecer guardarlos en `docs/prd-calibracion.md`. Antes de escribir, aplicar [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).
4. Seguir solo con ese material, o si el usuario dice explícitamente que revise sin calibrar. En ese caso usar solo los patrones genéricos de reference.md sección 4 y decirlo en el reporte.

## Workflow

1. Completar el Paso 0.
2. Cargar contexto del equipo activo.
3. Cargar el PRD desde la fuente indicada.
4. Identificar `Tipo de Iniciativa` y `Estado` (metadata).
5. Evaluar contra el template canónico — ver [reference.md](reference.md) — aplicando la calibración del Paso 0.
6. Detectar inconsistencias y redundancias (solo las reales; ver reglas abajo).
7. Emitir el reporte en **español** con el formato de salida de abajo.
8. **No** reescribir el PRD completo. Solo gaps, hallazgos y recomendaciones de edición.

## Qué evaluar (lente PM)

### Completitud vs template

Secciones canónicas (detalle en [reference.md](reference.md)):

0. Metadata (Autor/Equipo, Tipo, Q, Estado) + título `PRD - …`
1. Objetivo
2. Contexto y Problemática
3. Propósito: El Qué y el Para Qué
4. Gestión de Herramientas y Permisos *(o equivalente)*
5. Pilar central de la iniciativa *(migración, capacidades, discovery, etc.)*
6. Documentación y adopción *(solo si aplica — ver abajo)*
7. Alcance (dentro / fuera)
8. Evolución Posterior *(qué queda fuera de este Q, si hay algo)*
9. Métricas de Éxito
10. Definition of Done
11. Roadmap Resumido *(opcional según tipo — ver abajo)*

**Adaptación por tipo:** no penalizar títulos distintos si cubren el mismo rol.
Placeholders `{{…}}`, ítems vacíos o headings sin cuerpo = incompleto.

### Cómo citar secciones del PRD

Siempre **número + título** tal como figuran en el documento bajo review.
**Nunca** usar el símbolo `§` ni citas solo numéricas.

- Correcto: `sección 6 "Consideraciones técnicas iniciales"`
- Correcto: `sección 4 "Alcance" → Fuera de alcance`
- Incorrecto: `§6`, `sec. 4`, `§4 vs §5`

Si el hallazgo es una **ausencia** respecto al template (no existe en el PRD),
citar el nombre del template: `falta del template: "Documentación y Promoción"`.

### Gaps — reglas de interpretación (evitar falsos positivos)

**Objetivo / "puntos clave":** En el template, bajo Objetivo hay una lista
"Puntos clave" (bullets que desglosan el objetivo). **No** marcar gap solo
porque falte esa lista si el párrafo de Objetivo ya es claro y accionable.
Sugerir puntos clave solo si el objetivo es vago o mezcla varios frentes sin
separarlos. En el reporte, si se menciona, explicar: *“puntos clave = bullets
bajo Objetivo en el template”*.

**Documentación y adopción (template "Documentación y Promoción"):** No es
“más documentación interna del squad”. Es si los **stakeholders primarios del
equipo activo** (u otros que el PRD nombre) deben enterarse, adoptar un cambio
o usar una capacidad nueva (demo, canales, guías breves).
- Si la iniciativa es transparente para esa audiencia → **N/A** con una línea.
  No es gap.
- No inventar audiencias (Care, soporte, etc.) que no estén en el contexto del
  equipo ni en el PRD.

**Roadmap (template §11):** **No exigir** un roadmap de implementación cuando
el *cómo* aún depende de Discovery/RFC. No inventar fases ni fechas.  
- Un bloque tipo “Proceso de ejecución: Discovery → RFC → Implementación” es
  **marco de trabajo**, no roadmap de producto: no pedirlo como roadmap ni
  pedirlo duplicado dentro de Alcance.
- Gap de roadmap solo si el PRD **afirma** fases/fechas de entrega y están
  vacías, contradictorias o incompatibles con el alcance del Q.
- Si falta claridad, el gap correcto suele ser: **qué compromete este Q**
  (outcome / DoD del quarter), no “falta roadmap”.

**Evolución posterior:** Opcional si no hay una fase siguiente conocida. Útil
cuando hay fuera-de-alcance que sí se retomará después; no inventar roadmap
futuro.

### Inconsistencias y redundancias (juntos)

- **Inconsistencia:** dos afirmaciones que no pueden valer a la vez (alcance
  vs fuera de alcance; Alcance promete “implementación definitiva” mientras el
  DoD/proceso asume que la causa aún se investiga; métrica vs DoD, etc.).
- **Redundancia:** el mismo concepto, requisito o frase se repite en dos o más
  secciones **sin aportar valor nuevo** (sin números, matices, ejemplos,
  límites ni consecuencias adicionales). Incluye copy-paste y paráfrasis que
  no suman.  
  Está bien que Contexto o Para Qué desarrollen el problema una vez con más
  sustancia; si solo reiteran lo mismo que Objetivo sin dato ni ángulo nuevo,
  marcarlo.

Cada hallazgo cita secciones con **número + título**.

### Preguntas abiertas

Lista priorizada de lo que Producto debe resolver antes de dar el PRD por listo.
**Escribir cada pregunta completa y clara** (como se la haría a un PM en una
revisión), no un resumen corto. Combinar cobertura típica: compromiso del Q,
baseline/fuente de métricas, targets indefinidos, tenants/segmentos, owners y
dependencias entre stakeholders del equipo. No convertir en spike técnico (RFC).

### Recomendaciones de edición

Localizadas, citando `sección N "Título"`.  
**No** recomendar copiar el contenido de “Proceso de ejecución” hacia Alcance
(quedaría redundante). Si el problema es ambigüedad de compromiso del Q,
ajustar **Alcance** y/o **DoD** para decir qué cierra en el quarter; dejar el
proceso como marco si aporta.

### Señal RFC (opcional)

Emitir **solo** si el PRD presenta decisiones técnicas como **hechas** (repo,
status code, diseño elegido) sin etiquetarlas como hipótesis.  
Si el doc ya dice que el cómo va al Discovery/RFC y lista inputs/hipótesis →
**Señal RFC: Ninguno.** No repetir lo que el PRD ya delimita bien.

## Score y status

| Score | Status |
|---|---|
| ≥ 85 | Listo |
| 60–84 | Casi listo |
| < 60 | No listo |

- **Completitud (0–50):** metadata + secciones aplicables (no penalizar N/A
  justificados: adopción, roadmap, evolución)
- **Calidad PM (0–30):** problema/valor, alcance del Q, métricas y DoD
- **Coherencia (0–20):** restar solo por inconsistencias/redundancias reales

Detalle en [reference.md](reference.md).

## Formato de salida (obligatorio, español)

```markdown
# Review PRD — <título>

**Equipo activo:** <nombre>
**Fuente:** <pegado | Google Doc | Confluence | Jira KEY> — <link o nota>
**Tipo / Q / Estado (del PRD):** <…>

## Veredicto
- **Score:** <0–100>/100
- **Status:** <Listo | Casi listo | No listo>
- **Resumen:** <1–2 oraciones>

## Gaps de producto
- <gap> — sección <N> "<título>" (o "falta del template: …") — por qué importa

## Inconsistencias y redundancias
- **Inconsistencia:** <descripción> — sección <N> "<título>" vs sección <M> "<título>"
- **Redundancia:** <descripción> — dónde se repite (solo copy-paste / requisito duplicado)

## Preguntas abiertas
1. <pregunta>
2. …

## Recomendaciones de edición
1. <cambio concreto en sección <N> "<título>">
2. …

## Señal RFC (si aplica)
- <solo si el how figura como decidido; si no, "Ninguno.">
```

Si una sección no tiene hallazgos, escribir `Ninguno.` (no omitir el heading).

## Reglas

- Idioma del reporte: **español**.
- No inventar contenido del PRD ni del equipo.
- No proponer un PRD corregido completo.
- No crear/editar tickets Jira ni páginas Confluence como parte de esta skill.
- No invocar `jira-ticket-generator` ni flujos de sprint desde aquí.
- Tono: directo, analítico, accionable.

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Correr `git ls-files --error-unmatch <ruta>`. Si ya está versionado, avisar que git lo sigue registrando y que una línea en `.gitignore` no alcanza sin `git rm --cached <ruta>`; no correrlo sin confirmación.
3. Correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo (relativa a esa raíz). Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después de agregarla, volver a chequear. Otra salida: no se pudo comprobar; avisarlo como si no estuviera ignorado.
4. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.
