"""Fixtures de regresión: escenarios con resultados esperados (contrato en SKILL.md)."""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import (
    REPO_ROOT,
    TESTS_DIR,
    discover_global_skills,
    discover_team_skills,
    load_json,
    require_contains,
)

FIXTURES_DIR = TESTS_DIR / "fixtures"


def skill_skill_md(name: str) -> Path:
    for skill_dir in discover_global_skills():
        if skill_dir.name == name:
            return skill_dir / "SKILL.md"
    for _team, skill_dir in discover_team_skills():
        if skill_dir.name == name:
            return skill_dir / "SKILL.md"
    raise FileNotFoundError(f"skill no encontrada: {name}")


class FixtureTests(unittest.TestCase):
    def test_fixture_cases_encode_expected_results(self) -> None:
        cases = sorted(FIXTURES_DIR.glob("*/*/expected.json"))
        self.assertGreater(len(cases), 0, "no hay fixtures en tests/fixtures/")

        for expected_path in cases:
            case_dir = expected_path.parent
            prompt_path = case_dir / "prompt.md"
            with self.subTest(case=str(case_dir.relative_to(FIXTURES_DIR))):
                self.assertTrue(prompt_path.is_file(), f"{case_dir}: falta prompt.md")
                expected = load_json(expected_path)
                skill_name = expected["skill"]
                skill_md = skill_skill_md(skill_name)
                text = skill_md.read_text(encoding="utf-8")
                needles = expected.get("skill_must_still_require", [])
                errors = require_contains(
                    text,
                    needles,
                    f"{skill_name} ({case_dir.name})",
                )
                self.assertEqual(errors, [], "\n".join(errors))

                # El prompt documenta el escenario humano; no debe estar vacío.
                self.assertTrue(prompt_path.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    unittest.main()
