#!/usr/bin/env python3
"""Skill Genome / Auto-Promotion Engine for Task Force Null.

Automates the Rule-of-Two: when Medic QA logs a fix pattern twice across missions,
auto-generates a playbook draft under brain/playbooks/ with title, friction signature,
fix, and confidence score. Command reviews/approves via TOC.

Exports skill genome as a Pi package for other TFN instances.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Add scripts to path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import toc_mission  # noqa: E402

AAR_LOG = Path("brain/aar-log.md")
PLAYBOOKS_DIR = Path("brain/playbooks")
GENOME_FILE = Path("brain/skill-genome.json")
PLAYBOOK_TEMPLATE = PLAYBOOKS_DIR / "_template.md"


def load_genome() -> dict[str, Any]:
    """Load the skill genome from disk."""
    if GENOME_FILE.is_file():
        try:
            return json.loads(GENOME_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {
        "version": "1.0",
        "patterns": {},  # friction_signature -> {count, fixes, missions, confidence, promoted}
        "playbooks": {},  # pattern_hash -> playbook metadata
        "last_scan": None,
    }


def save_genome(genome: dict[str, Any]) -> None:
    """Save the skill genome to disk."""
    genome["last_scan"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    PLAYBOOKS_DIR.mkdir(parents=True, exist_ok=True)
    GENOME_FILE.write_text(json.dumps(genome, indent=2) + "\n", encoding="utf-8")


def normalize_friction(friction: str) -> str:
    """Normalize friction text to a signature for pattern matching."""
    # Remove mission-specific details, keep the core issue
    text = friction.lower()
    # Remove URLs, paths, specific names
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"/\S+", "", text)
    text = re.sub(r"\b[a-z0-9]{8,}\b", "", text)  # hashes/ids
    text = re.sub(r"\b\d+\.\d+\.\d+\.\d+\b", "", text)  # IPs
    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def friction_signature(friction: str, fix: str) -> str:
    """Generate a signature for a friction-fix pair based on friction class."""
    fclass = extract_friction_class(friction)
    # Use friction class as the base for signature - more stable
    combined = f"{fclass.lower()}"
    return hashlib.sha256(combined.encode()).hexdigest()[:16]


def friction_class_signature(friction: str) -> str:
    """Generate a signature based solely on friction class for grouping."""
    fclass = extract_friction_class(friction)
    combined = f"{fclass.lower()}"
    return hashlib.sha256(combined.encode()).hexdigest()[:16]


def extract_friction_class(friction: str) -> str:
    """Extract a human-readable friction class from friction text."""
    # Common friction class patterns
    patterns = [
        (r"rate.?limit", "Rate Limiting"),
        (r"false positive", "False Positives"),
        (r"validation", "Input Validation"),
        (r"auth|credential", "Authentication"),
        (r"waf|firewall", "WAF/Firewall"),
        (r"timeout|slow", "Performance/Timeout"),
        (r"dns|resolution", "DNS Resolution"),
        (r"graphql|introspection", "GraphQL"),
        (r"spa|single.page", "SPA Testing"),
        (r"pre.scan|validation", "Pre-scan Validation"),
        (r"discovery|enumeration", "Discovery/Enumeration"),
    ]
    friction_lower = friction.lower()
    for pattern, class_name in patterns:
        if re.search(pattern, friction_lower):
            return class_name
    # Fallback: first 50 chars
    return friction[:50].strip() + ("..." if len(friction) > 50 else "")


def scan_aars_for_patterns(repo: Path) -> dict[str, Any]:
    """Scan AAR log for recurring friction-fix patterns."""
    aar_path = repo / AAR_LOG
    if not aar_path.is_file():
        return {"patterns_found": 0, "new_patterns": 0}

    entries = toc_mission.parse_aar_entries(aar_path)
    patterns: dict[str, dict[str, Any]] = {}

    for entry in entries:
        friction = entry.get("friction", "")
        fix = entry.get("fix", "")
        mission = ""
        # Extract mission from head
        head = entry.get("head", "")
        m = re.search(r"mission:([^\s]+)", head)
        if m:
            mission = m.group(1)

        if not friction or not fix:
            continue

        sig = friction_signature(friction, fix)
        fclass = extract_friction_class(friction)

        if sig not in patterns:
            patterns[sig] = {
                "signature": sig,
                "friction_class": fclass,
                "friction_sample": friction[:200],
                "fix_sample": fix[:200],
                "count": 0,
                "missions": set(),
                "entries": [],
            }

        patterns[sig]["count"] += 1
        patterns[sig]["missions"].add(mission)
        patterns[sig]["entries"].append({
            "mission": mission,
            "friction": friction,
            "fix": fix,
            "head": head,
        })

    # Convert sets to lists for JSON
    for p in patterns.values():
        p["missions"] = list(p["missions"])

    return {
        "patterns_found": len(patterns),
        "patterns": patterns,
    }


def check_rule_of_two(genome: dict[str, Any], patterns: dict[str, Any]) -> list[dict[str, Any]]:
    """Check which patterns meet the Rule-of-Two (count >= 2)."""
    candidates = []
    for sig, pattern in patterns.get("patterns", {}).items():
        existing = genome.get("patterns", {}).get(sig, {})
        total_count = existing.get("count", 0) + pattern["count"]
        if total_count >= 2 and not existing.get("promoted", False):
            candidates.append({
                "signature": sig,
                "friction_class": pattern["friction_class"],
                "total_count": total_count,
                "missions": list(set(existing.get("missions", []) + pattern["missions"])),
                "friction_sample": pattern["friction_sample"],
                "fix_sample": pattern["fix_sample"],
                "confidence": min(0.9, 0.5 + (total_count - 2) * 0.1),
            })
    return candidates


def generate_playbook_draft(candidate: dict[str, Any]) -> str:
    """Generate a playbook draft from a Rule-of-Two candidate."""
    sig = candidate["signature"]
    fclass = candidate["friction_class"]
    friction = candidate["friction_sample"]
    fix = candidate["fix_sample"]
    missions = ", ".join(candidate["missions"])
    confidence = candidate["confidence"]

    # Create a clean title from friction class
    title = f"{fclass} Handling"
    slug = f"{fclass.lower().replace(' ', '-').replace('/', '-')}-handling"

    template = f"""# {title}

**Status:** Draft (Rule-of-Two candidate)  
**Confidence:** {confidence:.0%}  
**Pattern ID:** `{sig}`  
**Observed in missions:** {missions}  
**Occurrences:** {candidate['total_count']}  
**Generated:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}

## Friction Class

{fclass}

### Representative Friction

{friction}

## Standard Fix

{fix}

## Application Guidelines

1. **When to apply**: This playbook applies when encountering {fclass.lower()} during missions.
2. **Detection**: Look for patterns matching the friction sample above.
3. **Resolution**: Apply the standard fix, adapting to mission-specific context.
4. **Verification**: Confirm fix resolves the friction without introducing regressions.

## Context

This playbook was auto-generated by the Skill Genome engine after observing the same fix for the same friction class across {candidate['total_count']} independent AAR entries (Rule-of-Two satisfied).

### Source Missions

{chr(10).join(f"- {m}" for m in candidate['missions'])}

## Command Review

- [ ] Review friction class and fix accuracy
- [ ] Confirm generalizability across missions
- [ ] Approve promotion to `brain/playbooks/{slug}.md`
- [ ] Update genome with promotion record

---

*Auto-generated by TFN Skill Genome Engine. Do not edit directly; update the source AARs instead.*
"""
    return template


def promote_playbook(repo: Path, candidate: dict[str, Any], approved: bool = True) -> Path | None:
    """Promote a playbook draft to brain/playbooks/."""
    if not approved:
        return None

    fclass = candidate["friction_class"]
    slug = f"{fclass.lower().replace(' ', '-').replace('/', '-')}-handling"
    playbook_path = repo / PLAYBOOKS_DIR / f"{slug}.md"

    # Check if already exists - if so, update it instead of creating duplicate
    if playbook_path.is_file():
        existing = playbook_path.read_text(encoding="utf-8")
        version_note = f"\n\n---\n\n## Update {datetime.now(timezone.utc).strftime('%Y-%m-%d')}\n\nRe-promoted after additional Rule-of-Two confirmation (occurrence #{candidate['total_count']}).\n"
        # Avoid duplicate update entries
        if f"occurrence #{candidate['total_count']}" not in existing:
            playbook_path.write_text(existing + version_note, encoding="utf-8")
    else:
        draft = generate_playbook_draft(candidate)
        # Mark as approved
        draft = draft.replace("**Status:** Draft (Rule-of-Two candidate)", "**Status:** Active")
        playbook_path.write_text(draft, encoding="utf-8")

    return playbook_path


def update_genome_with_promotion(genome: dict[str, Any], candidate: dict[str, Any], playbook_path: Path) -> None:
    """Update genome with promotion record."""
    sig = candidate["signature"]
    fclass = candidate["friction_class"]
    # Use a stable playbook key based on friction class
    playbook_key = f"{fclass.lower().replace(' ', '-').replace('/', '-')}-handling"
    
    if "patterns" not in genome:
        genome["patterns"] = {}
    if sig not in genome["patterns"]:
        genome["patterns"][sig] = {}
    genome["patterns"][sig].update({
        "promoted": True,
        "promoted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "playbook_path": str(playbook_path.relative_to(Path.cwd())),
        "promotion_count": candidate["total_count"],
    })
    if "playbooks" not in genome:
        genome["playbooks"] = {}
    # Use stable playbook key to avoid duplicates
    genome["playbooks"][playbook_key] = {
        "title": candidate["friction_class"] + " Handling",
        "path": str(playbook_path.relative_to(Path.cwd())),
        "promoted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "confidence": candidate["confidence"],
        "pattern_signature": sig,
    }


def export_pi_package(genome: dict[str, Any], output_dir: Path) -> Path:
    """Export skill genome as a Pi package."""
    output_dir.mkdir(parents=True, exist_ok=True)

    # Create package structure
    pkg_dir = output_dir / "tfn-skill-genome"
    (pkg_dir / "extensions").mkdir(parents=True, exist_ok=True)
    (pkg_dir / "skills").mkdir(parents=True, exist_ok=True)
    (pkg_dir / "prompts").mkdir(parents=True, exist_ok=True)

    # package.json
    package_json = {
        "name": "@buenatura/tfn-skill-genome",
        "version": "1.0.0",
        "description": "Task Force Null Skill Genome - promoted playbooks as Pi package",
        "keywords": ["pi-package", "task-force-null", "playbooks"],
        "pi": {
            "skills": ["./skills"],
            "prompts": ["./prompts"]
        }
    }
    (pkg_dir / "package.json").write_text(json.dumps(package_json, indent=2), encoding="utf-8")

    # Copy promoted playbooks as skills
    for sig, playbook in genome.get("playbooks", {}).items():
        playbook_path = Path(playbook["path"])
        if playbook_path.is_file():
            skill_dir = pkg_dir / "skills" / sig
            skill_dir.mkdir(parents=True, exist_ok=True)
            # Copy as skill markdown
            target = skill_dir / f"{sig}.md"
            target.write_text(playbook_path.read_text(encoding="utf-8"), encoding="utf-8")

    # Create a summary prompt
    summary = f"""# TFN Skill Genome Summary

This package contains {len(genome.get('playbooks', {}))} promoted playbooks from the Task Force Null skill genome.

## Playbooks

{chr(10).join(f"- **{p['title']}** (`{p['path']}`) -- confidence: {p['confidence']:.0%}" for p in genome.get('playbooks', {}).values())}

## Usage

Install in Pi: `pi install npm:@buenatura/tfn-skill-genome`

The playbooks will be available as skills for any TFN squad.
"""
    (pkg_dir / "prompts" / "skill-genome-summary.md").write_text(summary, encoding="utf-8")

    # Create tarball
    import tarfile
    tarball = output_dir / "tfn-skill-genome.tgz"
    with tarfile.open(tarball, "w:gz") as tar:
        tar.add(pkg_dir, arcname="tfn-skill-genome")

    return tarball


def cmd_scan(args: argparse.Namespace) -> int:
    """Scan AARs for patterns."""
    repo = Path(args.repo_root).resolve()
    genome = load_genome()
    scan_result = scan_aars_for_patterns(repo)

    print(f"Patterns found: {scan_result['patterns_found']}")

    candidates = check_rule_of_two(genome, scan_result)
    if candidates:
        print(f"\nRule-of-Two candidates ({len(candidates)}):")
        for c in candidates:
            print(f"  - {c['friction_class']} (sig: {c['signature']}) -- count: {c['total_count']}, missions: {', '.join(c['missions'])}, confidence: {c['confidence']:.0%}")
    else:
        print("No Rule-of-Two candidates found.")

    # Update genome with new pattern data
    for sig, pattern in scan_result.get("patterns", {}).items():
        if sig not in genome.get("patterns", {}):
            genome["patterns"][sig] = {
                "signature": sig,
                "friction_class": pattern["friction_class"],
                "count": 0,
                "missions": [],
                "promoted": False,
            }
        genome["patterns"][sig]["count"] += pattern["count"]
        genome["patterns"][sig]["missions"] = list(set(
            genome["patterns"][sig].get("missions", []) + pattern["missions"]
        ))

    save_genome(genome)
    return 0


def cmd_promote(args: argparse.Namespace) -> int:
    """Promote a Rule-of-Two candidate to a playbook."""
    repo = Path(args.repo_root).resolve()
    genome = load_genome()
    scan_result = scan_aars_for_patterns(repo)
    candidates = check_rule_of_two(genome, scan_result)

    if not candidates:
        print("No Rule-of-Two candidates to promote.")
        return 0

    if args.all:
        for c in candidates:
            playbook_path = promote_playbook(repo, c, approved=True)
            if playbook_path:
                print(f"Promoted: {c['friction_class']} -> {playbook_path}")
                update_genome_with_promotion(genome, c, playbook_path)
        save_genome(genome)
        return 0

    # Interactive selection
    print("Rule-of-Two candidates:")
    for i, c in enumerate(candidates):
        print(f"  {i+1}. {c['friction_class']} (sig: {c['signature']}) -- count: {c['total_count']}, confidence: {c['confidence']:.0%}")

    try:
        choice = input("\nSelect candidate to promote (number, or 'all'): ").strip()
        if choice.lower() == "all":
            for c in candidates:
                playbook_path = promote_playbook(repo, c, approved=True)
                if playbook_path:
                    print(f"Promoted: {c['friction_class']} -> {playbook_path}")
                    update_genome_with_promotion(genome, c, playbook_path)
        else:
            idx = int(choice) - 1
            if 0 <= idx < len(candidates):
                c = candidates[idx]
                playbook_path = promote_playbook(repo, c, approved=True)
                if playbook_path:
                    print(f"Promoted: {c['friction_class']} -> {playbook_path}")
                    update_genome_with_promotion(genome, c, playbook_path)
            else:
                print("Invalid selection.")
                return 1
    except (ValueError, EOFError):
        print("Cancelled.")
        return 1

    save_genome(genome)
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    """Export skill genome as Pi package."""
    repo = Path(args.repo_root).resolve()
    genome = load_genome()
    output_dir = Path(args.output).resolve()

    tarball = export_pi_package(genome, output_dir)
    print(f"Exported Pi package to: {tarball}")
    print(f"Contains {len(genome.get('playbooks', {}))} promoted playbooks")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    """Show skill genome status."""
    repo = Path(args.repo_root).resolve()
    genome = load_genome()

    print("=== TFN Skill Genome Status ===")
    print(f"Last scan: {genome.get('last_scan', 'never')}")
    print(f"Total patterns tracked: {len(genome.get('patterns', {}))}")
    print(f"Promoted playbooks: {len(genome.get('playbooks', {}))}")

    if genome.get("patterns"):
        print("\nPatterns:")
        for sig, p in genome["patterns"].items():
            status = "✓ PROMOTED" if p.get("promoted") else f"  count: {p.get('count', 0)}"
            print(f"  {sig} -- {p.get('friction_class', 'unknown')} -- {status}")
            if p.get("missions"):
                print(f"    missions: {', '.join(p['missions'])}")

    if genome.get("playbooks"):
        print("\nPlaybooks:")
        for sig, p in genome["playbooks"].items():
            print(f"  {p['title']} ({p['path']}) -- confidence: {p['confidence']:.0%}")

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="TFN Skill Genome / Auto-Promotion Engine")
    parser.add_argument("--repo-root", default=".", help="Repository root path")

    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="Scan AARs for recurring patterns")
    p_scan.set_defaults(func=cmd_scan)

    p_promote = sub.add_parser("promote", help="Promote Rule-of-Two candidates to playbooks")
    p_promote.add_argument("--all", action="store_true", help="Promote all candidates")
    p_promote.set_defaults(func=cmd_promote)

    p_export = sub.add_parser("export", help="Export skill genome as Pi package")
    p_export.add_argument("--output", default="./dist", help="Output directory")
    p_export.set_defaults(func=cmd_export)

    p_status = sub.add_parser("status", help="Show skill genome status")
    p_status.set_defaults(func=cmd_status)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())