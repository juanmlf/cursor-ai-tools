---
name: commit-formatter
description: Formats git commit messages using Conventional Commits (type, optional scope, imperative description, optional body, BREAKING CHANGE footers). Use when the user asks for a commit message, wants to commit, reviews staged or unstaged changes, or mentions Conventional Commits, git commit, or mensaje de commit.
---

# Commit formatter

When writing a git commit message, **follow the [Conventional Commits](https://www.conventionalcommits.org/) specification** unless **Team overrides** applies.

## Instructions

### Quick start (git context)

1. Determine what to analyze:
   - If the user cares about **what will be committed**, prefer **staged** changes: `git diff --cached` (and `git status --short`).
   - If they ask about **all local changes**, include **unstaged**: `git diff` and staged as above.
   - If unclear, run `git status` and ask one short question **only if** staged vs unstaged changes the message materially.

2. Summarize the change in plain language (1–2 sentences) before writing the message.

3. Output **one** recommended message. If multiple logical commits are mixed, say so and suggest splitting **or** offer one commit with a broader `type` and list scope in the body.

### Format

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

With scope, use parentheses: `feat(scope): description`. Without scope: `feat: description`.

### Allowed types

| type | Use when |
|------|-----------|
| **feat** | New feature |
| **fix** | Bug fix |
| **docs** | Documentation only |
| **style** | Formatting, white-space, etc.; no change in meaning |
| **refactor** | Neither fixes a bug nor adds a feature |
| **perf** | Performance improvement |
| **test** | Add or fix tests |
| **build** | Build system or dependencies (e.g. npm, bundler) |
| **ci** | CI config or scripts |
| **chore** | Other maintenance: tooling, codegen, repo housekeeping (when not `build`/`ci`) |
| **revert** | Reverts a prior commit |

### Message steps

1. Infer the primary **type** from the diff.
2. Add **scope** only if it is clear from paths, modules, or the user (e.g. `auth`); omit if unsure.
3. Write **description** in **imperative** mood (`add`, `fix`, not `added`, `fixed`); lowercase after the colon’s type part; no trailing period; ~50 chars when practical.
4. Add a **body** when the why/what is not obvious (wrap ~72 chars; bullets OK).
5. If there are **breaking changes**, add a footer line: `BREAKING CHANGE: <explanation>`.

### Quality rules

- Do not invent ticket IDs or scopes; use only what appears in diff, branch name, or user message.
- Do not include secrets, tokens, or internal URLs in the message.
- If the diff is huge, summarize themes (2–4 bullets) in the body instead of listing files.
- **Footer** `Refs PROJ-123` only if the user or repo convention requires it.

### Examples

**Minimal (with scope)**

```
feat(auth): implement login with google
```

**Fix with body**

```
fix(api): guard missing fields in user response parsing

Prevent crash when profile payload omits optional email field
```

**Feature with body**

```
feat(reports): add date range filter to export

Wire filter state to export request; default remains last 30 days
```

### Team overrides

If the user states a different convention (emoji prefixes, Jira-only subject, Spanish-only, max length), **follow their rule for that session** and still keep the message accurate to the diff.
