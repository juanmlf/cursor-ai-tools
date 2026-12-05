# Contribuir

Gracias por interesarte en `cursor-ai-tools`. Este repo empaqueta **agents**, **rules** y **skills** de Cursor para equipos de ingeniería. Los datos propios de cada organización quedan fuera de git (ver la sección de configuración local del README).

[English version → `CONTRIBUTING.en.md`](CONTRIBUTING.en.md)

## Por dónde empezar (intake)

| Querés… | Usá |
|---|---|
| Preguntar cómo instalarlo o adaptarlo a tu equipo | [Discussions → Q&A](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=q-a) |
| Proponer una skill o mejora | [Discussions → Ideas](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=ideas) |
| Mostrar cómo lo usaste | [Discussions → Show and tell](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=show-and-tell) |
| Reportar un bug concreto (setup, skill, docs) | [Issues](https://github.com/juanmlf/cursor-ai-tools/issues/new/choose) (usá una plantilla) |
| Contribuir código o docs | Abrí un pull request (abajo) |

**Discussions primero** para preguntas e ideas tempranas. Los **Issues** son para trabajo accionable ya confirmado. Preferí Discussions públicas antes que DMs: así la respuesta le sirve a más gente.

No pegues secretos, URLs internas, datos de personas ni roadmaps propietarios en issues o discussions. Usá placeholders.

## Pull requests

1. Hacé fork del repositorio (o empujá una feature branch si sos colaborador).
2. Mantené valores privados de la org en `*.local.mdc` / carpetas locales ignoradas — nunca los commitees.
3. Abrí un pull request contra `main`.
4. El merge a `main` requiere **aprobación del Admin del repositorio (`@juanmlf`)**.

`main` está protegido por un ruleset: pushes directos, force-pushes y merges sin aprobación del Admin están bloqueados. La ownership está en [`.github/CODEOWNERS`](.github/CODEOWNERS).

### PRs de skills y rules

- Cada carpeta de skill necesita `SKILL.md` + `README.md`, y tanto la carpeta como `name` deben coincidir en **`kebab-case` minúscula**.
- Frontmatter YAML estricto (si `description` contiene `: `, usá comillas `"..."` o bloque `>-`) y rutas de recursos siempre relativas (`resources/...`, sin `/` inicial).
- Preferí bodies lean en `SKILL.md`; plantillas largas y edge cases en `reference.md` / `references/`.
- Las skills de un equipo viven en `skills/teams/<equipo>/`.
- Si trabajás con un agente (Cursor, Claude Code, Codex, etc.), el repo incluye [`AGENTS.md`](AGENTS.md) con todas las convenciones y comandos previos al PR.
- Corré `python3 tests/test_inventory.py --update` (si cambiaste el catálogo) y `python3 tests/run.py -v` antes de abrir el PR: ver [`tests/README.md`](tests/README.md).
- En cada PR corre CI automático (resumen del job + comentario automático con los errores y comandos de fix si algo falla) y revisión semántica automática con **Cursor Bugbot** (`.cursor/BUGBOT.md`).
