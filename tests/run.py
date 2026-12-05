#!/usr/bin/env python3
"""Runner de la suite de automation de agents / rules / skills."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent

if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

from feedback import (  # noqa: E402
    Issue,
    build_payload,
    render_github_annotations,
    render_job_summary,
)
from test_contracts import collect_contract_issues  # noqa: E402
from test_fixtures import collect_fixture_issues  # noqa: E402
from test_hygiene import collect_hygiene_issues  # noqa: E402
from test_inventory import collect_inventory_issues  # noqa: E402
from test_ruleset import collect_ruleset_issues  # noqa: E402
from test_structure import collect_structure_issues  # noqa: E402


def run_unittest_suite(pattern: str, verbosity: int) -> int:
    loader = unittest.TestLoader()
    suite = loader.discover(str(TESTS_DIR), pattern=pattern)
    result = unittest.TextTestRunner(verbosity=verbosity).run(suite)
    return 0 if result.wasSuccessful() else 1


def run_setup_smoke() -> int:
    script = TESTS_DIR / "test_setup.sh"
    proc = subprocess.run(["bash", str(script)], cwd=str(REPO_ROOT))
    return proc.returncode


def collect_all_issues(*, unit_failed: bool, setup_failed: bool, run_unit: bool) -> list[Issue]:
    issues: list[Issue] = []
    if run_unit:
        issues.extend(collect_structure_issues())
        issues.extend(collect_hygiene_issues())
        issues.extend(collect_inventory_issues())
        issues.extend(collect_contract_issues())
        issues.extend(collect_fixture_issues())
        issues.extend(collect_ruleset_issues())
    if setup_failed:
        issues.append(
            Issue(
                rule_id="setup_smoke_failed",
                file="setup.sh",
                detail="Falló el smoke test tests/test_setup.sh al instalar symlinks en un HOME temporal.",
            )
        )
    if unit_failed and not issues:
        issues.append(
            Issue(
                rule_id="unexpected_test_failure",
                file="tests/run.py",
                detail="Uno o más tests fallaron sin issue estructurado; revisá el log del job.",
            )
        )
    return issues


def _parse_pr_number(raw: str | None) -> int | None:
    if not raw:
        return None
    cleaned = raw.strip()
    if not cleaned:
        return None
    try:
        value = int(cleaned)
    except ValueError:
        return None
    return value if value > 0 else None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Tests de regresión para agents, rules y skills de cursor-ai-tools",
    )
    parser.add_argument(
        "--unit-only",
        action="store_true",
        help="Solo tests Python (sin smoke de setup.sh)",
    )
    parser.add_argument(
        "--setup-only",
        action="store_true",
        help="Solo smoke de setup.sh",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=1,
        help="Verbosity de unittest (-v / -vv)",
    )
    parser.add_argument(
        "--pattern",
        default="test_*.py",
        help="Patrón de discovery de unittest (default: test_*.py)",
    )
    parser.add_argument(
        "--github-annotations",
        action="store_true",
        default=os.environ.get("GITHUB_ACTIONS", "").lower() == "true",
        help="Imprime anotaciones ::error compatibles con GitHub Actions",
    )
    parser.add_argument(
        "--summary-file",
        default=os.environ.get("GITHUB_STEP_SUMMARY") or None,
        help="Ruta donde escribir el resumen Markdown (default: $GITHUB_STEP_SUMMARY)",
    )
    parser.add_argument(
        "--json-report",
        default=None,
        help="Ruta donde escribir el reporte estructurado pr-feedback.json",
    )
    parser.add_argument(
        "--pr-number",
        default=os.environ.get("PR_NUMBER") or None,
        help="Número de PR asociado al reporte JSON (opcional)",
    )
    args = parser.parse_args()

    unit_code = 0
    setup_code = 0
    run_unit = not args.setup_only
    run_setup = not args.unit_only

    if run_unit:
        print("=== Unit / contract / fixture / hygiene tests ===")
        unit_code = run_unittest_suite(args.pattern, args.verbose)
    if run_setup:
        print("\n=== setup.sh smoke tests ===")
        setup_code = run_setup_smoke()

    passed = unit_code == 0 and setup_code == 0
    issues = collect_all_issues(
        unit_failed=unit_code != 0,
        setup_failed=setup_code != 0,
        run_unit=run_unit,
    )
    payload = build_payload(
        issues,
        passed=passed,
        pr_number=_parse_pr_number(args.pr_number),
    )

    if args.github_annotations and issues:
        print("\n=== GitHub Actions annotations ===")
        for line in render_github_annotations(issues):
            print(line)

    if args.summary_file:
        summary_path = Path(args.summary_file)
        summary_path.parent.mkdir(parents=True, exist_ok=True)
        with summary_path.open("a", encoding="utf-8") as fh:
            fh.write(render_job_summary(payload))

    if args.json_report:
        report_path = Path(args.json_report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    if not passed:
        if issues:
            print("\n=== Resumen accionable de errores ===")
            for issue in issues:
                print(issue.format_cli())
        print("\nFAILED")
        return 1

    print("\nALL TESTS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
