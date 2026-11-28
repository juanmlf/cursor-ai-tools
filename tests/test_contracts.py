"""Contratos de comportamiento: fragmentos que deben seguir presentes."""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import (
    REPO_ROOT,
    TESTS_DIR,
    discover_agents,
    discover_global_skills,
    discover_team_skills,
    load_json,
    parse_doc,
    require_contains,
)

CONTRACTS = load_json(TESTS_DIR / "contracts.json")


class ContractTests(unittest.TestCase):
    def test_agent_contracts(self) -> None:
        by_name = {p.stem: p for p in discover_agents()}
        for name, spec in CONTRACTS["agents"].items():
            with self.subTest(agent=name):
                self.assertIn(name, by_name, f"contrato apunta a agent inexistente: {name}")
                text = by_name[name].read_text(encoding="utf-8")
                errors = require_contains(text, spec.get("must_contain", []), name)
                self.assertEqual(errors, [], "\n".join(errors))

    def test_skill_contracts(self) -> None:
        skill_paths: dict[str, Path] = {
            p.name: p / "SKILL.md" for p in discover_global_skills()
        }
        for _team, skill_dir in discover_team_skills():
            skill_paths[skill_dir.name] = skill_dir / "SKILL.md"

        for name, spec in CONTRACTS["skills"].items():
            with self.subTest(skill=name):
                self.assertIn(name, skill_paths, f"contrato apunta a skill inexistente: {name}")
                text = skill_paths[name].read_text(encoding="utf-8")
                errors = require_contains(text, spec.get("must_contain", []), name)
                self.assertEqual(errors, [], "\n".join(errors))

    def test_rule_contracts(self) -> None:
        for rel, spec in CONTRACTS["rules"].items():
            path = REPO_ROOT / "rules" / rel
            with self.subTest(rule=rel):
                self.assertTrue(path.is_file(), f"contrato apunta a rule inexistente: {rel}")
                doc = parse_doc(path)
                if "alwaysApply" in spec:
                    self.assertEqual(doc.frontmatter.get("alwaysApply"), spec["alwaysApply"])
                errors = require_contains(doc.raw, spec.get("must_contain", []), rel)
                self.assertEqual(errors, [], "\n".join(errors))


if __name__ == "__main__":
    unittest.main()
