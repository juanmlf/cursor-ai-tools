"""Regresión: el ruleset versionado debe coincidir con la política Protect main."""

from __future__ import annotations

import unittest
from pathlib import Path

from feedback import Issue
from helpers import REPO_ROOT, load_json

RULESET_PATH = REPO_ROOT / ".github" / "rulesets" / "protect-main.json"
CODEOWNERS_PATH = REPO_ROOT / ".github" / "CODEOWNERS"

# Payload canónico alineado al ruleset activo en GitHub
# ("Protect main — Admin approval required").
EXPECTED_RULESET = {
    "name": "Protect main — Admin approval required",
    "target": "branch",
    "enforcement": "active",
    "conditions": {
        "ref_name": {
            "include": ["refs/heads/main"],
            "exclude": [],
        }
    },
    "bypass_actors": [
        {
            "actor_id": 5,  # Repository admin
            "actor_type": "RepositoryRole",
            "bypass_mode": "always",
        }
    ],
    "rules": [
        {
            "type": "pull_request",
            "parameters": {
                "required_approving_review_count": 1,
                "dismiss_stale_reviews_on_push": True,
                "require_code_owner_review": True,
                "require_last_push_approval": True,
                "required_review_thread_resolution": False,
                "required_reviewers": [],
                "require_extra_approval_for_unattributed_changes": True,
                "allowed_merge_methods": ["merge"],
            },
        },
        {"type": "deletion"},
        {"type": "non_fast_forward"},
    ],
}


def collect_ruleset_issues(repo_root: Path = REPO_ROOT) -> list[Issue]:
    issues: list[Issue] = []
    ruleset_path = repo_root / ".github" / "rulesets" / "protect-main.json"
    codeowners_path = repo_root / ".github" / "CODEOWNERS"
    script_path = repo_root / ".github" / "scripts" / "apply-protect-main-ruleset.sh"

    if not ruleset_path.is_file():
        issues.append(
            Issue(
                rule_id="ruleset_mismatch",
                file=".github/rulesets/protect-main.json",
                detail="Falta .github/rulesets/protect-main.json.",
            )
        )
    elif load_json(ruleset_path) != EXPECTED_RULESET:
        issues.append(
            Issue(
                rule_id="ruleset_mismatch",
                file=".github/rulesets/protect-main.json",
                detail="protect-main.json no coincide con la política acordada del ruleset.",
            )
        )

    if not codeowners_path.is_file():
        issues.append(
            Issue(
                rule_id="ruleset_mismatch",
                file=".github/CODEOWNERS",
                detail="Falta .github/CODEOWNERS.",
            )
        )
    else:
        text = codeowners_path.read_text(encoding="utf-8")
        if "* @juanmlf" not in text or "Admin" not in text:
            issues.append(
                Issue(
                    rule_id="ruleset_mismatch",
                    file=".github/CODEOWNERS",
                    detail="CODEOWNERS debe requerir revisión de Admin (`* @juanmlf`).",
                )
            )

    if not script_path.is_file():
        issues.append(
            Issue(
                rule_id="ruleset_mismatch",
                file=".github/scripts/apply-protect-main-ruleset.sh",
                detail="Falta .github/scripts/apply-protect-main-ruleset.sh.",
            )
        )
    else:
        content = script_path.read_text(encoding="utf-8")
        if (
            "Protect main — Admin approval required" not in content
            or "protect-main.json" not in content
        ):
            issues.append(
                Issue(
                    rule_id="ruleset_mismatch",
                    file=".github/scripts/apply-protect-main-ruleset.sh",
                    detail="El script apply-protect-main-ruleset.sh se desalineó de protect-main.json.",
                )
            )

    return issues


class RulesetTests(unittest.TestCase):
    def test_protect_main_ruleset_matches_policy(self) -> None:
        self.assertTrue(RULESET_PATH.is_file(), "falta .github/rulesets/protect-main.json")
        actual = load_json(RULESET_PATH)
        self.assertEqual(
            actual,
            EXPECTED_RULESET,
            "protect-main.json no coincide con la política acordada del ruleset",
        )

    def test_codeowners_requires_admin(self) -> None:
        self.assertTrue(CODEOWNERS_PATH.is_file(), "falta .github/CODEOWNERS")
        text = CODEOWNERS_PATH.read_text(encoding="utf-8")
        self.assertIn("* @juanmlf", text)
        self.assertIn("Admin", text)

    def test_apply_script_exists(self) -> None:
        script = REPO_ROOT / ".github" / "scripts" / "apply-protect-main-ruleset.sh"
        self.assertTrue(script.is_file())
        content = script.read_text(encoding="utf-8")
        self.assertIn("Protect main — Admin approval required", content)
        self.assertIn("protect-main.json", content)


if __name__ == "__main__":
    unittest.main()
