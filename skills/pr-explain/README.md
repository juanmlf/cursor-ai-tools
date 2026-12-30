# `pr-explain`

**Tipo:** skill global (se instala para todos los equipos).

## Para qué sirve

Explica y documenta un Pull Request: overview, clusters de archivos relacionados (mnemónico **AGF**), impacto en el codebase, snippets y diagramas Mermaid. Tres niveles (`basica`, `con-stack`, `tutorial`). Salida por defecto en Markdown; PDF opcional.

**AGF** (mnemónico interno, como MoSCoW) = **A**dds · **G**enerates/Produces · **F**iles / Key Files. En el documento generado se usan solo las etiquetas en español: **Agrega**, **Genera/Produce**, **Archivos clave** (esta última como lista vertical de paths, no coma-separados).

No reemplaza un code review: documenta **qué hace el PR** para onboarding o handoff.

## Cuándo se activa

Cuando pedís explicar, documentar o entender un PR, o usás `/pr-explain` / `pr-explain`.

## Requisitos

- Repo git local y/o `gh` autenticado (GitHub CLI) para leer el PR y el diff.
- Opcional: `pandoc` u otra herramienta si pedís `formato: pdf`.

## Instalación / import

### Desde este monorepo (`cursor-ai-tools`)

Con el setup del repo (symlink a `~/.agents/skills/`):

```bash
./setup.sh
# o, si ya tenés roles/equipo:
./setup.sh --team <equipo>
```

La skill queda en `~/.agents/skills/pr-explain` → `skills/pr-explain/` del clone.

### Import estilo skillsdirectory (proyecto concreto)

Para copiar la skill a un proyecto Cursor (`.agents/skills`), cuando esté publicada en un registry compatible:

```bash
npx -y skills add <source> --skill pr-explain --agent cursor
```

Hasta entonces, podés copiar o symlinkar la carpeta:

```bash
mkdir -p .agents/skills
ln -s /ruta/a/cursor-ai-tools/skills/pr-explain .agents/skills/pr-explain
```

## Cómo invocar

```text
/pr-explain pr = <número|URL|rama actual>, nivel = <basica|con-stack|tutorial>, formato = <md|pdf>
```

| Argumento | Default | Notas |
|---|---|---|
| `pr` | PR de la rama actual (vía `gh`) o diff `base...HEAD` | URL completa o número |
| `nivel` | `basica` | `con-stack` / `tutorial` solo si lo pedís |
| `formato` | `md` | `pdf` genera/exporta si hay herramienta |

Ejemplos:

- `/pr-explain`
- `/pr-explain pr = 7, nivel = con-stack` (el 7 es el PR inventado de `example/orders-api`)
- "Documentá https://github.com/example/orders-api/pull/7 en nivel tutorial"

Caso de ejemplo público: ver [`resources/sample-excerpt-orders-api-health.md`](resources/sample-excerpt-orders-api-health.md). Un lector no necesita otro repo para seguirlo.

## Paso a paso

1. **Resuelve el target** (URL, número o rama actual vs base).
2. **Fija nivel y formato** (defaults: `basica` + `md`).
3. **Junta metadata + diff** (`gh pr view` / `gh pr diff` o `git diff`).
4. **Clusteriza** archivos por app/package/concern.
5. **Redacta** según el outline del nivel (ver `resources/outline-*.md`): cabecera con criticidad coloreada, stats `+`/`−` coloreados, **Nivel** completo (`Básica (L1)`…); clusters **Agrega** / **Genera/Produce** / **Archivos clave** (lista vertical). Sin timezone ni “Cómo se generó”.
6. **Guarda** el `.md` (p. ej. `docs/pr-explain/…`) sin secretos; PDF si se pidió.

## Qué genera

Un Markdown (y opcionalmente PDF) con criticidad Bajo/Medio/Alto, metadatos, resumen, clusters en español (Agrega / Genera/Produce / Archivos clave), y según el nivel: Mermaid, snippets, contexto de stack pedagógico (qué es / para qué / en este PR; jerga + español complementarios), bibliografía y walkthrough.

## Recursos

| Archivo | Uso |
|---|---|
| [`resources/outline-basica.md`](resources/outline-basica.md) | Estructura L1 |
| [`resources/outline-con-stack.md`](resources/outline-con-stack.md) | Estructura L2 |
| [`resources/outline-tutorial.md`](resources/outline-tutorial.md) | Estructura L3 |
| [`resources/mermaid-tips.md`](resources/mermaid-tips.md) | Criterios para diagramas |
| [`resources/sample-excerpt-orders-api-health.md`](resources/sample-excerpt-orders-api-health.md) | Excerpt inventado: `GET /health` + nota README en `example/orders-api` |

## Límites

- No inventa APIs, archivos ni links.
- No hace review de seguridad ni merge.
- No commitea el documento salvo que lo pidas.
- Omite lockfiles enormes del detalle (los menciona en tooling).
