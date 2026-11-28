"""Inventario: detecta altas/bajas accidentales de agents, skills y rules."""

from __future__ import annotations

import argparse
import json
import unittest
from pathlib import Path

from helpers import (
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


def current_inventory() -> dict:
    team_skills: dict[str, list[str]] = {}
    for team, skill_dir in discover_team_skills():
        team_skills.setdefault(team, []).append(skill_dir.name)
    for team in team_skills:
        team_skills[team] = sorted(team_skills[team])

    configured: list[str] = []
    pending: list[str] = []
    for team_dir in discover_teams():
        if team_is_pending(team_dir):
            pending.append(team_dir.name)
        else:
            configured.append(team_dir.name)

    return {
        "agents": sorted(p.stem for p in discover_agents()),
        "global_skills": sorted(p.name for p in discover_global_skills()),
        "team_skills": dict(sorted(team_skills.items())),
        "core_rules": sorted(p.stem for p in discover_core_rules()),
        "role_rules": sorted(p.stem for p in discover_role_rules()),
        "configured_teams": sorted(configured),
        "pending_teams": sorted(pending),
        "required_team_rule_files": [
            "project-context.mdc",
            "jira-standards.mdc",
        ],
    }


def write_inventory() -> None:
    data = current_inventory()
    INVENTORY_PATH.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {INVENTORY_PATH.relative_to(TESTS_DIR.parent)}")


class InventoryTests(unittest.TestCase):
    def test_inventory_matches_repo(self) -> None:
        expected = load_json(INVENTORY_PATH)
        actual = current_inventory()
        self.assertEqual(
            expected,
            actual,
            "El inventario no coincide con el repo.\n"
            "Si el cambio es intencional, corré:\n"
            "  python3 tests/test_inventory.py --update",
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
