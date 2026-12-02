"""Inventario: detecta altas/bajas accidentales de agents, skills y rules."""

from __future__ import annotations

import argparse
import json
import unittest
from pathlib import Path

from feedback import Issue
from helpers import (
    REPO_ROOT,
    TESTS_DIR,
    discover_agents,
    discover_core_rules,
    discover_global_skills,
    discover_role_rules,
    discover_team_skills,
    discover_teams,
    load_json,
    team_is_pending,
)

INVENTORY_PATH = TESTS_DIR / "inventory.json"


def current_inventory(repo_root: Path = REPO_ROOT) -> dict:
    team_skills: dict[str, list[str]] = {}
    for team, skill_dir in discover_team_skills(repo_root):
        team_skills.setdefault(team, []).append(skill_dir.name)
    for team in team_skills:
        team_skills[team] = sorted(team_skills[team])

    configured: list[str] = []
    pending: list[str] = []
    for team_dir in discover_teams(repo_root):
        if team_is_pending(team_dir):
            pending.append(team_dir.name)
        else:
            configured.append(team_dir.name)

    return {
        "agents": sorted(p.stem for p in discover_agents(repo_root)),
        "global_skills": sorted(p.name for p in discover_global_skills(repo_root)),
        "team_skills": dict(sorted(team_skills.items())),
        "core_rules": sorted(p.stem for p in discover_core_rules(repo_root)),
        "role_rules": sorted(p.stem for p in discover_role_rules(repo_root)),
        "configured_teams": sorted(configured),
        "pending_teams": sorted(pending),
        "required_team_rule_files": [
            "project-context.mdc",
            "jira-standards.mdc",
        ],
    }


def _describe_inventory_diff(expected: dict, actual: dict) -> str:
    parts: list[str] = []
    all_keys = sorted(set(expected) | set(actual))
    for key in all_keys:
        exp_val = expected.get(key)
        act_val = actual.get(key)
        if exp_val == act_val:
            continue
        if isinstance(exp_val, list) and isinstance(act_val, list):
            added = sorted(set(act_val) - set(exp_val))
            removed = sorted(set(exp_val) - set(act_val))
            chunks = []
            if added:
                chunks.append(f"agregados: {', '.join(added)}")
            if removed:
                chunks.append(f"eliminados: {', '.join(removed)}")
            if chunks:
                parts.append(f"{key} ({'; '.join(chunks)})")
            else:
                parts.append(f"{key} (orden/valores distintos)")
        else:
            parts.append(f"{key} cambió")
    return "; ".join(parts) or "el contenido difiere del estado actual del repo"


def collect_inventory_issues(
    *,
    repo_root: Path = REPO_ROOT,
    inventory_path: Path | None = None,
) -> list[Issue]:
    inv_path = inventory_path or (repo_root / "tests" / "inventory.json")
    if not inv_path.is_file():
        return [
            Issue(
                rule_id="inventory_out_of_sync",
                file="tests/inventory.json",
                detail="Falta tests/inventory.json. Generá el inventario con python3 tests/test_inventory.py --update.",
            )
        ]

    expected = load_json(inv_path)
    actual = current_inventory(repo_root)
    if expected == actual:
        return []

    diff_summary = _describe_inventory_diff(expected, actual)
    return [
        Issue(
            rule_id="inventory_out_of_sync",
            file="tests/inventory.json",
            detail=f"El inventario no coincide con el repo: {diff_summary}.",
        )
    ]


def write_inventory() -> None:
    data = current_inventory()
    INVENTORY_PATH.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {INVENTORY_PATH.relative_to(TESTS_DIR.parent)}")


class InventoryTests(unittest.TestCase):
    def test_inventory_matches_repo(self) -> None:
        issues = collect_inventory_issues()
        if issues:
            rendered = "\n".join(issue.format_cli() for issue in issues)
            self.fail(
                f"{rendered}\n\n"
                "Si el cambio es intencional, corré:\n"
                "  python3 tests/test_inventory.py --update"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--update",
        action="store_true",
        help="Reescribe tests/inventory.json con el estado actual del repo",
    )
    args, remaining = parser.parse_known_args()
    if args.update:
        write_inventory()
    else:
        unittest.main(argv=[__file__, *remaining])
