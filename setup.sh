#!/usr/bin/env bash
# setup.sh — Instala rules, skills y sub-agentes de cursor-ai-tools como symlinks globales.
#
# Uso:
#   ./setup.sh                              # base + todos los roles + pregunta equipo
#   ./setup.sh all                          # todo sin preguntas (equipo: mobile-core)
#   ./setup.sh --role <em|pm|tech-lead>     # base + rol específico + pregunta equipo
#   ./setup.sh --team <nombre>              # base + todos los roles + equipo específico
#   ./setup.sh --role X --team Y            # base + rol + equipo específicos

set -euo pipefail

# Conservar argv: el parseo de opciones hace shift.
SETUP_ARGS=("$@")
# Destinos bloqueados por un directorio real (no un symlink).
BLOCKED_DESTS=()

# ── Resolver ruta real del repo ───────────────────────────────────────────────
SOURCE="${BASH_SOURCE[0]}"
while [ -h "$SOURCE" ]; do
  DIR="$(cd -P "$(dirname "$SOURCE")" && pwd)"
  SOURCE="$(readlink "$SOURCE")"
  [[ "$SOURCE" != /* ]] && SOURCE="$DIR/$SOURCE"
done
REPO="$(cd -P "$(dirname "$SOURCE")" && pwd)"

# ── Directorios fuente ────────────────────────────────────────────────────────
AGENTS_SRC="$REPO/agents"
RULES_CORE_SRC="$REPO/rules/core"
RULES_ROLES_SRC="$REPO/rules/roles"
RULES_TEAMS_SRC="$REPO/rules/teams"
SKILLS_SRC="$REPO/skills"

# ── Directorios destino ───────────────────────────────────────────────────────
AGENTS_DEST="$HOME/.cursor/agents"
RULES_DEST="$HOME/.cursor/rules"
SKILLS_DEST="$HOME/.agents/skills"

# ── Helpers ───────────────────────────────────────────────────────────────────
green()  { printf "\033[0;32m✔ %s\033[0m\n" "$*"; }
yellow() { printf "\033[0;33m⚠ %s\033[0m\n" "$*"; }
red()    { printf "\033[0;31m✖ %s\033[0m\n" "$*"; }
blue()   { printf "\033[0;34m▶ %s\033[0m\n" "$*"; }

# Backup fuera del directorio de instalación; no reutiliza un path existente.
unique_blocked_backup() {
  local dest="$1"
  local install_dir parent base candidate n
  install_dir="$(dirname "$dest")"
  parent="$(dirname "$install_dir")"
  base="$(basename "$dest")"
  candidate="$parent/${base}.setup-backup"
  n=1
  while [ -e "$candidate" ] || [ -L "$candidate" ]; do
    candidate="$parent/${base}.setup-backup.$n"
    n=$((n + 1))
  done
  printf '%s\n' "$candidate"
}

# Reconstruye la invocación original; ${arr[@]} vacío falla con set -u en bash 3.2.
setup_rerun_cmd() {
  local arg
  printf './setup.sh'
  if [ "${#SETUP_ARGS[@]}" -gt 0 ]; then
    for arg in "${SETUP_ARGS[@]}"; do
      printf ' %q' "$arg"
    done
  fi
}

# No enlazar, no crear nada adentro y no modificar el directorio.
report_blocked_dir() {
  local dest="$1"
  local backup rerun
  backup="$(unique_blocked_backup "$dest")"
  rerun="$(setup_rerun_cmd)"
  BLOCKED_DESTS+=("$dest")
  red "blocked: $dest is a real directory, not a symlink"
  echo "Move it out of the way, then rerun ${rerun}:"
  # El chequeo evita anidar o pisar un backup previo si se corre dos veces.
  printf '  [ ! -e "%s" ] && mv "%s" "%s"\n' "$backup" "$dest" "$backup"
}

link() {
  local src="${1%/}" dest="$2"
  # ln -sfn sobre un directorio real crea el symlink adentro y deja la copia vieja.
  if [ -d "$dest" ] && [ ! -L "$dest" ]; then
    report_blocked_dir "$dest"
    return 0
  fi
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$src" ]; then
    yellow "already linked: $(basename "$dest")"
  else
    # -n: si dest ya es un symlink a un directorio, reemplazarlo en vez de crear el link adentro
    ln -sfn "$src" "$dest"
    green "linked: $(basename "$dest")"
  fi
}

# Elimina symlinks rotos que apunten a este repo. No toca links de otras fuentes.
prune_orphans() {
  local dest_dir="$1"
  [ -d "$dest_dir" ] || return 0
  for entry in "$dest_dir"/*; do
    [ -L "$entry" ] || continue
    local target
    target="$(readlink "$entry")"
    [[ "$target" == "$REPO"* ]] || continue
    [ -e "$entry" ] && continue
    rm "$entry"
    red "removed orphan: $(basename "$entry")"
  done
}

# ── Git pull ──────────────────────────────────────────────────────────────────
update_repo() {
  echo ""
  blue "Pulling latest changes..."
  git -C "$REPO" pull --ff-only || yellow "git pull failed — continuing with the local copy."
}

# ── Base (siempre se instala) ─────────────────────────────────────────────────
sync_agents() {
  echo ""
  blue "Syncing agents → $AGENTS_DEST"
  mkdir -p "$AGENTS_DEST"
  prune_orphans "$AGENTS_DEST"
  local count=0
  for f in "$AGENTS_SRC"/*.md; do
    [ -e "$f" ] || continue
    link "$f" "$AGENTS_DEST/$(basename "$f")"
    ((count++)) || true
  done
  if [ "$count" -eq 0 ]; then yellow "No .md files found in agents/"; fi
}

sync_core_rules() {
  echo ""
  blue "Syncing core rules → $RULES_DEST"
  mkdir -p "$RULES_DEST"
  prune_orphans "$RULES_DEST"
  local count=0
  for f in "$RULES_CORE_SRC"/*.mdc; do
    [ -e "$f" ] || continue
    link "$f" "$RULES_DEST/$(basename "$f")"
    ((count++)) || true
  done
  if [ "$count" -eq 0 ]; then yellow "No .mdc files found in rules/core/"; fi
}

sync_skills() {
  echo ""
  blue "Syncing skills → $SKILLS_DEST"
  mkdir -p "$SKILLS_DEST"
  prune_orphans "$SKILLS_DEST"
  local count=0
  for d in "$SKILLS_SRC"/*/ "$SKILLS_SRC"/local/*/; do
    [ -d "$d" ] || continue
    case "$(basename "$d")" in teams|local) continue ;; esac
    link "$d" "$SKILLS_DEST/$(basename "$d")"
    ((count++)) || true
  done
  if [ "$count" -eq 0 ]; then yellow "No skill folders found in skills/"; fi
}

sync_team_skills() {
  local team="$1"
  local team_skills="$SKILLS_SRC/teams/$team"
  [ -d "$team_skills" ] || return 0
  echo ""
  blue "Syncing team skills: $team → $SKILLS_DEST"
  mkdir -p "$SKILLS_DEST"
  for d in "$team_skills"/*/ "$team_skills"/local/*/; do
    [ -d "$d" ] || continue
    [ "$(basename "$d")" = local ] && continue
    link "$d" "$SKILLS_DEST/$(basename "$d")"
  done
}

# ── Roles ─────────────────────────────────────────────────────────────────────
sync_role() {
  local role="$1"
  # Aliases: short names → filename
  case "$role" in
    em)         role="engineering-manager" ;;
    pm)         role="product-manager" ;;
    tech-lead)  role="tech-lead" ;;
  esac
  local file="$RULES_ROLES_SRC/${role}.mdc"
  if [ ! -f "$file" ]; then
    red "Role not found: '$role'"
    echo ""
    echo "Available roles:"
    echo "  - em  (engineering-manager)"
    echo "  - pm  (product-manager)"
    echo "  - tech-lead"
    exit 1
  fi
  echo ""
  blue "Syncing role: $role"
  mkdir -p "$RULES_DEST"
  link "$file" "$RULES_DEST/$(basename "$file")"
}

sync_all_roles() {
  echo ""
  blue "Syncing all roles → $RULES_DEST"
  mkdir -p "$RULES_DEST"
  local count=0
  for f in "$RULES_ROLES_SRC"/*.mdc; do
    [ -e "$f" ] || continue
    link "$f" "$RULES_DEST/$(basename "$f")"
    ((count++)) || true
  done
  if [ "$count" -eq 0 ]; then yellow "No .mdc files found in rules/roles/"; fi
}

# ── Equipos ───────────────────────────────────────────────────────────────────
sync_team() {
  local team="$1"
  local team_dir="$RULES_TEAMS_SRC/$team"

  if [ ! -d "$team_dir" ]; then
    red "Team not found: '$team'"
    echo ""
    echo "Available teams:"
    for d in "$RULES_TEAMS_SRC"/*/; do
      local name
      name="$(basename "$d")"
      [[ "$name" == _template ]] && continue
      [ -f "$d/.gitkeep" ] && echo "  - $name (pendiente de configurar)" || echo "  - $name"
    done
    exit 1
  fi

  if [ -f "$team_dir/.gitkeep" ]; then
    yellow "Team '$team' exists but has no configuration yet."
    yellow "Copy rules/teams/_template/ files to rules/teams/$team/ and fill in your team's data."
    exit 1
  fi

  echo ""
  blue "Syncing team: $team → $RULES_DEST"
  mkdir -p "$RULES_DEST"
  local count=0
  for f in "$team_dir"/*.mdc; do
    [ -e "$f" ] || continue
    link "$f" "$RULES_DEST/$(basename "$f")"
    ((count++)) || true
  done
  if [ "$count" -eq 0 ]; then yellow "No .mdc files found in rules/teams/$team/"; fi

  sync_team_skills "$team"
}

init_team() {
  local team="$1"
  local team_dir="$RULES_TEAMS_SRC/$team"
  local template_dir="$RULES_TEAMS_SRC/_template"

  if [ -d "$team_dir" ] && [ ! -f "$team_dir/.gitkeep" ]; then
    yellow "Team '$team' already has configuration in rules/teams/$team/. Nothing to do."
    exit 0
  fi

  echo ""
  blue "Initializing team: $team"
  mkdir -p "$team_dir"

  for f in "$template_dir"/*.mdc; do
    [ -e "$f" ] || continue
    local dest="$team_dir/$(basename "$f")"
    cp "$f" "$dest"
    green "created: rules/teams/$team/$(basename "$f")"
  done

  # Remove .gitkeep if it existed
  rm -f "$team_dir/.gitkeep"

  echo ""
  yellow "Next steps:"
  echo "  1. Complete the generic placeholders in rules/teams/$team/project-context.mdc and jira-standards.mdc"
  echo "  2. Put private values (URLs, IDs, people) in rules/teams/$team/*.local.mdc — they are gitignored"
  echo "  3. Commit the shareable files:  git add rules/teams/$team/ && git commit -m \"feat: add $team team context\""
  echo "  4. Activate globally:           ./setup.sh --team $team"
  echo ""
}

# Se invoca como $(select_team_interactive): el menú va a stderr y solo el equipo elegido a stdout.
select_team_interactive() {
  {
    echo ""
    blue "Available teams:"
  } >&2
  local teams=()
  local i=1
  for d in "$RULES_TEAMS_SRC"/*/; do
    local name
    name="$(basename "$d")"
    [[ "$name" == _template ]] && continue
    if [ -f "$d/.gitkeep" ]; then
      printf "  %d) %s %s\n" "$i" "$name" "(pendiente de configurar)" >&2
    else
      printf "  %d) %s\n" "$i" "$name" >&2
    fi
    teams+=("$name")
    ((i++)) || true
  done
  echo "" >&2
  read -r -p "Select team [1-${#teams[@]}]: " choice
  if ! [[ "$choice" =~ ^[0-9]+$ ]] || [ "$choice" -lt 1 ] || [ "$choice" -gt "${#teams[@]}" ]; then
    red "Invalid selection." >&2
    exit 1
  fi
  echo "${teams[$((choice - 1))]}"
}

# ── Main ──────────────────────────────────────────────────────────────────────
ROLE=""
TEAM=""
CMD=""
INIT_TEAM=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    all)
      CMD="all"
      shift
      ;;
    --role)
      ROLE="$2"
      shift 2
      ;;
    --team)
      TEAM="$2"
      shift 2
      ;;
    --init-team)
      INIT_TEAM="$2"
      shift 2
      ;;
    -h|--help)
      echo ""
      echo "Uso: ./setup.sh [opciones]"
      echo ""
      echo "  (sin argumentos)              base + todos los roles + pregunta equipo"
      echo "  all                           todo sin preguntas (equipo: mobile-core)"
      echo "  --role <em|pm|tech-lead>      instala solo ese rol (+ base + pregunta equipo)"
      echo "  --team <nombre>               instala solo ese equipo (+ base + todos los roles)"
      echo "  --role X --team Y             base + rol X + equipo Y"
      echo "  --init-team <nombre>          crea la carpeta del equipo desde _template/"
      echo ""
      exit 0
      ;;
    *)
      red "Unknown argument: $1"
      echo "Run ./setup.sh --help for usage."
      exit 1
      ;;
  esac
done

# SETUP_SKIP_PULL=1 permite correr setup en CI / tests sin tocar git.
if [ "${SETUP_SKIP_PULL:-}" != "1" ]; then
  update_repo
fi

# --init-team corre independiente, sin instalar nada
if [ -n "$INIT_TEAM" ]; then
  init_team "$INIT_TEAM"
  exit 0
fi

# Base invariable
sync_agents
sync_core_rules
sync_skills

if [ "$CMD" = "all" ]; then
  sync_all_roles
  sync_team "mobile-core"
else
  if [ -n "$ROLE" ]; then
    sync_role "$ROLE"
  else
    sync_all_roles
  fi

  if [ -n "$TEAM" ]; then
    sync_team "$TEAM"
  else
    TEAM="$(select_team_interactive)"
    sync_team "$TEAM"
  fi
fi

echo ""
if [ "${#BLOCKED_DESTS[@]}" -gt 0 ]; then
  red "Some destinations were blocked by existing directories:"
  for dest in "${BLOCKED_DESTS[@]}"; do
    echo "  $dest"
  done
  echo "Move each directory out of the way, then rerun $(setup_rerun_cmd)."
  exit 1
fi
green "Done. cursor-ai-tools rules and skills are now active globally."
