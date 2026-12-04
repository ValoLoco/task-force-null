#!/usr/bin/env python3
"""Generate pi-package/tfn-squad/skills from profiles/. Canonical role text is profiles/."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ROLES = ("command", "lead", "recon", "builder", "medic-qa", "comms")


def _field(body: str, label: str) -> str:
    needle = f"**{label}:**"
    for line in body.splitlines():
        if line.startswith(needle):
            return line[len(needle) :].strip()
    return ""


def render_skill(role: str, profile_text: str) -> str:
    mandate = _field(profile_text, "One-Line Mandate")
    role_line = _field(profile_text, "Role")
    description = mandate or role_line or f"Task Force Null {role} operator"
    # YAML double-quoted so colons in the description stay valid.
    escaped = description.replace("\\", "\\\\").replace('"', '\\"')
    return (
        "---\n"
        f"name: tfn-{role}\n"
        f'description: "{escaped}"\n'
        "version: 1.0.0\n"
        "---\n\n"
        f"{profile_text.rstrip()}\n"
    )


def iter_skills() -> list[tuple[Path, str]]:
    out: list[tuple[Path, str]] = []
    for role in ROLES:
        profile = REPO_ROOT / "profiles" / f"{role}.md"
        if not profile.is_file():
            raise FileNotFoundError(f"missing profile: {profile}")
        dest = REPO_ROOT / "pi-package" / "tfn-squad" / "skills" / f"tfn-{role}.md"
        out.append((dest, render_skill(role, profile.read_text(encoding="utf-8"))))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if generated skills do not match the committed files",
    )
    args = parser.parse_args()
    skills = iter_skills()
    mismatches: list[str] = []
    for dest, content in skills:
        current = dest.read_text(encoding="utf-8") if dest.is_file() else None
        if current != content:
            mismatches.append(str(dest.relative_to(REPO_ROOT)))
            if not args.check:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(content, encoding="utf-8")
    if args.check:
        if mismatches:
            print("skills out of date; run scripts/generate-tfn-skills.py:", file=sys.stderr)
            for path in mismatches:
                print(f"  {path}", file=sys.stderr)
            return 1
        print(f"  {len(skills)} generated skills match profiles/")
        return 0
    if mismatches:
        print("updated: " + ", ".join(mismatches))
    else:
        print(f"{len(skills)} skills already match profiles/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
