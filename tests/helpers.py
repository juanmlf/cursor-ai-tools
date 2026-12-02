"""Helpers compartidos para la suite de tests de cursor-ai-tools."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore[import-untyped]
except ImportError:  # pragma: no cover - cubierto mediante use_pyyaml=False
    yaml = None

REPO_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = Path(__file__).resolve().parent

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)
KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
KEY_VALUE_RE = re.compile(r"^([A-Za-z0-9_-]+):(?:\s+(.*)|\s*)$")


class FrontmatterError(ValueError):
    """Error de sintaxis o estructura en el frontmatter YAML."""

    def __init__(
        self,
        message: str,
        *,
        missing: bool = False,
        line: int | None = None,
    ) -> None:
        super().__init__(message)
        self.missing = missing
        self.line = line


@dataclass
class ParsedDoc:
    path: Path
    frontmatter: dict[str, Any]
    body: str
    raw: str


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def rel_path(path: Path, repo_root: Path = REPO_ROOT) -> str:
    try:
        return path.relative_to(repo_root).as_posix()
    except ValueError:
        return path.as_posix()


def _detect_unquoted_colon_in_block(block: str) -> tuple[int, str] | None:
    """Devuelve (número de línea en archivo, clave) si hay ': ' sin comillas en un escalar."""
    folding = False
    for idx, line in enumerate(block.splitlines(), start=2):
        if folding:
            if line.startswith(" ") or not line.strip():
                continue
            folding = False
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = KEY_VALUE_RE.match(line)
        if not match:
            continue
        key = match.group(1)
        value = (match.group(2) or "").strip()
        if value in (">", ">-", "|", "|-"):
            folding = True
            continue
        if not value:
            continue
        is_quoted = (
            (value.startswith('"') and value.endswith('"') and len(value) >= 2)
            or (value.startswith("'") and value.endswith("'") and len(value) >= 2)
        )
        if not is_quoted and not value.startswith(("[", "{")) and (": " in value or value.endswith(":")):
            return idx, key
    return None


def parse_simple_frontmatter_strict(block: str) -> dict[str, Any]:
    """Fallback sin dependencias externas que valida frontmatter YAML estricto."""
    result: dict[str, Any] = {}
    key: str | None = None
    folded: list[str] = []
    folding = False
    fold_mode = ">"

    def flush() -> None:
        nonlocal key, folded, folding
        if key is None:
            return
        if folding:
            sep = "\n" if fold_mode.startswith("|") else " "
            result[key] = sep.join(part.strip() for part in folded if part.strip())
        folding = False
        folded = []
        key = None

    for idx, line in enumerate(block.splitlines(), start=2):
        if "\t" in line[: len(line) - len(line.lstrip())]:
            raise FrontmatterError(
                f"YAML inválido en línea {idx}: no se permiten tabs para indentar; usá espacios.",
                line=idx,
            )

        if folding:
            if line.startswith("  "):
                folded.append(line.strip())
                continue
            if not line.strip():
                folded.append("")
                continue
            flush()

        if not line.strip() or line.lstrip().startswith("#"):
            continue

        match = KEY_VALUE_RE.match(line)
        if not match:
            raise FrontmatterError(
                f"YAML inválido en línea {idx}: línea mal formada ({line.strip()!r}).",
                line=idx,
            )
        flush()
        key = match.group(1)
        value = (match.group(2) or "").strip()

        if value in (">", ">-", "|", "|-"):
            folding = True
            fold_mode = value
            folded = []
            continue

        if value == "":
            result[key] = ""
            continue

        if value.startswith('"') or value.startswith("'"):
            quote = value[0]
            if len(value) < 2 or not value.endswith(quote):
                raise FrontmatterError(
                    f"YAML inválido en línea {idx}: comilla sin cerrar en '{key}'.",
                    line=idx,
                )
            result[key] = value[1:-1]
            continue

        if not value.startswith(("[", "{")) and (": " in value or value.endswith(":")):
            raise FrontmatterError(
                f"YAML inválido en línea {idx}: el valor de '{key}' contiene ': ' sin comillas. "
                f'Envolvé el valor entre comillas dobles ("...") o usá bloque multilínea (>-).',
                line=idx,
            )

        if value.lower() in ("true", "false"):
            result[key] = value.lower() == "true"
        else:
            result[key] = value

    flush()
    return result


def parse_frontmatter_yaml(block: str, *, use_pyyaml: bool = True) -> dict[str, Any]:
    """Parsea y valida YAML frontmatter usando PyYAML si está disponible o fallback estricto."""
    if use_pyyaml and yaml is not None:
        try:
            loaded = yaml.safe_load(block)
        except yaml.YAMLError as exc:
            mark = getattr(exc, "problem_mark", None)
            line_no = (mark.line + 2) if mark is not None else None
            unquoted = _detect_unquoted_colon_in_block(block)
            if unquoted is not None:
                u_line, u_key = unquoted
                raise FrontmatterError(
                    f"YAML inválido en línea {u_line}: el valor de '{u_key}' contiene ': ' sin comillas. "
                    f'Envolvé el valor entre comillas dobles ("...") o usá bloque multilínea (>-).',
                    line=u_line,
                ) from exc
            problem = getattr(exc, "problem", str(exc))
            loc = f" en línea {line_no}" if line_no else ""
            raise FrontmatterError(
                f"YAML inválido{loc}: {problem}. Revisá las comillas e indentación del frontmatter.",
                line=line_no,
            ) from exc

        if loaded is None:
            return {}
        if not isinstance(loaded, dict):
            raise FrontmatterError(
                "YAML inválido: el frontmatter debe ser un mapa clave: valor.",
                line=2,
            )
        return {str(k): v for k, v in loaded.items()}

    return parse_simple_frontmatter_strict(block)


def parse_simple_frontmatter(block: str) -> dict[str, Any]:
    """Alias compatible hacia atrás que delega en la validación YAML estricta."""
    return parse_frontmatter_yaml(block)


def parse_doc(
    path: Path,
    *,
    repo_root: Path = REPO_ROOT,
    use_pyyaml: bool = True,
) -> ParsedDoc:
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(raw)
    if not match:
        raise FrontmatterError(
            f"{rel_path(path, repo_root)}: falta frontmatter YAML (--- ... ---)",
            missing=True,
            line=1,
        )
    try:
        frontmatter = parse_frontmatter_yaml(match.group(1), use_pyyaml=use_pyyaml)
    except FrontmatterError as exc:
        raise FrontmatterError(
            f"{rel_path(path, repo_root)}: {exc}",
            missing=exc.missing,
            line=exc.line,
        ) from exc
    body = raw[match.end() :]
    return ParsedDoc(path=path, frontmatter=frontmatter, body=body, raw=raw)


def discover_agents(repo_root: Path = REPO_ROOT) -> list[Path]:
    agents_dir = repo_root / "agents"
    if not agents_dir.is_dir():
        return []
    return sorted(agents_dir.glob("*.md"))


def discover_global_skills(repo_root: Path = REPO_ROOT) -> list[Path]:
    skills_root = repo_root / "skills"
    if not skills_root.is_dir():
        return []
    out: list[Path] = []
    for entry in sorted(skills_root.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name in {"teams", "local"}:
            continue
        out.append(entry)
    return out


def discover_team_skills(repo_root: Path = REPO_ROOT) -> list[tuple[str, Path]]:
    teams_root = repo_root / "skills" / "teams"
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


def discover_core_rules(repo_root: Path = REPO_ROOT) -> list[Path]:
    core_dir = repo_root / "rules" / "core"
    if not core_dir.is_dir():
        return []
    return sorted(core_dir.glob("*.mdc"))


def discover_role_rules(repo_root: Path = REPO_ROOT) -> list[Path]:
    roles_dir = repo_root / "rules" / "roles"
    if not roles_dir.is_dir():
        return []
    return sorted(roles_dir.glob("*.mdc"))


def discover_teams(repo_root: Path = REPO_ROOT) -> list[Path]:
    teams_root = repo_root / "rules" / "teams"
    if not teams_root.is_dir():
        return []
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
