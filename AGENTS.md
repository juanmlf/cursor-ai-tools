# AGENTS.md — Guía para agentes que contribuyen a `cursor-ai-tools`

Este repositorio es **público (licencia MIT)** y empaqueta sub-agentes (`agents/`), rules (`rules/`), skills (`skills/`) y el instalador `setup.sh`.

## Estructura y convenciones obligatorias

- **Skills globales:** `skills/<nombre>/` — **Skills de equipo:** `skills/teams/<equipo>/<nombre>/`.
  - Cada carpeta de skill debe llevar `SKILL.md` + `README.md`.
  - Tanto el nombre de la carpeta como `name:` en el frontmatter de `SKILL.md` deben ser idénticos y en **`kebab-case` minúscula** (`^[a-z0-9]+(-[a-z0-9]+)*$`).
  - Frontmatter YAML estricto: si `description:` contiene `: ` (dos puntos + espacio), envolvé el valor entre comillas dobles (`"..."`) o usá bloque `>-`.
  - Mantené `SKILL.md` lean; poné plantillas largas y edge cases en `reference.md` o `references/`.
  - Referenciá recursos con rutas **relativas** a la skill (`resources/...`, `reference.md`), nunca con `/` inicial (`/resources/...`), y asegurate de que existan en el repo (o documentalos como locales/gitignored).
- **Agentes:** `agents/<nombre>.md` con frontmatter `name` (= nombre de archivo sin `.md`) y `description`.
- **Rules:** `rules/core/*.mdc` y `rules/roles/*.mdc` con `description` y `alwaysApply` booleano; equipos en `rules/teams/<equipo>/` requieren `project-context.mdc` y `jira-standards.mdc`.

## Privacidad y seguridad (repo público)

- **Nunca** commitees correos personales reales, nombres/datos de personas reales, tokens, claves privadas ni URLs internas concretas (usá `<ORG>.atlassian.net` y dominios placeholder como `@dominio.com` o `@example.com`).
- Para archivos con datos propios de una organización o mapeos de personas, versioná un `_template` (como `skills/set-collaborator-objectives/skill-matrix/_template.md`) o usá `*.local.mdc` / carpetas `local/` ignoradas por `.gitignore`.
- Toda skill con efectos externos (Jira, Slack, etc.) debe mostrar preview y pedir confirmación explícita antes de escribir.

## Verificación obligatoria antes de commitear / abrir PR

```bash
# Si agregaste, renombraste o eliminaste agents, skills o rules:
python3 tests/test_inventory.py --update

# Suite completa (estructura, YAML, rutas, privacidad, inventario, contratos, fixtures y setup.sh):
python3 tests/run.py -v
```
