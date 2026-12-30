# `commit-formatter`

**Tipo:** skill global (se instala para todos los equipos).

## Instalación

Solo esta skill, en Cursor y para todos tus proyectos:

```bash
npx skills@latest add juanmlf/cursor-ai-tools --skill commit-formatter -g -a cursor
```

Esa instalación copia la carpeta de la skill. La instalación completa del repo (agentes, rules y contexto de equipo) es `./setup.sh`; ver el [README principal](../../README.md).

## Para qué sirve

Genera mensajes de commit que siguen [Conventional Commits](https://www.conventionalcommits.org/) a partir de los cambios reales del repo: elige el `type`, agrega `scope` solo cuando es claro, redacta en imperativo y suma cuerpo o `BREAKING CHANGE:` cuando hace falta.

## Cuándo se activa

Cuando pedís un mensaje de commit, querés commitear, revisás cambios staged/unstaged o mencionás Conventional Commits, `git commit` o "mensaje de commit".

## Requisitos

- Estar dentro de un repositorio git.

## Paso a paso

1. **Elige qué analizar:** por defecto los cambios staged (`git diff --cached`); si pedís "todos los cambios", suma los unstaged. Si no está claro y cambia el mensaje, pregunta.
2. **Resume el cambio** en 1–2 oraciones en lenguaje simple.
3. **Infiere el `type`** (`feat`, `fix`, `refactor`, `docs`, `chore`, etc.) y el `scope` si surge de rutas o módulos.
4. **Redacta el mensaje:** descripción en imperativo, minúsculas, sin punto final (~50 caracteres); cuerpo si el "por qué" no es obvio; footer `BREAKING CHANGE:` si corresponde.
5. **Entrega un único mensaje recomendado.** Si el diff mezcla cambios no relacionados, sugiere dividir en varios commits.

## Qué genera

Un mensaje de commit listo para copiar. No ejecuta `git commit` por su cuenta salvo que se lo pidas.

## Límites

- No inventa IDs de tickets ni scopes: usa solo lo que aparece en el diff, la rama o tu mensaje.
- No incluye secretos, tokens ni URLs internas.
- Si indicás otra convención (emojis, idioma, Jira en el asunto), la respeta durante la sesión.
