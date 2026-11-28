"""Validaciones estructurales de agents, rules y skills."""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import (
    REPO_ROOT,
    discover_agents,
    discover_core_rules,
    discover_global_skills,
    discover_role_rules,
    discover_team_skills,
    discover_teams,
    parse_doc,
    team_is_pending,
)


class StructureTests(unittest.TestCase):
    def test_agents_have_valid_frontmatter(self) -> None:
        agents = discover_agents()
        self.assertGreater(len(agents), 0, "no hay agents/*.md")
        for path in agents:
            doc = parse_doc(path)
            stem = path.stem
            with self.subTest(agent=stem):
                self.assertIn("name", doc.frontmatter)
                self.assertIn("description", doc.frontmatter)
                self.assertEqual(doc.frontmatter["name"], stem)
                self.assertTrue(
                    str(doc.frontmatter["description"]).strip(),
                    f"{stem}: description vacía",
                )
                self.assertTrue(doc.body.strip(), f"{stem}: body vacío")

    def test_global_skills_layout(self) -> None:
        skills = discover_global_skills()
        self.assertGreater(len(skills), 0)
        for skill_dir in skills:
            with self.subTest(skill=skill_dir.name):
                skill_md = skill_dir / "SKILL.md"
                readme = skill_dir / "README.md"
                self.assertTrue(skill_md.is_file(), f"{skill_dir.name}: falta SKILL.md")
                self.assertTrue(readme.is_file(), f"{skill_dir.name}: falta README.md")
                doc = parse_doc(skill_md)
                self.assertEqual(doc.frontmatter.get("name"), skill_dir.name)
                self.assertTrue(str(doc.frontmatter.get("description", "")).strip())
                self.assertTrue(doc.body.strip())

    def test_team_skills_layout(self) -> None:
        for team, skill_dir in discover_team_skills():
            with self.subTest(team=team, skill=skill_dir.name):
                skill_md = skill_dir / "SKILL.md"
                self.assertTrue(skill_md.is_file(), f"{team}/{skill_dir.name}: falta SKILL.md")
                self.assertTrue(
                    (skill_dir / "README.md").is_file(),
                    f"{team}/{skill_dir.name}: falta README.md",
                )
                doc = parse_doc(skill_md)
                self.assertEqual(doc.frontmatter.get("name"), skill_dir.name)
                self.assertTrue(str(doc.frontmatter.get("description", "")).strip())

    def test_core_and_role_rules(self) -> None:
        for path in discover_core_rules() + discover_role_rules():
            rel = path.relative_to(REPO_ROOT)
            with self.subTest(rule=str(rel)):
                doc = parse_doc(path)
                self.assertIn("description", doc.frontmatter)
                self.assertTrue(
                    str(doc.frontmatter["description"]).strip(),
                    f"{rel}: description vacía",
                )
                self.assertIn("alwaysApply", doc.frontmatter)
                self.assertIsInstance(doc.frontmatter["alwaysApply"], bool)
                self.assertTrue(doc.body.strip())

    def test_configured_teams_have_required_files(self) -> None:
        template = REPO_ROOT / "rules" / "teams" / "_template"
        for required in ("project-context.mdc", "jira-standards.mdc"):
            self.assertTrue((template / required).is_file(), f"_template falta {required}")

        for team_dir in discover_teams():
            with self.subTest(team=team_dir.name):
                if team_is_pending(team_dir):
                    mdc_files = list(team_dir.glob("*.mdc"))
                    self.assertEqual(
                        mdc_files,
                        [],
                        f"{team_dir.name}: pending no debería tener .mdc versionados",
                    )
                    continue
                for required in ("project-context.mdc", "jira-standards.mdc"):
                    path = team_dir / required
                    self.assertTrue(path.is_file(), f"{team_dir.name}: falta {required}")
                    doc = parse_doc(path)
                    self.assertIn("description", doc.frontmatter)
                    self.assertTrue(str(doc.frontmatter["description"]).strip())

    def test_no_skill_named_teams_or_local_at_root(self) -> None:
        """setup.sh ignora skills/teams y skills/local; no deben ser skills reales."""
        for name in ("teams", "local"):
            fake = REPO_ROOT / "skills" / name / "SKILL.md"
            self.assertFalse(fake.is_file(), f"skills/{name}/ no debe ser una skill")


if __name__ == "__main__":
    unittest.main()
