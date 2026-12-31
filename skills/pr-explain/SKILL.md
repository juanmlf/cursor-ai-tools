---
name: pr-explain
description: >-
  Explica y documenta un Pull Request en Markdown (opcional PDF): overview,
  clusters de archivos, impacto, snippets y diagramas Mermaid. Niveles básica,
  con-stack y tutorial. Usar cuando pidan explicar, documentar o entender un PR,
  o mencionen /pr-explain, pr-explain, "explicame el PR" o "documentá este PR".
---

# PR Explain

Genera un documento que explica **qué cambia un PR**, **cómo se agrupan los
archivos** y **qué produce eso en el codebase**. No es un review de calidad
(para eso está `pr-reviewer`): es documentación pedagógica u operativa.

## Argumentos

| Argumento | Obligatorio | Valores / default |
|---|---|---|
| `pr` | No* | Número (`7`), URL de GitHub, o `rama actual` |
| `nivel` | No | `basica` (default) \| `con-stack` \| `tutorial` |
| `formato` | No | `md` (default) \| `pdf` |

\*Si no hay `pr` ni URL, detectar con `gh`/`git` (ver Paso 1). Si sigue
ambiguo, **preguntar una sola vez**.

Recomendación de invocación:

```text
/pr-explain pr = <número|URL|rama actual>, nivel = <basica|con-stack|tutorial>, formato = <md|pdf>
```

Ejemplos:

- `/pr-explain` → PR de la rama actual vs base, nivel `basica`, Markdown.
- `/pr-explain pr = 7, nivel = con-stack`
- `/pr-explain pr = https://github.com/example/orders-api/pull/7, nivel = tutorial, formato = pdf`
- "Explicame el PR 12 en nivel básica"

Ejemplo de enseñanza (`example/orders-api`; no hace falta clonar otro
producto): el PR #7 agrega `GET /health` y una nota corta en el README.
Excerpt en
[resources/sample-excerpt-orders-api-health.md](resources/sample-excerpt-orders-api-health.md).

## Niveles

| Nivel | Alias | Audiencia | Incluye |
|---|---|---|---|
| **básica** | L1 | Quien ya conoce el stack del repo | Overview + clusters + impacto. Mermaid y snippets **si** cambió arquitectura o comportamiento. |
| **con-stack** | L2 | Quien no conoce todavía el stack del repo | Todo lo de básica + contexto de stack + bibliografía curada + más snippets pedagógicos. |
| **tutorial** | L3 | Walkthrough profundo del cambio | Todo lo de con-stack + walkthrough (por qué existen los patrones, pitfalls, orden de lectura sugerido). **Solo si el usuario lo pide**; no es default. |

Si el usuario no especifica nivel → **basica**.

Plantillas de outline: [resources/outline-basica.md](resources/outline-basica.md),
[resources/outline-con-stack.md](resources/outline-con-stack.md),
[resources/outline-tutorial.md](resources/outline-tutorial.md).
Tips Mermaid: [resources/mermaid-tips.md](resources/mermaid-tips.md).

## Workflow

### Paso 1 — Resolver el target

1. Si hay URL `github.com/<owner>/<repo>/pull/<n>` → usar ese PR.
2. Si hay número → asumir el repo del cwd (`gh repo view --json nameWithOwner`).
3. Si pide "rama actual" / no da PR:
   - `gh pr view --json number,url,title,baseRefName,headRefName` en el cwd.
   - Si no hay PR abierto: `git merge-base` / `git rev-parse` contra la base
     por defecto (`main`/`master` vía `gh repo view --json defaultBranchRef`
     o `git symbolic-ref refs/remotes/origin/HEAD`) y explicar
     `base...HEAD` como diff local.
4. Si hay varios candidatos o el cwd no es un git repo → preguntar.

### Paso 2 — Confirmar nivel y formato

- Aceptar `nivel` / `formato` del mensaje.
- Si faltan y el usuario solo dijo "explicame el PR" → default `basica` + `md`.
- `formato: pdf` o "en PDF" → generar Markdown primero y luego exportar a PDF
  con la herramienta disponible en el entorno (p. ej. `pandoc`, o el flujo
  que el usuario ya use). Si no hay exportador, entregar el `.md` y decir cómo
  convertirlo; no inventar binarios.

### Paso 3 — Reunir contexto del PR

Preferir `gh` (auth del usuario). Fallbacks con `git`.

```bash
gh pr view <n> --json title,body,baseRefName,headRefName,author,files,commits,additions,deletions,changedFiles,url
gh pr diff <n>
gh pr view <n> --json files --jq '.files[].path'
# fallback local:
git diff <base>...<head> --stat
git diff <base>...<head>
```

Leer también el body del PR y, si aporta, el README / docs del repo tocados
por el diff. **No** pegar secretos, tokens, `.env`, ni PII en el documento.

### Paso 4 — Clusterizar archivos

Agrupar paths relacionados (mismo app/package, mismo concern). Heurística
típica:

1. Raíz / tooling (workspace, lockfile, CI, lint/format, tsconfig base).
2. Apps o packages (`apps/*`, `packages/*`, `src/<module>`).
3. Contratos / API / schemas.
4. Docs / tests / fixtures.

Para **cada cluster** usar el mnemónico **AGF** (se explica en la skill;
no se imprime la sigla en el documento generado):

| AGF | Inglés | Etiqueta por defecto (español) | Qué escribir |
|---|---|---|---|
| **A** | Adds | **Agrega** | Qué agrega o cambia (1–3 oraciones). |
| **G** | Generates / Produces | **Genera/Produce** | Qué produce en el codebase (artefacto, runtime, contrato, DX). |
| **F** | Files / Key Files | **Archivos clave** | Paths representativos en **lista vertical** (un bullet por path; no coma-separados). |

En el Markdown generado, etiquetas en el idioma del documento (español por
defecto). No imprimir letras A/G/F. Ejemplo con las etiquetas por defecto:

```markdown
### Endpoint de salud

- **Agrega:** handler `health` y registro de `GET /health` en el servidor.
- **Genera/Produce:** respuesta JSON `{ "status": "ok" }` (HTTP 200) cuando el proceso está arriba.
- **Archivos clave:**
  - `src/health.js`
  - `src/server.js`
```

Snippet(s) debajo del bloque AGF solo cuando iluminan el cambio (ver nivel).
No titular la sección del cluster como “AGF”; el mnemónico queda en la skill.

### Paso 5 — Redactar el documento

Seguir el outline del nivel elegido. Idioma: **español por defecto**; si el
usuario pide otro idioma, redactar el documento, outlines y reglas en ese
idioma. Tono directo.
Markdown con:

- Títulos claros (`#`, `##`).
- Listas y tablas cuando ayuden.
- Bloques de código con lenguaje (`ts`, `yaml`, `bash`, …).
- Mermaid cuando el PR cambia arquitectura, flujo de datos o dependencias
  entre módulos (obligatorio valorar en básica; esperado en con-stack+).
  Ver [resources/mermaid-tips.md](resources/mermaid-tips.md).

#### Cabecera del documento (obligatoria)

Justo bajo el título `# PR Explain — …`, en este orden:

1. **Criticidad de aprobación / impacto** — una sola línea con color HTML:

| Valor | Cuándo | Markup |
|---|---|---|
| **Bajo** | Docs, typos, tests cosméticos, sin runtime | `<span style="color:#1a7f37"><strong>Bajo</strong></span>` |
| **Medio** | Scaffold, tooling, refactors amplios sin prod auth/datos | `<span style="color:#9a6700"><strong>Medio</strong></span>` |
| **Alto** | Auth, datos, migraciones, API pública, seguridad, breaking | `<span style="color:#cf222e"><strong>Alto</strong></span>` |

```markdown
- **Criticidad de aprobación / impacto:** <span style="color:#9a6700"><strong>Medio</strong></span>
```

2. **Metadatos** (una línea por ítem; **sin** timezone ni “Generado: …”):
   - Repo, PR + URL, ramas, autor
   - **Stats:** `N archivos, <span style="color:#1a7f37">+X</span> / <span style="color:#cf222e">−Y</span>`
   - **Nivel:** nombre completo + alias entre paréntesis — **nunca** solo `L1`/`L2`/`L3`:
     - `Básica (L1)` · `Con-stack (L2)` · `Tutorial (L3)`
     - Si el doc es una muestra de validación de la skill:
       `Validación Nivel Básica (L1)` (idem Con-stack / Tutorial)

3. **No** agregar sección “Cómo se generó” ni pie que repita el origen
   (ya está en metadatos / chat).

#### Contenido mínimo por nivel

**básica**

1. Cabecera (criticidad + metadatos con Nivel completo).
2. Resumen (el "qué" y el "para qué"). Si una lista quedaría densa en una
   sola línea, usar **viñetas verticales**. Vale para un repo con una pieza
   o con varias; no asumir apps/packages.
3. Clusters con impacto (bullets **Agrega** / **Genera/Produce** / **Archivos clave**).
4. Impacto global (qué se puede correr / validar después del merge).
5. Mermaid + snippets **si** aplica cambio arquitectónico o de comportamiento.

**con-stack** = básica +

6. **Contexto del stack** (enseñar, no solo nombrar herramientas). Ver abajo.
7. Bibliografía curada (docs oficiales / guías; 3–8 links reales, no inventados).
8. Más snippets pedagógicos (bootstrap, config clave, contrato).

##### Contexto del stack (nivel con-stack)

Audiencia típica: alguien que **no** conoce todavía el stack del repo.
El objetivo es que entienda qué hace cada pieza en este PR.

Estructura **complementaria** (jerga y lenguaje llano del documento se
refuerzan; no forzar ambos en la misma celda de una tabla densa):

1. Opcional: **mapa rápido** — tabla corta `Pieza | En una frase` (solo
   orientación; una línea legible, sin apilar jerga).
2. **Secciones por pieza** (una sección por herramienta o concepto relevante
   del PR). En cada una:
   - **Qué es** — definición en lenguaje llano, en el idioma del documento.
   - **Para qué sirve** — valor habitual en un equipo/repo.
   - **En este PR** — qué cambió o habilitó *acá* (puede usar términos
     técnicos del diff).
3. Cuando uses un término técnico en **En este PR**, **definilo en la misma
   sección** en una frase legible (no hace falta glosario global si ya quedó
   claro in situ).
4. Prohibido dejar solo una fila que nombre la herramienta y el cambio
   sin explicación.

**tutorial** = con-stack +

9. Walkthrough ordenado (orden de lectura sugerido de archivos).
10. Por qué existen estos patrones en este PR.
11. Pitfalls comunes al extender el cambio.
12. Ejercicios o checklist de verificación local (comandos del propio repo).

### Paso 6 — Escribir el archivo

Preferir guardar el `.md` en:

1. `docs/pr-explain/pr-<n>-<slug>-<nivel>.md` del repo target (si `docs/`
   existe o el usuario lo acepta). Antes de escribir, aplicar
   [Antes de escribir en `docs/` o `reports/`](#antes-de-escribir-en-docs-o-reports).
   El documento incluye el autor del PR.
2. Si el usuario pide otra ruta, usarla.
3. Si escribe fuera del repo (p. ej. store del Project), usar la ruta pedida.

No commitear el documento generado salvo que el usuario lo pida.
Nunca incluir secretos.

Para `formato: pdf`: tras el `.md`, exportar al lado
(`….pdf`) si hay herramienta; si no, entregar solo `.md` + instrucción breve.

### Paso 7 — Cierre en el chat

Responder con:

- Ruta del archivo generado.
- Nivel y formato usados.
- 2–4 bullets del hallazgo principal.
- Link al PR.

## Reglas

- No inventar archivos, APIs ni links de bibliografía: solo lo del diff /
  docs del repo / fuentes oficiales verificables.
- No hacer review de seguridad ni pedir merge; no sustituir a `pr-reviewer`.
- No ejecutar `git push` / merge / deploy como parte de esta skill.
- Clusters > lista plana de archivos; cada cluster usa **Agrega** /
  **Genera/Produce** / **Archivos clave** (mnemónico interno **AGF**), o
  las mismas tres ideas traducidas si el documento no está en español.
- En **Archivos clave**, lista vertical de paths; nunca una sola línea
  separada por comas.
- Cabecera: criticidad coloreada; stats `+` verde / `−` rojo; **Nivel** con
  nombre completo (`Básica (L1)`, etc.); sin timezone ni “Cómo se generó”.
- El Markdown generado es para lectores del PR: **sin** meta de proceso,
  asides sobre “cómo escribimos”, compromisos internos ni notas de diseño
  de la skill. La pedagogía (Qué es / Para qué / En este PR, jerga +
  lenguaje llano) vive en esta skill; el doc solo aporta contenido útil del
  cambio.
- En resúmenes y listas, preferir viñetas verticales cuando una enumeración
  inline quede densa. El repo puede tener una pieza o muchas.
- Snippets cortos (≈5–40 líneas) con path de origen.
- Si el diff es enorme, priorizar clusters de mayor impacto y decir qué se
  omitió a propósito (p. ej. lockfile).

## Antes de escribir en `docs/` o `reports/`

Antes de crear o actualizar un archivo bajo `docs/` o `reports/`:

1. Correr `git rev-parse --is-inside-work-tree`. Si no es un repo git, o no hay git, seguir sin avisar nada.
2. Correr `git ls-files --error-unmatch <ruta>`. Si ya está versionado, avisar que git lo sigue registrando y que una línea en `.gitignore` no alcanza sin `git rm --cached <ruta>`; no correrlo sin confirmación.
3. Correr `git check-ignore -q <ruta>`. Salida 0: está ignorado, seguir. Salida 1: no está ignorado; avisar que el archivo puede terminar en un commit y ofrecer agregar una línea al `.gitignore` de la raíz del repo (relativa a esa raíz). Mostrar la línea exacta y esperar confirmación; no editar `.gitignore` sin ella. Después de agregarla, volver a chequear. Otra salida: no se pudo comprobar; avisarlo como si no estuviera ignorado.
4. La línea debe ser la más acotada que alcance, no `docs/` ni `reports/` enteros. Ejemplos: `reports/objetivos-colaboradores/`, `docs/objetivos-vertical-*.md`, `docs/objetivos-personales-em-*.md`, `docs/prd-calibracion.md`, `docs/mobile-core/pendientes-slack.md`, `reports/q*-planning/`, `docs/pr-explain/`.
5. Si el usuario no quiere tocar `.gitignore`, preguntar si igual guarda el archivo y respetar la respuesta.

## Ejemplo

Ejemplo público de enseñanza (autocontenido; el lector no necesita otro
repositorio):

- Repo: `example/orders-api`
- PR: #7 — `feat: add documented health endpoint`
- Cambio: `GET /health` responde `{ "status": "ok" }` y el README documenta
  cómo invocarlo.
- Clusters: endpoint de salud · nota en README
- Criticidad: **Medio** (ruta HTTP nueva, sin auth ni datos de negocio)
- Excerpt L1: [resources/sample-excerpt-orders-api-health.md](resources/sample-excerpt-orders-api-health.md)
