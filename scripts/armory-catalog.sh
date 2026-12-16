#!/usr/bin/env bash
# Armory Catalog -- Unified index of all vendored skill repositories
# This file serves as the master index for the task force to discover and access skills on-demand.
# The task force NEVER loads all skills at once. They search this catalog, then fetch specific skills.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ARMORY_DIR="${REPO_ROOT}/armory"
CATALOG_FILE="${ARMORY_DIR}/catalog.json"

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
  cat <<EOF
Usage: $0 <command> [args]

Commands:
  init                    Initialize catalog with all vendored repositories
  list                    List all repositories in catalog
  search <query>          Search skills across all repositories
  info <repo-id>          Show detailed info for a repository
  sync [repo-id]          Sync a specific repository (or all if omitted)
  paths <repo-id>         Show local paths for a repository
  status                  Show sync status of all repositories

Repositories indexed:
  ecc                     affaan-m/ECC (72 agents, 328 skills, 99 commands)
  founder-playbook        getagentseal/founder-playbook (14 business book skills)
  astryx                  meta/astryx (Design system, React components)
  modern-web-guidance     GoogleChrome/modern-web-guidance (Web platform guides)
  mattpocock-skills       mattpocock/skills (57 TypeScript/engineering skills)
  artex                   BaaRai/ARTEX (Autonomous penetration testing)
  boring-marketing        boringmarketer/boring-marketing-skills (32 marketing skills)

Examples:
  $0 init
  $0 search "tdd"
  $0 search "penetration testing"
  $0 info artex
  $0 sync founder-playbook
EOF
  exit 1
}

log() { printf "${BLUE}[armory-catalog]${NC} %s\n" "$*" >&2; }
warn() { printf "${YELLOW}[armory-catalog]${NC} %s\n" "$*" >&2; }
ok() { printf "${GREEN}[armory-catalog]${NC} %s\n" "$*" >&2; }

# Repository definitions
declare -A REPO_URL
declare -A REPO_BRANCH
declare -A REPO_LOCAL_DIR
declare -A REPO_DESC
declare -A REPO_SKILLS_DIR
declare -A REPO_SKILL_COUNT

REPO_URL[ecc]="https://github.com/affaan-m/ECC"
REPO_BRANCH[ecc]="main"
REPO_LOCAL_DIR[ecc]="ecc"
REPO_DESC[ecc]="ECC -- 72 agents, 328 skills, 99 commands, hooks, rules"
REPO_SKILLS_DIR[ecc]="skills"
REPO_SKILL_COUNT[ecc]=328

REPO_URL[founder-playbook]="https://github.com/getagentseal/founder-playbook"
REPO_BRANCH[founder-playbook]="main"
REPO_LOCAL_DIR[founder-playbook]="founder-playbook"
REPO_DESC[founder-playbook]="14 proven business books as AI skills (diagnose, 100m-leads, storybrand, obviously-awesome, made-to-stick, blue-ocean-strategy, monetizing-innovation, crossing-the-chasm, four-steps, lean-startup, traction, mom-test, spin-selling, influence)"
REPO_SKILLS_DIR[founder-playbook]="skills"
REPO_SKILL_COUNT[founder-playbook]=14

REPO_URL[astryx]="https://github.com/meta/astryx"
REPO_BRANCH[astryx]="main"
REPO_LOCAL_DIR[astryx]="astryx"
REPO_DESC[astryx]="Meta's design system -- 150+ accessible React components, theming, dark mode, CLI, templates"
REPO_SKILLS_DIR[astryx]="packages/astryx"
REPO_SKILL_COUNT[astryx]=150

REPO_URL[modern-web-guidance]="https://github.com/GoogleChrome/modern-web-guidance"
REPO_BRANCH[modern-web-guidance]="main"
REPO_LOCAL_DIR[modern-web-guidance]="modern-web-guidance"
REPO_DESC[modern-web-guidance]="Token-efficient web platform guides, evals, best practices for AI-assisted web development"
REPO_SKILLS_DIR[modern-web-guidance]="guides"
REPO_SKILL_COUNT[modern-web-guidance]=50

REPO_URL[mattpocock-skills]="https://github.com/mattpocock/skills"
REPO_BRANCH[mattpocock-skills]="main"
REPO_LOCAL_DIR[mattpocock-skills]="mattpocock-skills"
REPO_DESC[mattpocock-skills]="57 TypeScript/engineering skills (TDD, domain-modeling, diagnosing-bugs, codebase-design, grill-me, grill-with-docs, tdd, improve-codebase-architecture, to-issues, to-prd, prototype, setup-pre-commit, migrate-to-shoehorn, git-guardrails)"
REPO_SKILLS_DIR[mattpocock-skills]="skills"
REPO_SKILL_COUNT[mattpocock-skills]=57

REPO_URL[artex]="https://github.com/BaaRai/ARTEX"
REPO_BRANCH[artex]="main"
REPO_LOCAL_DIR[artex]="artex"
REPO_DESC[artex]="AI autonomous penetration testing system -- Go backend, Next.js frontend, PostgreSQL, agentcore SDK"
REPO_SKILLS_DIR[artex]="skills"
REPO_SKILL_COUNT[artex]=25

REPO_URL[boring-marketing]="https://github.com/boringmarketer/boring-marketing-skills"
REPO_BRANCH[boring-marketing]="main"
REPO_LOCAL_DIR[boring-marketing]="boring-marketing"
REPO_DESC[boring-marketing]="32 marketing skills (audience-research, competitive-intel, positioning-angles, direct-response-copy, landing-page, keyword-research, SEO, AI search, google-business-profile, brand-voice, creative, email, ads)"
REPO_SKILLS_DIR[boring-marketing]="skills"
REPO_SKILL_COUNT[boring-marketing]=32

init_catalog() {
  log "Initializing armory catalog..."
  mkdir -p "$ARMORY_DIR"
  
  cat > "$CATALOG_FILE" <<CATEOF
{
  "version": "1.0",
  "updated": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")",
  "repositories": {
    "ecc": {
      "name": "ECC",
      "url": "${REPO_URL[ecc]}",
      "branch": "${REPO_BRANCH[ecc]}",
      "local_dir": "${REPO_LOCAL_DIR[ecc]}",
      "description": "${REPO_DESC[ecc]}",
      "skills_dir": "${REPO_SKILLS_DIR[ecc]}",
      "skill_count": ${REPO_SKILL_COUNT[ecc]},
      "tags": ["agents", "skills", "commands", "hooks", "rules", "general-purpose"],
      "access": "offline",
      "search_tool": "/workspace/ecc/search.sh"
    },
    "founder-playbook": {
      "name": "Founder Playbook",
      "url": "${REPO_URL[founder-playbook]}",
      "branch": "${REPO_BRANCH[founder-playbook]}",
      "local_dir": "${REPO_LOCAL_DIR[founder-playbook]}",
      "description": "${REPO_DESC[founder-playbook]}",
      "skills_dir": "${REPO_SKILLS_DIR[founder-playbook]}",
      "skill_count": ${REPO_SKILL_COUNT[founder-playbook]},
      "tags": ["business", "strategy", "founder", "books", "diagnose"],
      "access": "offline",
      "search_tool": "find armory/founder-playbook/skills -name 'SKILL.md' -exec grep -l {} \\;"
    },
    "astryx": {
      "name": "Astryx Design System",
      "url": "${REPO_URL[astryx]}",
      "branch": "${REPO_BRANCH[astryx]}",
      "local_dir": "${REPO_LOCAL_DIR[astryx]}",
      "description": "${REPO_DESC[astryx]}",
      "skills_dir": "${REPO_SKILLS_DIR[astryx]}",
      "skill_count": ${REPO_SKILL_COUNT[astryx]},
      "tags": ["design-system", "react", "components", "ui", "theming", "meta"],
      "access": "offline",
      "search_tool": "find armory/astryx -name '*.tsx' -o -name '*.md' | xargs grep -l"
    },
    "modern-web-guidance": {
      "name": "Modern Web Guidance",
      "url": "${REPO_URL[modern-web-guidance]}",
      "branch": "${REPO_BRANCH[modern-web-guidance]}",
      "local_dir": "${REPO_LOCAL_DIR[modern-web-guidance]}",
      "description": "${REPO_DESC[modern-web-guidance]}",
      "skills_dir": "${REPO_SKILLS_DIR[modern-web-guidance]}",
      "skill_count": ${REPO_SKILL_COUNT[modern-web-guidance]},
      "tags": ["web", "platform", "guides", "evals", "chrome", "best-practices"],
      "access": "offline",
      "search_tool": "find armory/modern-web-guidance/guides -name '*.md' | xargs grep -l"
    },
    "mattpocock-skills": {
      "name": "Matt Pocock Skills",
      "url": "${REPO_URL[mattpocock-skills]}",
      "branch": "${REPO_BRANCH[mattpocock-skills]}",
      "local_dir": "${REPO_LOCAL_DIR[mattpocock-skills]}",
      "description": "${REPO_DESC[mattpocock-skills]}",
      "skills_dir": "${REPO_SKILLS_DIR[mattpocock-skills]}",
      "skill_count": ${REPO_SKILL_COUNT[mattpocock-skills]},
      "tags": ["typescript", "engineering", "tdd", "domain-modeling", "debugging", "architecture"],
      "access": "offline",
      "search_tool": "find armory/mattpocock-skills/skills -name 'SKILL.md' -exec grep -l {} \\;"
    },
    "artex": {
      "name": "ARTEX Penetration Testing",
      "url": "${REPO_URL[artex]}",
      "branch": "${REPO_BRANCH[artex]}",
      "local_dir": "${REPO_LOCAL_DIR[artex]}",
      "description": "${REPO_DESC[artex]}",
      "skills_dir": "${REPO_SKILLS_DIR[artex]}",
      "skill_count": ${REPO_SKILL_COUNT[artex]},
      "tags": ["security", "penetration-testing", "autonomous", "red-team", "go", "bug-bounty"],
      "access": "offline",
      "search_tool": "find armory/artex -name '*.md' -o -name '*.go' | xargs grep -l"
    },
    "boring-marketing": {
      "name": "Boring Marketing Skills",
      "url": "${REPO_URL[boring-marketing]}",
      "branch": "${REPO_BRANCH[boring-marketing]}",
      "local_dir": "${REPO_LOCAL_DIR[boring-marketing]}",
      "description": "${REPO_DESC[boring-marketing]}",
      "skills_dir": "${REPO_SKILLS_DIR[boring-marketing]}",
      "skill_count": ${REPO_SKILL_COUNT[boring-marketing]},
      "tags": ["marketing", "seo", "copywriting", "positioning", "ads", "email", "local-business"],
      "access": "offline",
      "search_tool": "find armory/boring-marketing/skills -name 'SKILL.md' -exec grep -l {} \\;"
    }
  }
}
CATEOF
  
  ok "Catalog initialized at $CATALOG_FILE"
  log "Total repositories: 7"
  log "Total skills indexed: $(echo $((${REPO_SKILL_COUNT[ecc]} + ${REPO_SKILL_COUNT[founder-playbook]} + ${REPO_SKILL_COUNT[astryx]} + ${REPO_SKILL_COUNT[modern-web-guidance]} + ${REPO_SKILL_COUNT[mattpocock-skills]} + ${REPO_SKILL_COUNT[artex]} + ${REPO_SKILL_COUNT[boring-marketing]})))"
}

list_repos() {
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }
  
  echo "Armory Repositories:"
  echo "===================="
  jq -r '.repositories | to_entries[] | "\(.key)\t\(.value.name)\t\(.value.skill_count)\t\(.value.tags | join(", "))"' "$CATALOG_FILE" | \
    column -t -s $'\t' -N "ID,NAME,SKILLS,TAGS"
}

search_skills() {
  local query="${1:-}"
  [[ -n "$query" ]] || { warn "Search query required"; exit 1; }
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }
  
  log "Searching for: $query"
  
  # Search in catalog tags and descriptions
  jq -r --arg q "$query" '
    .repositories | to_entries[] | 
    select(
      (.value.description | test($q; "i")) or
      (.value.tags[]? | test($q; "i")) or
      (.value.name | test($q; "i"))
    ) | "\(.key)\t\(.value.name)\t\(.value.description)\t\(.value.tags | join(", "))"
  ' "$CATALOG_FILE" | column -t -s $'\t' -N "ID,NAME,DESCRIPTION,TAGS"
  
  # Also search local skill files if repositories are synced
  for repo in ecc founder-playbook astryx modern-web-guidance mattpocock-skills artex boring-marketing; do
    local skills_dir="${ARMORY_DIR}/${REPO_LOCAL_DIR[$repo]}/${REPO_SKILLS_DIR[$repo]}"
    if [[ -d "$skills_dir" ]]; then
      log "Searching local $repo skills..."
      local hits=0
      while IFS= read -r -d '' file; do
        [[ "$hits" -ge 10 ]] && break
        if grep -qi "$query" "$file" 2>/dev/null; then
          echo "  [$repo] $file"
          hits=$((hits + 1))
        fi
      done < <(find "$skills_dir" -type f \( -name "*.md" -o -name "SKILL.md" -o -name "*.tsx" -o -name "*.go" \) -print0 2>/dev/null)
    fi
  done
}

repo_info() {
  local repo_id="${1:-}"
  [[ -n "$repo_id" ]] || { warn "Repository ID required"; exit 1; }
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }
  
  jq -r --arg id "$repo_id" '.repositories[$id] // empty | "\(.name)\nURL: \(.url)\nBranch: \(.branch)\nLocal: \(.local_dir)\nSkills Dir: \(.skills_dir)\nSkill Count: \(.skill_count)\nTags: \(.tags | join(", "))\nAccess: \(.access)\nSearch: \(.search_tool)\nDescription: \(.description)"' "$CATALOG_FILE"
}

sync_repo() {
  local repo_id="${1:-}"
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }
  
  if [[ -n "$repo_id" ]]; then
    sync_single "$repo_id"
  else
    for repo in ecc founder-playbook astryx modern-web-guidance mattpocock-skills artex boring-marketing; do
      sync_single "$repo"
    done
  fi
}

sync_single() {
  local repo_id="$1"
  local url
  url=$(jq -r --arg id "$repo_id" '.repositories[$id].url' "$CATALOG_FILE")
  local branch
  branch=$(jq -r --arg id "$repo_id" '.repositories[$id].branch' "$CATALOG_FILE")
  local local_dir
  local_dir=$(jq -r --arg id "$repo_id" '.repositories[$id].local_dir' "$CATALOG_FILE")
  
  [[ "$url" != "null" ]] || { warn "Unknown repository: $repo_id"; return 1; }
  
  local dest="${ARMORY_DIR}/${local_dir}"
  log "Syncing $repo_id from $url (branch: $branch) to $dest..."
  
  if [[ -d "$dest/.git" ]]; then
    (cd "$dest" && git fetch origin && git checkout "$branch" && git pull origin "$branch")
  elif [[ -d "$dest" ]] && [[ -n "$(ls -A "$dest" 2>/dev/null)" ]]; then
    warn "Directory $dest already exists (no .git); skipping clone for $repo_id"
    return 0
  else
    git clone --depth 1 --branch "$branch" "$url" "$dest"
  fi
  
  ok "Synced $repo_id"
}

show_paths() {
  local repo_id="${1:-}"
  [[ -n "$repo_id" ]] || { warn "Repository ID required"; exit 1; }
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }

  local local_dir
  local_dir=$(jq -r --arg id "$repo_id" '.repositories[$id].local_dir' "$CATALOG_FILE")
  local skills_dir
  skills_dir=$(jq -r --arg id "$repo_id" '.repositories[$id].skills_dir' "$CATALOG_FILE")

  local base="${ARMORY_DIR}/${local_dir}"
  local skills="${base}/${skills_dir}"

  echo "Repository: $repo_id"
  echo "Base path:  $base"
  echo "Skills dir: $skills"
  echo ""
  echo "Contents:"
  [[ -d "$skills" ]] && find "$skills" -maxdepth 2 -type f | head -30 || echo "  (not synced yet)"
}

show_status() {
  [[ -f "$CATALOG_FILE" ]] || { warn "Catalog not found. Run: $0 init"; exit 1; }

  local total_skills=0
  local total_repos=0
  local synced_repos=0

  echo "Armory Catalog Status"
  echo "====================="
  echo ""

  for repo in ecc founder-playbook astryx modern-web-guidance mattpocock-skills artex boring-marketing; do
    local local_dir
    local_dir=$(jq -r --arg id "$repo" '.repositories[$id].local_dir' "$CATALOG_FILE")
    local skill_count
    skill_count=$(jq -r --arg id "$repo" '.repositories[$id].skill_count' "$CATALOG_FILE")
    local dest="${ARMORY_DIR}/${local_dir}"

    total_repos=$((total_repos + 1))
    total_skills=$((total_skills + skill_count))

    if [[ -d "$dest/.git" ]]; then
      synced_repos=$((synced_repos + 1))
      echo "  [SYNCED]  $repo  ($skill_count skills)  -> $dest"
    else
      echo "  [NOT SYNCED]  $repo  ($skill_count skills)  -> $dest (not yet cloned)"
    fi
  done

  echo ""
  echo "Summary: $synced_repos/$total_repos synced, $total_skills total skills"
}

main() {
  local cmd="${1:-}"
  [[ -n "$cmd" ]] || usage
  shift

  case "$cmd" in
    init) init_catalog ;;
    list) list_repos ;;
    search) search_skills "$@" ;;
    info) repo_info "$@" ;;
    sync) sync_repo "$@" ;;
    paths) show_paths "$@" ;;
    status) show_status ;;
    *) warn "Unknown command: $cmd"; usage ;;
  esac
}

main "$@"