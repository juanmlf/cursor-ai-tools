#!/usr/bin/env bash
# Smoke tests de setup.sh (sintaxis + install dry en HOME temporal).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SETUP="$ROOT/setup.sh"
FAILED=0

pass() { printf "✔ %s\n" "$*"; }
fail() { printf "✖ %s\n" "$*"; FAILED=1; }

# 1) Sintaxis bash
if bash -n "$SETUP"; then
  pass "bash -n setup.sh"
else
  fail "bash -n setup.sh"
fi

# 2) --help no falla
if "$SETUP" --help >/dev/null; then
  pass "setup.sh --help"
else
  fail "setup.sh --help"
fi

# 3) Install en HOME temporal (sin git pull)
TMP_HOME="$(mktemp -d)"
cleanup() { rm -rf "$TMP_HOME"; }
trap cleanup EXIT

export HOME="$TMP_HOME"
export SETUP_SKIP_PULL=1

if ! "$SETUP" --team mobile-core >/dev/null; then
  fail "setup.sh --team mobile-core (HOME temporal)"
else
  pass "setup.sh --team mobile-core (HOME temporal)"
fi

expect_link() {
  local dest="$1"
  if [ -L "$dest" ]; then
    pass "symlink: $dest"
  else
    fail "faltaba symlink: $dest"
  fi
}

expect_link "$HOME/.cursor/agents/pr-reviewer.md"
expect_link "$HOME/.cursor/rules/subagent-visual-indicator.mdc"
expect_link "$HOME/.cursor/rules/engineering-manager.mdc"
expect_link "$HOME/.cursor/rules/project-context.mdc"
expect_link "$HOME/.agents/skills/commit-formatter"
expect_link "$HOME/.agents/skills/jira-ticket-generator"
expect_link "$HOME/.agents/skills/hotfix-monthly-metrics"

# skills/teams no debe instalarse como skill
if [ -e "$HOME/.agents/skills/teams" ]; then
  fail "skills/teams no debería linkearse como skill"
else
  pass "skills/teams no linkeado como skill"
fi

if [ "$FAILED" -ne 0 ]; then
  echo ""
  echo "setup smoke tests FAILED"
  exit 1
fi

echo ""
echo "setup smoke tests OK"
