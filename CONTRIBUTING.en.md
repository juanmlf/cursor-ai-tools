# Contributing

Thanks for taking an interest in `cursor-ai-tools`. This repo packages Cursor **agents**, **rules**, and **skills** for engineering teams. Org-specific data stays out of git (see the README’s local-config section).

[Versión en español → `CONTRIBUTING.md`](CONTRIBUTING.md)

## Where to start (intake)

| You want to… | Use |
|---|---|
| Ask how to install or adapt this to your team | [Discussions → Q&A](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=q-a) |
| Propose a new skill or improvement | [Discussions → Ideas](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=ideas) |
| Share how you used it | [Discussions → Show and tell](https://github.com/juanmlf/cursor-ai-tools/discussions/new?category=show-and-tell) |
| Report a concrete bug (setup, skill, docs) | [Issues](https://github.com/juanmlf/cursor-ai-tools/issues/new/choose) (use a template) |
| Contribute code or docs | Open a pull request (below) |

**Discussions first** for questions and early ideas. **Issues** are for confirmed, actionable work. Prefer public Discussions over DMs so answers help the next person.

Please do **not** paste secrets, internal URLs, employee data, or proprietary roadmaps into issues or discussions. Use placeholders.

## Pull requests

1. Fork the repository (or push a feature branch if you are a collaborator).
2. Keep org-private values in ignored `*.local.mdc` / local folders — never commit them.
3. Open a pull request against `main`.
4. Merging into `main` requires **approval from the repository Admin (`@juanmlf`)**.

`main` is protected by a repository ruleset: direct pushes, force-pushes, and merges without Admin approval are blocked. Code ownership is declared in [`.github/CODEOWNERS`](.github/CODEOWNERS).

### Skills and rules PRs

- Every skill folder needs `SKILL.md` + `README.md`, and both the folder and frontmatter `name` must match in lowercase **`kebab-case`**.
- Keep YAML frontmatter strict (quote `description` with `"..."` or use `>-` when it contains `: `) and use relative resource paths (`resources/...`, never leading `/`).
- Prefer lean `SKILL.md` bodies; put long templates and edge cases in `reference.md` / `references/`.
- Team-specific skills live under `skills/teams/<team>/`.
- If you work with a coding agent (Cursor, Claude Code, Codex, etc.), the repo includes [`AGENTS.md`](AGENTS.md) with all conventions and pre-PR commands.
- Run `python3 tests/test_inventory.py --update` (when changing the catalog) and `python3 tests/run.py -v` before opening a PR: see [`tests/README.md`](tests/README.md).
- Every PR runs automated CI (Job Summary + automatic PR feedback comment with fix commands on failure) and automatic semantic review with **Cursor Bugbot** (`.cursor/BUGBOT.md`).
