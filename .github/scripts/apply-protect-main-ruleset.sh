#!/usr/bin/env bash
# Apply the "Protect main — Admin approval required" repository ruleset.
# Must be run by the repo Admin (juanmlf) with a token that can manage rulesets.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
RULESET_FILE="$ROOT/.github/rulesets/protect-main.json"
OWNER="${OWNER:-juanmlf}"
REPO="${REPO:-cursor-ai-tools}"

if [[ ! -f "$RULESET_FILE" ]]; then
  echo "Missing ruleset file: $RULESET_FILE" >&2
  exit 1
fi

if ! command -v gh >/dev/null 2>&1; then
  echo "GitHub CLI (gh) is required." >&2
  exit 1
fi

echo "Authenticated as: $(gh api user --jq .login)"
echo "Applying ruleset to $OWNER/$REPO ..."

EXISTING_ID="$(gh api "repos/$OWNER/$REPO/rulesets" --jq '.[] | select(.name=="Protect main — Admin approval required") | .id' | head -n1 || true)"

if [[ -n "${EXISTING_ID}" ]]; then
  echo "Updating existing ruleset id=$EXISTING_ID"
  gh api -X PUT "repos/$OWNER/$REPO/rulesets/$EXISTING_ID" --input "$RULESET_FILE"
else
  echo "Creating new ruleset"
  gh api -X POST "repos/$OWNER/$REPO/rulesets" --input "$RULESET_FILE"
fi

echo
echo "Active branch rulesets:"
gh api "repos/$OWNER/$REPO/rulesets" --jq '.[] | {id,name,enforcement,target}'
echo
echo "main protected flag:"
gh api "repos/$OWNER/$REPO/branches/main" --jq '{name,protected}'
