"""Fixtures de regresión: escenarios con resultados esperados (contrato en SKILL.md)."""

from __future__ import annotations

import unittest
from pathlib import Path

from feedback import Issue
from helpers import (
    REPO_ROOT,
    TESTS_DIR,
    discover_global_skills,
    discover_team_skills,
    load_json,
    rel_path,
    require_contains,
)

FIXTURES_DIR = TESTS_DIR / "fixtures"


def skill_skill_md(name: str, *, repo_root: Path = REPO_ROOT) -> Path:
    for skill_dir in discover_global_skills(repo_root):
        if skill_dir.name == name:
            return skill_dir / "SKILL.md"
    for _team, skill_dir in discover_team_skills(repo_root):
        if skill_dir.name == name:
            return skill_dir / "SKILL.md"
    raise FileNotFoundError(f"skill no encontrada: {name}")


def collect_fixture_issues(
    *,
    repo_root: Path = REPO_ROOT,
    fixtures_dir: Path | None = None,
) -> list[Issue]:
    fdir = fixtures_dir or (repo_root / "tests" / "fixtures")
    cases = sorted(fdir.glob("*/*/expected.json"))
    if not cases:
        return [
            Issue(
                rule_id="fixture_violation",
                file="tests/fixtures",
                detail="No se encontraron fixtures en tests/fixtures/.",
            )
        ]

    issues: list[Issue] = []
    for expected_path in cases:
        case_dir = expected_path.parent
        prompt_path = case_dir / "prompt.md"
        if not prompt_path.is_file():
            issues.append(
                Issue(
                    rule_id="fixture_violation",
                    file=rel_path(prompt_path, repo_root),
                    detail=f"{case_dir.name}: falta prompt.md.",
                )
            )
            continue
        expected = load_json(expected_path)
        skill_name = expected["skill"]
        try:
            skill_md = skill_skill_md(skill_name, repo_root=repo_root)
        except FileNotFoundError as exc:
            issues.append(
                Issue(
                    rule_id="fixture_violation",
                    file=rel_path(expected_path, repo_root),
                    detail=str(exc),
                )
            )
            continue
        text = skill_md.read_text(encoding="utf-8")
        needles = expected.get("skill_must_still_require", [])
        for err in require_contains(text, needles, f"{skill_name} ({case_dir.name})"):
            issues.append(
                Issue(
                    rule_id="fixture_violation",
                    file=rel_path(skill_md, repo_root),
                    detail=err,
                )
            )
        if not prompt_path.read_text(encoding="utf-8").strip():
            issues.append(
                Issue(
                    rule_id="fixture_violation",
                    file=rel_path(prompt_path, repo_root),
                    detail=f"{case_dir.name}: prompt.md está vacío.",
                )
            )
    return issues


class FixtureTests(unittest.TestCase):
    def test_fixture_cases_encode_expected_results(self) -> None:
        issues = collect_fixture_issues()
        if issues:
            rendered = "\n".join(issue.format_cli() for issue in issues)
            self.fail(f"Se encontraron errores en fixtures:\n{rendered}")


if __name__ == "__main__":
    unittest.main()
