"""Contratos de comportamiento: fragmentos que deben seguir presentes."""

from __future__ import annotations

import unittest
from pathlib import Path

from feedback import Issue
from helpers import (
    REPO_ROOT,
    TESTS_DIR,
    FrontmatterError,
    discover_agents,
    discover_global_skills,
    discover_team_skills,
    load_json,
    parse_doc,
    rel_path,
    require_contains,
)

CONTRACTS = load_json(TESTS_DIR / "contracts.json")


def collect_contract_issues(
    *,
    repo_root: Path = REPO_ROOT,
    contracts: dict | None = None,
) -> list[Issue]:
    spec_root = contracts if contracts is not None else CONTRACTS
    issues: list[Issue] = []

    by_agent = {p.stem: p for p in discover_agents(repo_root)}
    for name, spec in spec_root.get("agents", {}).items():
        if name not in by_agent:
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=f"agents/{name}.md",
                    detail=f"Contrato apunta a agent inexistente: {name}.",
                )
            )
            continue
        text = by_agent[name].read_text(encoding="utf-8")
        for err in require_contains(text, spec.get("must_contain", []), name):
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=rel_path(by_agent[name], repo_root),
                    detail=err,
                )
            )

    skill_paths: dict[str, Path] = {
        p.name: p / "SKILL.md" for p in discover_global_skills(repo_root)
    }
    for _team, skill_dir in discover_team_skills(repo_root):
        skill_paths[skill_dir.name] = skill_dir / "SKILL.md"

    for name, spec in spec_root.get("skills", {}).items():
        if name not in skill_paths or not skill_paths[name].is_file():
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=f"skills/{name}/SKILL.md",
                    detail=f"Contrato apunta a skill inexistente: {name}.",
                )
            )
            continue
        text = skill_paths[name].read_text(encoding="utf-8")
        for err in require_contains(text, spec.get("must_contain", []), name):
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=rel_path(skill_paths[name], repo_root),
                    detail=err,
                )
            )

    for rel, spec in spec_root.get("rules", {}).items():
        path = repo_root / "rules" / rel
        if not path.is_file():
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=f"rules/{rel}",
                    detail=f"Contrato apunta a rule inexistente: {rel}.",
                )
            )
            continue
        try:
            doc = parse_doc(path, repo_root=repo_root)
        except FrontmatterError as exc:
            issues.append(
                Issue(
                    rule_id="missing_frontmatter" if exc.missing else "invalid_yaml_frontmatter",
                    file=f"rules/{rel}",
                    line=exc.line,
                    detail=str(exc),
                )
            )
            continue
        if "alwaysApply" in spec and doc.frontmatter.get("alwaysApply") != spec["alwaysApply"]:
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=f"rules/{rel}",
                    detail=(
                        f"{rel}: alwaysApply esperado={spec['alwaysApply']!r}, "
                        f"actual={doc.frontmatter.get('alwaysApply')!r}."
                    ),
                )
            )
        for err in require_contains(doc.raw, spec.get("must_contain", []), rel):
            issues.append(
                Issue(
                    rule_id="contract_violation",
                    file=f"rules/{rel}",
                    detail=err,
                )
            )

    return issues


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
