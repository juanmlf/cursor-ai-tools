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

# Listado portable del contenido de un directorio (sin GNU find -printf).
dir_listing() {
  local dir="$1"
  local entry
  for entry in "$dir"/* "$dir"/.[!.]* "$dir"/..?*; do
    [ -e "$entry" ] || [ -L "$entry" ] || continue
    printf '%s\n' "$(basename "$entry")"
  done | LC_ALL=C sort
}

# 4) Destino que ya es un directorio real (p. ej. copia del CLI de skills)
BLOCK_HOME="$(mktemp -d)"
cleanup_block() { rm -rf "$BLOCK_HOME"; }
trap 'cleanup; cleanup_block' EXIT

export HOME="$BLOCK_HOME"
BLOCKED="$HOME/.agents/skills/commit-formatter"
mkdir -p "$BLOCKED"
printf 'cli-copy-marker\n' > "$BLOCKED/MARKER.txt"
BEFORE_LIST="$(dir_listing "$BLOCKED")"
BEFORE_CONTENT="$(cat "$BLOCKED/MARKER.txt")"

BLOCK_OUT=""
BLOCK_RC=0
set +e
BLOCK_OUT="$("$SETUP" --team mobile-core 2>&1)"
BLOCK_RC=$?
set -e

if [ "$BLOCK_RC" -ne 0 ]; then
  pass "setup sale distinto de 0 si un destino es un directorio real"
else
  fail "setup debía fallar si commit-formatter es un directorio real (exit $BLOCK_RC)"
fi

case "$BLOCK_OUT" in
  *"$BLOCKED"*) pass "el output nombra la carpeta bloqueada" ;;
  *) fail "el output no nombra $BLOCKED" ;;
esac

case "$BLOCK_OUT" in
  *"linked: commit-formatter"*) fail "no debía imprimir linked: commit-formatter" ;;
  *) pass "no imprime linked: commit-formatter" ;;
esac

case "$BLOCK_OUT" in
  *"now active globally"*) fail "no debía imprimir el mensaje de éxito" ;;
  *) pass "no imprime el mensaje de éxito" ;;
esac

if [ -d "$BLOCKED" ] && [ ! -L "$BLOCKED" ]; then
  pass "commit-formatter sigue siendo un directorio real"
else
  fail "commit-formatter debía seguir siendo un directorio real"
fi

AFTER_LIST="$(dir_listing "$BLOCKED")"
AFTER_CONTENT="$(cat "$BLOCKED/MARKER.txt" 2>/dev/null || true)"
if [ "$AFTER_LIST" = "$BEFORE_LIST" ] && [ "$AFTER_CONTENT" = "$BEFORE_CONTENT" ]; then
  pass "el contenido de la carpeta bloqueada no cambió"
else
  fail "el contenido de la carpeta bloqueada cambió"
fi

if [ -e "$BLOCKED/commit-formatter" ] || [ -L "$BLOCKED/commit-formatter" ]; then
  fail "no debía crear un symlink anidado dentro de la carpeta bloqueada"
else
  pass "nada anidado dentro de la carpeta bloqueada"
fi

expect_link "$HOME/.agents/skills/jira-ticket-generator"
expect_link "$HOME/.cursor/rules/engineering-manager.mdc"
expect_link "$HOME/.agents/skills/hotfix-monthly-metrics"

# 5) Recuperación: mover la carpeta fuera y reintentar
RECOVERY_DIR="$(mktemp -d)"
mv "$BLOCKED" "$RECOVERY_DIR/commit-formatter"
RECOVERY_RC=0
set +e
"$SETUP" --team mobile-core >/dev/null
RECOVERY_RC=$?
set -e
if [ "$RECOVERY_RC" -eq 0 ]; then
  pass "setup recupera después de mover la carpeta"
else
  fail "setup debía salir 0 después de mover la carpeta (exit $RECOVERY_RC)"
fi
if [ -L "$BLOCKED" ]; then
  RESOLVED="$(readlink "$BLOCKED")"
  if [ "$RESOLVED" = "$ROOT/skills/commit-formatter" ]; then
    pass "commit-formatter apunta al skill del repo"
  else
    fail "commit-formatter apunta a '$RESOLVED', no a $ROOT/skills/commit-formatter"
  fi
else
  fail "commit-formatter debía ser un symlink después de la recuperación"
fi
rm -rf "$RECOVERY_DIR"

# 6) Re-run normal sobre una instalación limpia
RERUN_HOME="$(mktemp -d)"
cleanup_rerun() { rm -rf "$RERUN_HOME"; }
trap 'cleanup; cleanup_block; cleanup_rerun' EXIT
export HOME="$RERUN_HOME"

if ! "$SETUP" --team mobile-core >/dev/null; then
  fail "install limpio para re-run"
else
  pass "install limpio para re-run"
fi

BEFORE_SKILL="$(readlink "$HOME/.agents/skills/commit-formatter")"
BEFORE_RULE="$(readlink "$HOME/.cursor/rules/engineering-manager.mdc")"
BEFORE_TEAM="$(readlink "$HOME/.agents/skills/hotfix-monthly-metrics")"

RERUN_RC=0
set +e
"$SETUP" --team mobile-core >/dev/null
RERUN_RC=$?
set -e
if [ "$RERUN_RC" -eq 0 ]; then
  pass "re-run sobre instalación limpia sale 0"
else
  fail "re-run sobre instalación limpia debía salir 0 (exit $RERUN_RC)"
fi

AFTER_SKILL="$(readlink "$HOME/.agents/skills/commit-formatter")"
AFTER_RULE="$(readlink "$HOME/.cursor/rules/engineering-manager.mdc")"
AFTER_TEAM="$(readlink "$HOME/.agents/skills/hotfix-monthly-metrics")"
if [ "$BEFORE_SKILL" = "$AFTER_SKILL" ] && [ "$BEFORE_RULE" = "$AFTER_RULE" ] && [ "$BEFORE_TEAM" = "$AFTER_TEAM" ]; then
  pass "re-run deja los symlinks iguales"
else
  fail "re-run cambió algún symlink"
fi

if [ "$FAILED" -ne 0 ]; then
  echo ""
  echo "setup smoke tests FAILED"
  exit 1
fi

echo ""
echo "setup smoke tests OK"
