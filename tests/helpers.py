"""Helpers compartidos para la suite de tests de cursor-ai-tools."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = Path(__file__).resolve().parent

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.DOTALL)


@dataclass
class ParsedDoc:
    path: Path
    frontmatter: dict[str, Any]
    body: str
    raw: str


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def parse_simple_frontmatter(block: str) -> dict[str, Any]:
    """Parsea un subconjunto de YAML frontmatter (claves escalares / folded)."""
    result: dict[str, Any] = {}
    key: str | None = None
    folded: list[str] = []
    folding = False

    def flush() -> None:
        nonlocal key, folded, folding
        if key is None:
            return
        if folding:
            result[key] = " ".join(part.strip() for part in folded if part.strip())
        folding = False
        folded = []
        key = None

    for line in block.splitlines():
        if folding:
            if line.startswith("  ") or line.startswith("\t"):
                folded.append(line.strip())
                continue
            flush()

        if not line.strip() or line.lstrip().startswith("#"):
            continue

        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            continue
        flush()
        key = match.group(1)
        value = match.group(2).strip()
        if value in (">", ">-", "|", "|-"):
            folding = True
            folded = []
            continue
        if value.lower() in ("true", "false"):
            result[key] = value.lower() == "true"
        elif value == "" or value == '""' or value == "''":
            result[key] = ""
        elif (value.startswith('"') and value.endswith('"')) or (
            value.startswith("'") and value.endswith("'")
        ):
            result[key] = value[1:-1]
        else:
            result[key] = value
    flush()
    return result


def parse_doc(path: Path) -> ParsedDoc:
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(raw)
    if not match:
        raise ValueError(f"{path.relative_to(REPO_ROOT)}: falta frontmatter YAML (--- ... ---)")
    frontmatter = parse_simple_frontmatter(match.group(1))
    body = raw[match.end() :]
    return ParsedDoc(path=path, frontmatter=frontmatter, body=body, raw=raw)


def discover_agents() -> list[Path]:
    return sorted((REPO_ROOT / "agents").glob("*.md"))


def discover_global_skills() -> list[Path]:
    skills_root = REPO_ROOT / "skills"
    out: list[Path] = []
    for entry in sorted(skills_root.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name in {"teams", "local"}:
            continue
        out.append(entry)
    return out


def discover_team_skills() -> list[tuple[str, Path]]:
    teams_root = REPO_ROOT / "skills" / "teams"
    out: list[tuple[str, Path]] = []
    if not teams_root.is_dir():
        return out
    for team_dir in sorted(teams_root.iterdir()):
        if not team_dir.is_dir():
            continue
        for skill_dir in sorted(team_dir.iterdir()):
            if not skill_dir.is_dir() or skill_dir.name == "local":
                continue
            out.append((team_dir.name, skill_dir))
    return out


def discover_core_rules() -> list[Path]:
    return sorted((REPO_ROOT / "rules" / "core").glob("*.mdc"))


def discover_role_rules() -> list[Path]:
    return sorted((REPO_ROOT / "rules" / "roles").glob("*.mdc"))


def discover_teams() -> list[Path]:
    teams_root = REPO_ROOT / "rules" / "teams"
    return sorted(
        p
        for p in teams_root.iterdir()
        if p.is_dir() and p.name != "_template"
    )


def team_is_pending(team_dir: Path) -> bool:
    return (team_dir / ".gitkeep").is_file()


def require_contains(text: str, needles: list[str], label: str) -> list[str]:
    errors: list[str] = []
    for needle in needles:
        if needle not in text:
            errors.append(f"{label}: falta fragmento requerido {needle!r}")
    return errors
