"""Validaciones estructurales de agents, rules y skills."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

from feedback import Issue
from helpers import (
    KEBAB_CASE_RE,
    REPO_ROOT,
    FrontmatterError,
    discover_agents,
    discover_core_rules,
    discover_global_skills,
    discover_role_rules,
    discover_team_skills,
    discover_teams,
    parse_doc,
    rel_path,
    team_is_pending,
)

ABSOLUTE_RESOURCE_RE = re.compile(
    r"(?<![A-Za-z0-9_.:/-])(/(?:(?:resources|references|scripts|assets|skill-matrix)/[A-Za-z0-9._/{}<>-]+|reference\.md\b))"
)
MD_LINK_TARGET_RE = re.compile(r"\]\(([^)\s]+)\)")
INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
RELATIVE_RESOURCE_RE = re.compile(
    r"^(?:\./)?((?:resources|references|scripts|assets)/[A-Za-z0-9._/{}<>-]+|reference\.md)$"
)
LOCAL_HINT_RE = re.compile(
    r"(?:\bgit\s+ignora\b|\bgitignored?\b|\bno\s+versionad[oa]\b|\bignorado[s]?\s+por\s+git\b|\b_template\b|\b\.example\b|\b\.local\b|\barchivo\s+local\b)",
    re.IGNORECASE,
)


def _strip_placeholder_or_anchor(raw_target: str) -> str:
    return raw_target.split("#", 1)[0].split("?", 1)[0].strip()


def _is_template_or_glob(path_str: str) -> bool:
    return any(tok in path_str for tok in ("<", ">", "{", "}", "*", "...")) or path_str.endswith("/")


def _is_local_or_gitignored_ref(path_str: str, line: str) -> bool:
    parts = Path(path_str).parts
    if "local" in parts or ".local." in path_str:
        return True
    if LOCAL_HINT_RE.search(line):
        return True
    return False


def collect_skill_resource_issues(
    skill_dir: Path,
    skill_md: Path,
    *,
    repo_root: Path = REPO_ROOT,
) -> list[Issue]:
    """Valida rutas de recursos referenciadas dentro de SKILL.md."""
    issues: list[Issue] = []
    rel_skill_md = rel_path(skill_md, repo_root)
    rel_skill_dir = rel_path(skill_dir, repo_root)
    raw = skill_md.read_text(encoding="utf-8")

    in_fence = False
    seen_abs: set[tuple[int, str]] = set()
    seen_missing: set[tuple[int, str]] = set()

    for line_no, line in enumerate(raw.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        for match in ABSOLUTE_RESOURCE_RE.finditer(line):
            abs_ref = match.group(1).rstrip(".,;:")
            key = (line_no, abs_ref)
            if key in seen_abs:
                continue
            seen_abs.add(key)
            suggested = abs_ref.lstrip("/")
            issues.append(
                Issue(
                    rule_id="absolute_resource_path",
                    file=rel_skill_md,
                    line=line_no,
                    detail=(
                        f"Ruta con '/' inicial '{abs_ref}' en SKILL.md; "
                        f"usar ruta relativa '{suggested}'."
                    ),
                )
            )

        candidates: list[str] = []
        for m in MD_LINK_TARGET_RE.finditer(line):
            candidates.append(_strip_placeholder_or_anchor(m.group(1)))
        for m in INLINE_CODE_RE.finditer(line):
            token = m.group(1).strip()
            if " " not in token:
                candidates.append(_strip_placeholder_or_anchor(token))

        for candidate in candidates:
            if not candidate or candidate.startswith(("/", "http://", "https://", "skills/")):
                continue
            m_rel = RELATIVE_RESOURCE_RE.match(candidate)
            if not m_rel:
                continue
            rel_ref = m_rel.group(1).rstrip(".,;:")
            if _is_template_or_glob(rel_ref) or _is_local_or_gitignored_ref(rel_ref, line):
                continue
            if not (skill_dir / rel_ref).exists():
                key = (line_no, rel_ref)
                if key in seen_missing:
                    continue
                seen_missing.add(key)
                issues.append(
                    Issue(
                        rule_id="missing_resource_file",
                        file=rel_skill_md,
                        line=line_no,
                        detail=(
                            f"Se referencia '{rel_ref}' pero el archivo no existe "
                            f"en '{rel_skill_dir}/'."
                        ),
                    )
                )

    return issues


def collect_skill_issues(
    skill_dir: Path,
    *,
    team: str | None = None,
    repo_root: Path = REPO_ROOT,
) -> list[Issue]:
    """Acumula todos los errores de una skill en una sola pasada (sin fail-fast)."""
    issues: list[Issue] = []
    rel_dir = rel_path(skill_dir, repo_root)
    label = f"{team}/{skill_dir.name}" if team else skill_dir.name

    if not KEBAB_CASE_RE.match(skill_dir.name):
        issues.append(
            Issue(
                rule_id="invalid_kebab_case",
                file=rel_dir,
                detail=(
                    f"La carpeta '{skill_dir.name}' no cumple kebab-case minúscula "
                    f"(sugerido: '{skill_dir.name.lower().replace('_', '-')}')."
                ),
            )
        )

    skill_md = skill_dir / "SKILL.md"
    readme_md = skill_dir / "README.md"

    if not readme_md.is_file():
        issues.append(
            Issue(
                rule_id="missing_required_file",
                file=f"{rel_dir}/README.md",
                detail=f"{label}: falta README.md (explicación para humanos de la skill).",
            )
        )

    if not skill_md.is_file():
        issues.append(
            Issue(
                rule_id="missing_required_file",
                file=f"{rel_dir}/SKILL.md",
                detail=f"{label}: falta SKILL.md.",
            )
        )
        return issues

    rel_skill_md = rel_path(skill_md, repo_root)
    try:
        doc = parse_doc(skill_md, repo_root=repo_root)
    except FrontmatterError as exc:
        issues.append(
            Issue(
                rule_id="missing_frontmatter" if exc.missing else "invalid_yaml_frontmatter",
                file=rel_skill_md,
                line=exc.line,
                detail=str(exc),
            )
        )
    else:
        fm_name = doc.frontmatter.get("name")
        if not isinstance(fm_name, str) or not fm_name.strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel_skill_md,
                    detail=f"{label}: falta o está vacío el campo 'name' en el frontmatter.",
                )
            )
        else:
            if not KEBAB_CASE_RE.match(fm_name):
                issues.append(
                    Issue(
                        rule_id="invalid_kebab_case",
                        file=rel_skill_md,
                        detail=f"{label}: 'name: {fm_name}' debe estar en kebab-case minúscula.",
                    )
                )
            if fm_name != skill_dir.name:
                issues.append(
                    Issue(
                        rule_id="skill_name_mismatch",
                        file=rel_skill_md,
                        detail=(
                            f"El frontmatter declara 'name: {fm_name}', "
                            f"pero la carpeta se llama '{skill_dir.name}'."
                        ),
                    )
                )

        fm_desc = doc.frontmatter.get("description")
        if not isinstance(fm_desc, str) or not fm_desc.strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel_skill_md,
                    detail=f"{label}: falta o está vacío el campo 'description' en el frontmatter.",
                )
            )

        if not doc.body.strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel_skill_md,
                    detail=f"{label}: el cuerpo de SKILL.md está vacío.",
                )
            )

    issues.extend(collect_skill_resource_issues(skill_dir, skill_md, repo_root=repo_root))
    return issues


def collect_agent_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    agents = discover_agents(repo_root)
    if not agents:
        issues.append(
            Issue(
                rule_id="missing_required_file",
                file="agents",
                detail="No se encontraron archivos agents/*.md.",
            )
        )
        return issues

    for path in agents:
        rel = rel_path(path, repo_root)
        stem = path.stem
        try:
            doc = parse_doc(path, repo_root=repo_root)
        except FrontmatterError as exc:
            issues.append(
                Issue(
                    rule_id="missing_frontmatter" if exc.missing else "invalid_yaml_frontmatter",
                    file=rel,
                    line=exc.line,
                    detail=str(exc),
                )
            )
            continue

        fm_name = doc.frontmatter.get("name")
        if fm_name != stem:
            issues.append(
                Issue(
                    rule_id="skill_name_mismatch",
                    file=rel,
                    detail=f"El agent declara 'name: {fm_name!r}' pero el archivo es '{stem}.md'.",
                )
            )
        if not str(doc.frontmatter.get("description", "")).strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel,
                    detail=f"{stem}: description vacía en el frontmatter.",
                )
            )
        if not doc.body.strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel,
                    detail=f"{stem}: body vacío.",
                )
            )
    return issues


def collect_rule_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    for path in discover_core_rules(repo_root) + discover_role_rules(repo_root):
        rel = rel_path(path, repo_root)
        try:
            doc = parse_doc(path, repo_root=repo_root)
        except FrontmatterError as exc:
            issues.append(
                Issue(
                    rule_id="missing_frontmatter" if exc.missing else "invalid_yaml_frontmatter",
                    file=rel,
                    line=exc.line,
                    detail=str(exc),
                )
            )
            continue

        if not str(doc.frontmatter.get("description", "")).strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel,
                    detail=f"{rel}: description vacía.",
                )
            )
        if "alwaysApply" not in doc.frontmatter or not isinstance(
            doc.frontmatter["alwaysApply"], bool
        ):
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel,
                    detail=f"{rel}: 'alwaysApply' debe ser booleano (true/false).",
                )
            )
        if not doc.body.strip():
            issues.append(
                Issue(
                    rule_id="empty_frontmatter_field",
                    file=rel,
                    detail=f"{rel}: body vacío.",
                )
            )
    return issues


def collect_team_rule_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    template = repo_root / "rules" / "teams" / "_template"
    for required in ("project-context.mdc", "jira-standards.mdc"):
        if not (template / required).is_file():
            issues.append(
                Issue(
                    rule_id="missing_required_file",
                    file=f"rules/teams/_template/{required}",
                    detail=f"_template: falta {required}.",
                )
            )

    for team_dir in discover_teams(repo_root):
        if team_is_pending(team_dir):
            mdc_files = sorted(team_dir.glob("*.mdc"))
            for mdc in mdc_files:
                issues.append(
                    Issue(
                        rule_id="unexpected_test_failure",
                        file=rel_path(mdc, repo_root),
                        detail=f"{team_dir.name}: equipo pending (.gitkeep) no debería tener .mdc versionados.",
                    )
                )
            continue

        for required in ("project-context.mdc", "jira-standards.mdc"):
            path = team_dir / required
            rel = rel_path(path, repo_root)
            if not path.is_file():
                issues.append(
                    Issue(
                        rule_id="missing_required_file",
                        file=rel,
                        detail=f"{team_dir.name}: falta {required}.",
                    )
                )
                continue
            try:
                doc = parse_doc(path, repo_root=repo_root)
            except FrontmatterError as exc:
                issues.append(
                    Issue(
                        rule_id="missing_frontmatter" if exc.missing else "invalid_yaml_frontmatter",
                        file=rel,
                        line=exc.line,
                        detail=str(exc),
                    )
                )
                continue
            if not str(doc.frontmatter.get("description", "")).strip():
                issues.append(
                    Issue(
                        rule_id="empty_frontmatter_field",
                        file=rel,
                        detail=f"{rel}: description vacía.",
                    )
                )
    return issues


def collect_reserved_skill_dir_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    for name in ("teams", "local"):
        fake = repo_root / "skills" / name / "SKILL.md"
        if fake.is_file():
            issues.append(
                Issue(
                    rule_id="unexpected_test_failure",
                    file=f"skills/{name}/SKILL.md",
                    detail=f"skills/{name}/ es un directorio reservado por setup.sh y no debe ser una skill.",
                )
            )
    return issues


def collect_structure_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    issues.extend(collect_agent_issues(repo_root))
    for skill_dir in discover_global_skills(repo_root):
        issues.extend(collect_skill_issues(skill_dir, repo_root=repo_root))
    for team, skill_dir in discover_team_skills(repo_root):
        issues.extend(collect_skill_issues(skill_dir, team=team, repo_root=repo_root))
    issues.extend(collect_rule_issues(repo_root))
    issues.extend(collect_team_rule_issues(repo_root))
    issues.extend(collect_reserved_skill_dir_issues(repo_root))
    return issues


class StructureTests(unittest.TestCase):
    def _assert_no_issues(self, issues: list[Issue]) -> None:
        if issues:
            rendered = "\n".join(issue.format_cli() for issue in issues)
            self.fail(f"Se encontraron {len(issues)} error(es) de estructura:\n{rendered}")

    def test_agents_have_valid_frontmatter(self) -> None:
        self._assert_no_issues(collect_agent_issues())

    def test_global_skills_layout(self) -> None:
        skills = discover_global_skills()
        self.assertGreater(len(skills), 0)
        for skill_dir in skills:
            with self.subTest(skill=skill_dir.name):
                self._assert_no_issues(collect_skill_issues(skill_dir))

    def test_team_skills_layout(self) -> None:
        for team, skill_dir in discover_team_skills():
            with self.subTest(team=team, skill=skill_dir.name):
                self._assert_no_issues(collect_skill_issues(skill_dir, team=team))

    def test_core_and_role_rules(self) -> None:
        self._assert_no_issues(collect_rule_issues())

    def test_configured_teams_have_required_files(self) -> None:
        self._assert_no_issues(collect_team_rule_issues())

    def test_no_skill_named_teams_or_local_at_root(self) -> None:
        """setup.sh ignora skills/teams y skills/local; no deben ser skills reales."""
        self._assert_no_issues(collect_reserved_skill_dir_issues())


if __name__ == "__main__":
    unittest.main()
