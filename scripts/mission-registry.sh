#!/usr/bin/env bash
# Task Force Null Mission Registry CLI
# List, search, and install pre-built missions from the registry

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REGISTRY_FILE="${REPO_ROOT}/armory/mission-registry.json"
MISSIONS_DIR="${REPO_ROOT}/missions"
TEMPLATE_DIR="${MISSIONS_DIR}/_template"

usage() {
  cat <<EOF
Usage: $0 <command> [args]

Commands:
  list                    List all available missions in the registry
  search <query>          Search missions by name, description, or tags
  show <mission-id>       Show detailed info for a mission
  install <mission-id>    Install a mission from the registry
  categories              List all mission categories

Options:
  --mission-slug SLUG     Custom slug for installed mission (default: mission-id)
  --objective TEXT        Custom objective (default: registry objective)
  --dry-run               Print actions without executing
  -h, --help              Show this help

Examples:
  $0 list
  $0 search api
  $0 show api-integration-mvp
  $0 install api-integration-mvp
  $0 install security-audit --mission-slug my-security-audit
EOF
  exit 1
}

log() { printf '[mission-registry] %s\n' "$*" >&2; }

run_cmd() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    log "[dry-run] would run: $*"
  else
    log "run: $*"
    "$@"
  fi
}

check_jq() {
  if ! command -v jq >/dev/null 2>&1; then
    log "error: jq is required but not installed"
    exit 1
  fi
}

check_registry() {
  if [[ ! -f "$REGISTRY_FILE" ]]; then
    log "error: registry not found at $REGISTRY_FILE"
    exit 1
  fi
}

cmd_list() {
  check_jq
  check_registry
  jq -r '.missions[] | "\(.id)\t\(.name)\t\(.category)\t\(.description)"' "$REGISTRY_FILE" | \
    column -t -s $'\t' -N "ID,NAME,CATEGORY,DESCRIPTION"
}

cmd_categories() {
  check_jq
  check_registry
  jq -r '.missions[].category' "$REGISTRY_FILE" | sort -u
}

cmd_search() {
  local query="${1:-}"
  [[ -n "$query" ]] || { log "error: search query required"; exit 1; }
  check_jq
  check_registry
  jq -r --arg q "$query" '
    .missions[] |
    select(
      (.id | test($q; "i")) or
      (.name | test($q; "i")) or
      (.description | test($q; "i")) or
      (.tags[]? | test($q; "i"))
    ) |
    "\(.id)\t\(.name)\t\(.category)\t\(.description)"
  ' "$REGISTRY_FILE" | column -t -s $'\t' -N "ID,NAME,CATEGORY,DESCRIPTION"
}

cmd_show() {
  local mission_id="${1:-}"
  [[ -n "$mission_id" ]] || { log "error: mission-id required"; exit 1; }
  check_jq
  check_registry
  local mission
  mission=$(jq -r --arg id "$mission_id" '.missions[] | select(.id == $id)' "$REGISTRY_FILE")
  [[ -n "$mission" && "$mission" != "null" ]] || { log "error: mission not found: $mission_id"; exit 1; }
  echo "$mission" | jq '.'
}

cmd_install() {
  local mission_id="${1:-}"
  [[ -n "$mission_id" ]] || { log "error: mission-id required"; exit 1; }
  check_jq
  check_registry

  local mission
  mission=$(jq -r --arg id "$mission_id" '.missions[] | select(.id == $id)' "$REGISTRY_FILE")
  [[ -n "$mission" && "$mission" != "null" ]] || { log "error: mission not found: $mission_id"; exit 1; }

  local slug="${MISSION_SLUG:-$mission_id}"
  local objective
  objective=$(echo "$mission" | jq -r '.objective')
  local success_criteria
  success_criteria=$(echo "$mission" | jq -r '.success_criteria | map("- [ ] " + .) | join("\n")')
  local left_limits
  left_limits=$(echo "$mission" | jq -r '.left_limits | map("- " + .) | join("\n")')
  local right_limits
  right_limits=$(echo "$mission" | jq -r '.right_limits | map("- " + .) | join("\n")')
  local notes
  notes=$(echo "$mission" | jq -r '.notes // ""')

  if [[ ! "$slug" =~ ^[a-z0-9][a-z0-9_-]*$ ]]; then
    log "error: slug must match ^[a-z0-9][a-z0-9_-]*$"
    exit 1
  fi

  local dest="${MISSIONS_DIR}/${slug}"
  if [[ -e "$dest" ]]; then
    log "error: mission already exists: $dest"
    exit 1
  fi

  if [[ ! -d "$TEMPLATE_DIR" ]]; then
    log "error: missing template: $TEMPLATE_DIR"
    exit 1
  fi

  log "Installing mission: $mission_id -> $slug"

  run_cmd mkdir -p "$dest"

  # Copy template files
  for f in mission.md intel.md board.md; do
    run_cmd cp "${TEMPLATE_DIR}/${f}" "${dest}/"
  done

  # Generate mission.md from registry data
  run_cmd awk -v slug="$slug" -v objective="$objective" \
    -v success_criteria="$success_criteria" \
    -v left_limits="$left_limits" \
    -v right_limits="$right_limits" \
    -v notes="$notes" '
    BEGIN {
      slug_old = "<slug>"
      obj_old = "One sentence end state."
      sc_old = "- [ ] Criterion 1 (verifiable)\n- [ ] Criterion 2"
      ll_old = "-"
      rl_old = "-"
    }
    {
      sub(/\r$/, "")
      line = $0
      # Replace slug
      while (1) {
        i = index(line, slug_old)
        if (i == 0) break
        line = substr(line, 1, i - 1) "`" slug "`" substr(line, i + length(slug_old))
      }
      # Replace objective
      i = index(line, obj_old)
      if (i > 0) {
        line = substr(line, 1, i - 1) objective substr(line, i + length(obj_old))
      }
      print line
    }
    END {
      # Replace success criteria, left/right limits in the full file
      # We handle this by post-processing the whole file
    }
  ' "${dest}/mission.md" > "${dest}/mission.md.tmp"
  run_cmd mv "${dest}/mission.md.tmp" "${dest}/mission.md"

  # Now do a full rewrite of mission.md with all sections
  local name
  name=$(echo "$mission" | jq -r '.name')
  local category
  category=$(echo "$mission" | jq -r '.category')
  local pace_deps
  pace_deps=$(echo "$mission" | jq -r '.pace_dependencies | map("- " + .) | join("\n")')
  local required_skills
  required_skills=$(echo "$mission" | jq -r '.required_skills | map("- " + .) | join("\n")')
  local estimated_hours
  estimated_hours=$(echo "$mission" | jq -r '.estimated_hours')
  local tags
  tags=$(echo "$mission" | jq -r '.tags | join(", ")')

  cat > "${dest}/mission.md" <<MISSION_EOF
# Commander's Intent

**Mission slug:** \`$slug\`  
**Objective:** $objective  
**Category:** $category  
**Estimated hours:** $estimated_hours  
**Tags:** $tags

## Success Criteria

$success_criteria

## PACE Dependencies

$pace_deps

## Required Skills

$required_skills

## Left Limits (must do)

$left_limits

## Right Limits (must not)

$right_limits

## Notes

$notes

Link to human owner or external ticket if applicable.
MISSION_EOF

  # Create squad.env
  cat > "${dest}/squad.env" <<EOF
MISSION_SLUG=${slug}
REPO_ROOT=${REPO_ROOT}
MODEL_TIER_DEFAULT=standard
MODEL_TIER_RECON=$(echo "$mission" | jq -r '.model_routing_hints.recon // "light"')
MODEL_TIER_BUILDER=$(echo "$mission" | jq -r '.model_routing_hints.builder // "standard"')
MODEL_TIER_COMMAND=$(echo "$mission" | jq -r '.model_routing_hints.medic_qa // "heavy"')
AUTONOMOUS_MODE=false
ACTIVE=1
EOF

  # Create intel.md with registry metadata
  cat > "${dest}/intel.md" <<INTEL_EOF
# Intelligence Package

**Mission:** $name ($slug)
**Category:** $category
**Source:** Mission Registry ($mission_id)
**Installed:** $(date -u +"%Y-%m-%dT%H:%M:%SZ")

## Registry Metadata

- **Original ID:** $mission_id
- **Estimated Hours:** $estimated_hours
- **Tags:** $tags
- **PACE Dependencies:** $(echo "$mission" | jq -r '.pace_dependencies | join(", ")')
- **Required Skills:** $(echo "$mission" | jq -r '.required_skills | join(", ")')

## Model Routing Hints

- **Recon:** $(echo "$mission" | jq -r '.model_routing_hints.recon // "light"')
- **Builder:** $(echo "$mission" | jq -r '.model_routing_hints.builder // "standard"')
- **Medic QA:** $(echo "$mission" | jq -r '.model_routing_hints.medic_qa // "heavy"')

## Open Questions

- [ ] Confirm scope with human owner
- [ ] Validate PACE dependencies available
- [ ] Confirm skill availability in armory/ecc

## Risks

- Registry missions are templates — adapt to project context
- Estimated hours are guidelines; actual may vary
- Required skills may need ECC lookup if not in local armory

## References

- Mission Registry: armory/mission-registry.json
- ECC Armory: armory/ecc/
INTEL_EOF

  # Deactivate other missions (single active)
  while IFS= read -r envfile; do
    [[ "$envfile" == "${dest}/squad.env" ]] && continue
    awk '
      {
        sub(/\r$/, "")
        if ($0 ~ /^ACTIVE=1[[:space:]]*$/) print "ACTIVE=0"
        else print
      }
    ' "$envfile" >"${envfile}.tmp"
    run_cmd mv "${envfile}.tmp" "$envfile"
  done < <(find "${MISSIONS_DIR}" -mindepth 2 -maxdepth 2 -name 'squad.env' 2>/dev/null)

  # Sync armory and detect models unless skipped
  if [[ "${SKIP_SYNC_ARMORY:-0}" != "1" ]]; then
    run_cmd "${REPO_ROOT}/scripts/sync-armory.sh" --allow-offline || log "note: sync-armory failed unexpectedly"
  fi

  if [[ "${SKIP_DETECT_MODELS:-0}" != "1" ]]; then
    run_cmd env MISSION_SLUG="${slug}" "${REPO_ROOT}/scripts/detect-models.sh" --slug "${slug}" || log "note: detect-models.sh skipped or failed (offline OK)"
  fi

  log "Mission installed: ${slug}"
  log "Mission dir: ${dest}"
  log "Run: MISSION_SLUG=${slug} ${REPO_ROOT}/scripts/start.sh"
}

main() {
  local cmd="${1:-}"
  [[ -n "$cmd" ]] || usage

  MISSION_SLUG=""
  OBJECTIVE=""
  DRY_RUN=0
  SKIP_SYNC_ARMORY=0
  SKIP_DETECT_MODELS=0

  shift
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --mission-slug) MISSION_SLUG="$2"; shift 2 ;;
      --objective) OBJECTIVE="$2"; shift 2 ;;
      --dry-run) DRY_RUN=1; shift ;;
      --skip-sync-armory) SKIP_SYNC_ARMORY=1; shift ;;
      --skip-detect-models) SKIP_DETECT_MODELS=1; shift ;;
      -h|--help) usage ;;
      *) break ;;
    esac
  done

  export SKIP_SYNC_ARMORY SKIP_DETECT_MODELS

  case "$cmd" in
    list) cmd_list ;;
    categories) cmd_categories ;;
    search) cmd_search "$@" ;;
    show) cmd_show "$@" ;;
    install) cmd_install "$@" ;;
    *) log "error: unknown command: $cmd"; usage ;;
  esac
}

main "$@"