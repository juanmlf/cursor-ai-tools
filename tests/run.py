#!/usr/bin/env python3
"""Runner de la suite de automation de agents / rules / skills."""

from __future__ import annotations

import argparse
import subprocess
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent


def run_unittest_suite(pattern: str, verbosity: int) -> int:
    sys.path.insert(0, str(TESTS_DIR))
    loader = unittest.TestLoader()
    suite = loader.discover(str(TESTS_DIR), pattern=pattern)
    result = unittest.TextTestRunner(verbosity=verbosity).run(suite)
    return 0 if result.wasSuccessful() else 1


def run_setup_smoke() -> int:
    script = TESTS_DIR / "test_setup.sh"
    proc = subprocess.run(["bash", str(script)], cwd=str(REPO_ROOT))
    return proc.returncode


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
    args = parser.parse_args()

    codes: list[int] = []
    if not args.setup_only:
        print("=== Unit / contract / fixture tests ===")
        codes.append(run_unittest_suite(args.pattern, args.verbose))
    if not args.unit_only:
        print("\n=== setup.sh smoke tests ===")
        codes.append(run_setup_smoke())

    if any(code != 0 for code in codes):
        print("\nFAILED")
        return 1
    print("\nALL TESTS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
