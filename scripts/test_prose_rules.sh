#!/usr/bin/env bash
# Cheap prose-rule checks from the 2026-12-04 poteto audit (inventory + enforce).
# These catch mechanically enforceable doctrine so the matching prose can shrink later.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

FAILURES=0

pass() {
  echo "PASS: $*"
}

fail() {
  echo "FAIL: $*" >&2
  FAILURES=$((FAILURES + 1))
}

check_standing_citations() {
  python3 - "$REPO_ROOT" <<'PY'
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
known_roots = (
    "brain/",
    "scripts/",
    "profiles/",
    "missions/",
    "docs/",
    "harnesses/",
    "armory/",
    "packages/",
    "pi-package/",
    "editors/",
    "toc-gpui/",
    "systemd/",
    "sandbox/",
    ".github/",
)
bare_ok = {"AGENTS.md", "LICENSE", "README.md", "VERSION"}
sources = ["AGENTS.md", "brain/doctrine.md", "brain/toc-config.md"]
missing = []
checked = 0
for src in sources:
    text = (root / src).read_text(encoding="utf-8")
    for raw in re.findall(r"`([^`\n]+)`", text):
        raw_s = raw.strip()
        # Cite commands may include flags (`./scripts/toc.sh --web`); check the path token only.
        path = raw_s.split()[0] if raw_s else raw_s
        if path.startswith("./"):
            path = path[2:]
        if not path or "<" in path or "*" in path or path.startswith("--"):
            continue
        if path not in bare_ok and not path.startswith(known_roots):
            continue
        checked += 1
        candidate = root / path
        if path.endswith("/"):
            if not candidate.is_dir():
                missing.append(f"{src}: {raw}")
        elif not candidate.exists():
            missing.append(f"{src}: {raw}")
if missing:
    print("root-relative paths cited in standing doctrine do not exist:", file=sys.stderr)
    for item in missing:
        print(f"  {item}", file=sys.stderr)
    sys.exit(1)
print(f"  checked {checked} root-relative citations")
sys.exit(0)
PY
}

check_profiles_domain_agnostic() {
  python3 - "$REPO_ROOT" <<'PY'
import sys
from pathlib import Path

root = Path(sys.argv[1])
allowed = {"_template", "example-mission", "setup-mission"}
missions_dir = root / "missions"
slugs = sorted(
    p.name.lower()
    for p in missions_dir.iterdir()
    if p.is_dir() and p.name not in allowed
)
hits = []
for path in sorted((root / "profiles").glob("*.md")):
    text = path.read_text(encoding="utf-8").lower()
    found = [slug for slug in slugs if slug in text]
    if found:
        hits.append(f"{path.relative_to(root)}: {', '.join(found)}")
if hits:
    print("profiles must stay domain-agnostic; mission slugs found:", file=sys.stderr)
    for item in hits:
        print(f"  {item}", file=sys.stderr)
    sys.exit(1)
print(f"  scanned {len(list((root / 'profiles').glob('*.md')))} profiles against {len(slugs)} mission slugs")
sys.exit(0)
PY
}

check_mission_template_kit() {
  local base="${REPO_ROOT}/missions/_template"
  local f
  for f in mission.md board.md intel.md squad.env.example; do
    if [[ ! -s "${base}/${f}" ]]; then
      echo "missing or empty missions/_template/${f}" >&2
      return 1
    fi
  done
  grep -q "^# Commander's Intent" "${base}/mission.md" || {
    echo "missions/_template/mission.md missing Commander's Intent heading" >&2
    return 1
  }
  grep -q '| Dependency |' "${base}/mission.md" || {
    echo "missions/_template/mission.md missing PACE table header" >&2
    return 1
  }
  grep -q '| ID | Task | Owner | Status |' "${base}/board.md" || {
    echo "missions/_template/board.md missing status table header" >&2
    return 1
  }
  grep -q '| ID | Finding | Source | Confidence |' "${base}/intel.md" || {
    echo "missions/_template/intel.md missing findings table header" >&2
    return 1
  }
  return 0
}

check_toc_config_keys() {
  local cfg="${REPO_ROOT}/brain/toc-config.md"
  local key
  for key in DELEGATE_BLOCKERS DELEGATE_EXTERNAL AUTONOMOUS_MODE MIN_AARS_FOR_DELEGATION MIN_COMPLETED_MISSIONS_FOR_DELEGATION; do
    local count
    count="$(grep -cE "^${key}=" "$cfg" || true)"
    if [[ "$count" -ne 1 ]]; then
      echo "brain/toc-config.md must declare ${key}= exactly once (found ${count})" >&2
      return 1
    fi
  done
  grep -qE '^DELEGATE_BLOCKERS=(true|false)$' "$cfg" || {
    echo "DELEGATE_BLOCKERS must be true or false" >&2
    return 1
  }
  grep -qE '^DELEGATE_EXTERNAL=(true|false)$' "$cfg" || {
    echo "DELEGATE_EXTERNAL must be true or false" >&2
    return 1
  }
  grep -qE '^AUTONOMOUS_MODE=(true|false)$' "$cfg" || {
    echo "AUTONOMOUS_MODE must be true or false" >&2
    return 1
  }
  grep -qE '^MIN_AARS_FOR_DELEGATION=[0-9]+$' "$cfg" || {
    echo "MIN_AARS_FOR_DELEGATION must be an integer" >&2
    return 1
  }
  grep -qE '^MIN_COMPLETED_MISSIONS_FOR_DELEGATION=[0-9]+$' "$cfg" || {
    echo "MIN_COMPLETED_MISSIONS_FOR_DELEGATION must be an integer" >&2
    return 1
  }
  return 0
}

check_skills_mirror_profiles() {
  local role skill name
  local names=(command lead recon builder medic-qa comms)
  for role in "${names[@]}"; do
    if [[ ! -f "${REPO_ROOT}/profiles/${role}.md" ]]; then
      echo "missing profile: profiles/${role}.md" >&2
      return 1
    fi
    skill="${REPO_ROOT}/pi-package/tfn-squad/skills/tfn-${role}.md"
    if [[ ! -f "$skill" ]]; then
      echo "missing skill mirror: pi-package/tfn-squad/skills/tfn-${role}.md" >&2
      return 1
    fi
    name="$(grep -E '^name:[[:space:]]*tfn-'"${role}"'$' "$skill" || true)"
    if [[ -z "$name" ]]; then
      echo "skill ${skill} missing frontmatter name: tfn-${role}" >&2
      return 1
    fi
  done
  return 0
}


check_skills_generated() {
  python3 "${REPO_ROOT}/scripts/generate-tfn-skills.py" --check
}

echo "test_prose_rules: repo=${REPO_ROOT}"

check_standing_citations && pass "standing doctrine citations exist" || fail "standing doctrine citations exist"
check_profiles_domain_agnostic && pass "profiles are domain-agnostic" || fail "profiles are domain-agnostic"
check_mission_template_kit && pass "mission template kit is complete" || fail "mission template kit is complete"
check_toc_config_keys && pass "toc-config required keys" || fail "toc-config required keys"
check_skills_mirror_profiles && pass "pi-package skills mirror six profiles" || fail "pi-package skills mirror six profiles"
check_skills_generated && pass "generated skills match profiles" || fail "generated skills match profiles"

if [[ "$FAILURES" -gt 0 ]]; then
  echo "test_prose_rules: ${FAILURES} check(s) failed" >&2
  exit 1
fi

echo "test_prose_rules: all checks passed"
exit 0
