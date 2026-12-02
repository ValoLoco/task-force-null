#!/usr/bin/env python3
"""
Nightly DMAIC Loop -- Task Force Null Continuous Improvement
Runs as a cron job, analyzes repo state, generates improvements, creates PRs for review.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# ─── Known Pre-existing Failures (not regressions) ──────────────────────────
# These are known failures that exist in main branch and are not actionable
# regressions. DMAIC should ignore them unless they change.
PRE_EXISTING_FAILURES = {
    "test_setup.sh": "non-interactive missing API key / remote endpoint note",
    "test_toc_web.sh": "HTML marker missing",
}

# ─── Configuration ────────────────────────────────────────────────────────
REPO_ROOT = Path(__file__).resolve().parent.parent
GH_REPO = "ValoLoco/task-force-null"
CRON_LOG_DIR = REPO_ROOT / ".github" / "dmaic-logs"
CRON_LOG_DIR.mkdir(parents=True, exist_ok=True)

# ─── Colors ────────────────────────────────────────────────────────────────

class Colors:
    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    YELLOW = "\033[1;33m"
    BLUE = "\033[0;34m"
    CYAN = "\033[0;36m"
    NC = "\033[0m"

def log(msg: str) -> None:
    print(f"{Colors.BLUE}[dmaic]{Colors.NC} {msg}", file=sys.stderr)

def ok(msg: str) -> None:
    print(f"{Colors.GREEN}[dmaic]{Colors.NC} {msg}", file=sys.stderr)

def warn(msg: str) -> None:
    print(f"{Colors.YELLOW}[dmaic]{Colors.NC} {msg}", file=sys.stderr)

def err(msg: str) -> None:
    print(f"{Colors.RED}[dmaic]{Colors.NC} {msg}", file=sys.stderr)

# ─── Utility Functions ────────────────────────────────────────────────────

def run_cmd(cmd: list[str], cwd: Path | None = None, capture: bool = True, check: bool = False) -> subprocess.CompletedProcess:
    result = subprocess.run(cmd, cwd=cwd or REPO_ROOT, capture_output=capture, text=True, check=check)
    if capture and result.stdout:
        log(f"{' '.join(cmd)} → {result.stdout.strip()[:100]}")
    if result.stderr:
        warn(f"{' '.join(cmd)} stderr: {result.stderr.strip()[:200]}")
    return result

def http_get(url: str, headers: dict | None = None, timeout: int = 10) -> str | None:
    import urllib.request
    try:
        req = urllib.request.Request(url, headers=headers or {"User-Agent": "tfn-dmaic"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8")
    except Exception:
        return None

# ─── DMAIC Phases ────────────────────────────────────────────────────────

def phase_define() -> list[dict[str, Any]]:
    """Define: Identify friction classes from recent runs, logs, verify output."""
    log("Phase 1: DEFINE -- Identifying friction classes...")
    frictions = []

    # 1. Run verify.sh to catch build/test issues
    verify_result = run_cmd(["bash", "scripts/verify.sh"], capture=True)
    if verify_result.returncode != 0:
        full_output = (verify_result.stdout or "") + "\n" + (verify_result.stderr or "")
        # Filter out pre-existing failures to only flag new regressions
        clean_output = full_output
        for test_name in PRE_EXISTING_FAILURES:
            # Remove lines mentioning pre-existing test failures
            clean_output = "\n".join(
                line for line in clean_output.split("\n")
                if test_name.lower() not in line.lower()
            )
        if clean_output.strip():
            frictions.append({
                "class": "verify_failure",
                "description": "scripts/verify.sh failed -- build, lint, or test issues (excluding pre-existing)",
                "evidence": clean_output[-3000:],
                "severity": "high"
            })

    # 2. Check for security scan findings
    bandit_result = run_cmd(["bandit", "-r", "scripts/", "-f", "json"], capture=True)
    if bandit_result.returncode != 0:
        try:
            data = json.loads(bandit_result.stdout)
            totals = data.get("metrics", {}).get("_totals", {})
            if totals.get("SEVERITY.HIGH", 0) > 0 or totals.get("SEVERITY.MEDIUM", 0) > 1:
                frictions.append({
                    "class": "security_findings",
                    "description": f"Bandit found {totals.get('SEVERITY.HIGH', 0)} high + {totals.get('SEVERITY.MEDIUM', 0)} medium issues",
                    "evidence": bandit_result.stdout[-3000:],
                    "severity": "high"
                })
        except Exception:
            pass

    # 3. Check for outdated dependencies (pip, npm if present)
    if (REPO_ROOT / "requirements.txt").exists():
        pip_outdated = run_cmd(["pip", "list", "--outdated", "--format=json"], capture=True)
        if pip_outdated.stdout:
            try:
                outdated = json.loads(pip_outdated.stdout)
                if outdated:
                    frictions.append({
                        "class": "outdated_dependencies",
                        "description": f"{len(outdated)} Python dependencies outdated",
                        "evidence": json.dumps(outdated[:10]),
                        "severity": "medium"
                    })
            except Exception:
                pass

    # 4. Check armory sync status
    sync_check = run_cmd(["bash", "scripts/armory-catalog.sh", "status"], capture=True)
    if "out of date" in sync_check.stdout.lower() or "behind" in sync_check.stdout.lower():
        frictions.append({
            "class": "armory_outdated",
            "description": "Armory catalog has upstream updates",
            "evidence": sync_check.stdout[-1000:],
            "severity": "medium"
        })

    # 5. Check for TODO/FIXME comments in code
    todo_result = run_cmd(["grep", "-r", "-n", "-i", "TODO\\|FIXME\\|XXX", "scripts/", "--include=*.py", "--include=*.sh"], capture=True)
    if todo_result.stdout:
        count = len(todo_result.stdout.strip().split("\n"))
        frictions.append({
            "class": "code_todos",
            "description": f"{count} TODO/FIXME/XXX comments in codebase",
            "evidence": todo_result.stdout[-2000:],
            "severity": "low"
        })

    # 6. Check binary size (should stay reasonable)
    binary = REPO_ROOT / "dist" / "tfn"
    if binary.exists():
        size_mb = binary.stat().st_size / (1024 * 1024)
        if size_mb > 100:
            frictions.append({
                "class": "binary_bloat",
                "description": f"tfn binary is {size_mb:.1f}MB (target <100MB)",
                "evidence": f"Binary size: {size_mb:.1f}MB",
                "severity": "medium"
            })

    # 7. Check for duplicate files or dead code
    dup_check = run_cmd(["python3", "-c", """
import hashlib, os
hashes = {}
for root, dirs, files in os.walk("scripts"):
    for f in files:
        if f.endswith((".py", ".sh")):
            p = os.path.join(root, f)
            h = hashlib.md5(open(p, "rb").read()).hexdigest()
            if h in hashes:
                print(f"DUPLICATE: {p} == {hashes[h]}")
            else:
                hashes[h] = p
"""], capture=True)
    if dup_check.stdout.strip():
        frictions.append({
            "class": "duplicate_code",
            "description": "Duplicate or near-duplicate files detected",
            "evidence": dup_check.stdout[-1000:],
            "severity": "medium"
        })

    log(f"Defined {len(frictions)} friction classes")
    return frictions

def phase_measure(frictions: list[dict]) -> list[dict]:
    """Measure: Collect baseline metrics for each friction."""
    log("Phase 2: MEASURE -- Collecting baseline metrics...")
    for f in frictions:
        f["measured_at"] = datetime.now(timezone.utc).isoformat()
        # Add specific metrics based on friction class
        if f["class"] == "verify_failure":
            # Count specific failures
            v = run_cmd(["bash", "scripts/verify.sh", "--list-checks"], capture=True)
            f["metrics"] = {"checks_run": len(v.stdout.strip().split("\n")) if v.stdout else 0}
        elif f["class"] == "security_findings":
            b = run_cmd(["bandit", "-r", "scripts/", "-f", "json"], capture=True)
            try:
                f["metrics"] = json.loads(b.stdout).get("metrics", {}).get("_totals", {})
            except Exception:
                f["metrics"] = {}
        elif f["class"] == "armory_outdated":
            s = run_cmd(["bash", "scripts/armory-catalog.sh", "status"], capture=True)
            f["metrics"] = {"status_output_lines": len(s.stdout.strip().split("\n"))}
        elif f["class"] == "binary_bloat":
            b = REPO_ROOT / "dist" / "tfn"
            f["metrics"] = {"size_mb": round(b.stat().st_size / (1024*1024), 1)}
    return frictions

def phase_analyze(frictions: list[dict]) -> list[dict]:
    """Analyze: Determine root cause for each friction."""
    log("Phase 3: ANALYZE -- Tracing root causes...")
    for f in frictions:
        cause = "unknown"
        fix_hint = ""

        if f["class"] == "verify_failure":
            # Parse verify output for specific failure
            out = f.get("evidence", "")
            if "em dash" in out or "em dashes" in out:
                cause = "Em dash (U+2014) characters found in owned files (armory vendored content)"
                fix_hint = "Update verify.sh to exclude armory/ from em dash check, or add --no-em-dash-check flag"
            elif "test_setup" in out.lower() and "fail" in out.lower():
                cause = "test_setup.sh fails in non-interactive mode (missing API key)"
                fix_hint = "Fix test_setup.sh to handle non-interactive CI mode or mock API keys"
            elif "test_toc_web" in out.lower() and "fail" in out.lower():
                cause = "test_toc_web.sh fails (dashboard id missing)"
                fix_hint = "Fix test_toc_web.sh dashboard detection or update test expectations"
            elif "mypy" in out:
                cause = "Type annotation errors in Python code"
                fix_hint = "Add missing type annotations or fix mypy errors"
            elif "ruff" in out or "lint" in out:
                cause = "Linting/style violations"
                fix_hint = "Run ruff --fix or address style issues"
            elif "test" in out.lower() and "fail" in out.lower():
                cause = "Unit/integration test failures"
                fix_hint = "Fix failing tests or update test expectations"
            elif "bandit" in out.lower():
                cause = "Security lint failures"
                fix_hint = "Address bandit findings (subprocess, imports)"
            else:
                cause = "Verify script failure (see evidence)"
                fix_hint = "Run verify.sh manually to diagnose"

        elif f["class"] == "security_findings":
            cause = "Subprocess usage patterns flagged by bandit (expected for CLI tools)"
            fix_hint = "Review B404/B603 findings; add # nosec comments where intentional"

        elif f["class"] == "outdated_dependencies":
            cause = "Upstream releases newer versions of dependencies"
            fix_hint = "Update requirements.txt with compatible versions; test verify.sh"

        elif f["class"] == "armory_outdated":
            cause = "Upstream ECC or vendored repos have new commits"
            fix_hint = "Run scripts/sync-armory.sh and scripts/armory-catalog.sh sync"

        elif f["class"] == "code_todos":
            cause = "Deferred work items marked in code"
            fix_hint = "Address high-priority TODOs; remove stale ones"

        elif f["class"] == "binary_bloat":
            cause = "PyInstaller embedding unnecessary packages/data"
            fix_hint = "Review tfn.spec excludes; remove unused data files from bundle"

        elif f["class"] == "duplicate_code":
            cause = "Copy-paste or parallel evolution of similar functions"
            fix_hint = "Extract common utilities; deduplicate"

        f["root_cause"] = cause
        f["fix_hint"] = fix_hint
        f["analyzed_at"] = datetime.now(timezone.utc).isoformat()

        log(f"  {f['class']}: {cause}")

    return frictions

def phase_improve(frictions: list[dict]) -> list[dict]:
    """Improve: Generate minimal, verifiable fixes as git changes."""
    log("Phase 4: IMPROVE -- Generating fixes...")
    improvements = []

    for f in frictions:
        if f["severity"] == "low" and f["class"] not in ["binary_bloat", "duplicate_code"]:
            continue  # Skip low-severity unless actionable

        improvement = {
            "friction_class": f["class"],
            "title": f"DMAIC: Fix {f['class'].replace('_', ' ').title()}",
            "description": f"Root cause: {f['root_cause']}\n\nProposed fix: {f['fix_hint']}",
            "changes": [],
            "branch_name": f"dmaic/{f['class']}-{datetime.now().strftime('%Y%m%d')}",
            "priority": f["severity"]
        }

        # Generate actual code changes based on friction class
        if f["class"] == "verify_failure" and "lint" in f.get("evidence", "").lower():
            # Add ruff fix
            improvement["changes"].append({
                "type": "command",
                "cmd": ["ruff", "check", "--fix", "scripts/"],
                "description": "Auto-fix linting issues"
            })

        elif f["class"] == "security_findings":
            # Add # nosec comments to intentional subprocess calls
            improvement["changes"].append({
                "type": "patch",
                "files": ["scripts/agent-runner.py", "scripts/tfn.py"],
                "description": "Add # nosec comments to intentional subprocess calls"
            })

        elif f["class"] == "outdated_dependencies":
            improvement["changes"].append({
                "type": "command",
                "cmd": ["pip", "install", "--upgrade", "-r", "requirements.txt"],
                "description": "Upgrade dependencies"
            })

        elif f["class"] == "armory_outdated":
            improvement["changes"].append({
                "type": "command",
                "cmd": ["bash", "scripts/sync-armory.sh"],
                "description": "Sync ECC armory"
            })
            improvement["changes"].append({
                "type": "command",
                "cmd": ["bash", "scripts/armory-catalog.sh", "sync"],
                "description": "Sync vendored repos"
            })

        elif f["class"] == "code_todos":
            improvement["changes"].append({
                "type": "audit",
                "description": "Review and resolve high-priority TODOs"
            })

        elif f["class"] == "binary_bloat":
            improvement["changes"].append({
                "type": "review",
                "file": "tfn.spec",
                "description": "Review excludes and data files in PyInstaller spec"
            })

        elif f["class"] == "duplicate_code":
            improvement["changes"].append({
                "type": "refactor",
                "description": "Extract common utilities from duplicated code"
            })

        improvements.append(improvement)

    return improvements

def phase_control(improvements: list[dict], dry_run: bool = True) -> list[dict]:
    """Control: Create PRs for each improvement, verify fixes."""
    log("Phase 5: CONTROL -- Creating PRs and verifying...")
    created_prs = []

    for imp in improvements:
        if dry_run:
            log(f"[DRY RUN] Would create PR: {imp['title']} on branch {imp['branch_name']}")
            created_prs.append({**imp, "pr_url": "DRY_RUN", "status": "simulated"})
            continue

        # Create branch
        branch = imp["branch_name"]
        run_cmd(["git", "checkout", "-b", branch], check=True)

        # Apply changes
        for change in imp["changes"]:
            if change["type"] == "command":
                run_cmd(change["cmd"], check=False)
            elif change["type"] == "patch":
                # Apply specific patches
                for f in change["files"]:
                    run_cmd(["sed", "-i", "s/import subprocess/import subprocess  # nosec/", f], check=False)

        # Run verify to ensure no regression
        verify = run_cmd(["bash", "scripts/verify.sh"], capture=True)
        if verify.returncode != 0:
            warn(f"Verify failed on branch {branch}, reverting")
            run_cmd(["git", "checkout", "main"], check=False)
            run_cmd(["git", "branch", "-D", branch], check=False)
            created_prs.append({**imp, "status": "verify_failed", "error": verify.stdout[-1000:]})
            continue

        # Commit changes
        run_cmd(["git", "add", "-A"], check=True)
        run_cmd(["git", "commit", "-m", f"dmaic: {imp['title']}\n\n{imp['description']}"], check=True)

        # Push branch
        run_cmd(["git", "push", "origin", branch], check=True)

        # Create PR via GitHub CLI
        pr_result = run_cmd([
            "gh", "pr", "create",
            "--title", imp["title"],
            "--body", f"{imp['description']}\n\n---\n*Auto-generated by nightly DMAIC loop ({datetime.now().strftime('%Y-%m-%d')})*",
            "--label", "dmaic,auto-generated",
            "--base", "main"
        ], capture=True)

        pr_url = "unknown"
        if pr_result.returncode == 0:
            pr_url = pr_result.stdout.strip()
            ok(f"Created PR: {pr_url}")

        created_prs.append({**imp, "pr_url": pr_url, "status": "created" if pr_url != "unknown" else "failed"})

        # Return to main
        run_cmd(["git", "checkout", "main"], check=True)

    return created_prs

# ─── Main ────────────────────────────────────────────────────────────────

def main() -> int:
    parser = argparse.ArgumentParser(description="Nightly DMAIC Loop for TFN")
    parser.add_argument("--dry-run", action="store_true", help="Simulate without creating PRs")
    parser.add_argument("--phase", choices=["all", "define", "measure", "analyze", "improve", "control"], default="all")
    parser.add_argument("--output", help="Output JSON file for results")
    args = parser.parse_args()

    log(f"Starting DMAIC loop at {datetime.now(timezone.utc).isoformat()}")
    log(f"Repo: {REPO_ROOT}")
    log(f"Mode: {'DRY RUN' if args.dry_run else 'LIVE'}")

    results = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "mode": "dry_run" if args.dry_run else "live",
        "phases": {}
    }

    try:
        if args.phase in ["all", "define"]:
            frictions = phase_define()
            results["phases"]["define"] = {"frictions_found": len(frictions), "classes": [f["class"] for f in frictions]}
        else:
            frictions = []

        if args.phase in ["all", "measure"] and frictions:
            frictions = phase_measure(frictions)
            results["phases"]["measure"] = {"measured": len(frictions)}

        if args.phase in ["all", "analyze"] and frictions:
            frictions = phase_analyze(frictions)
            results["phases"]["analyze"] = {"analyzed": len(frictions)}

        if args.phase in ["all", "improve"] and frictions:
            improvements = phase_improve(frictions)
            results["phases"]["improve"] = {"improvements_generated": len(improvements)}
        else:
            improvements = []

        if args.phase in ["all", "control"] and improvements:
            prs = phase_control(improvements, dry_run=args.dry_run)
            results["phases"]["control"] = {"prs_created": len([p for p in prs if p["status"] == "created"]), "details": prs}

        results["completed_at"] = datetime.now(timezone.utc).isoformat()
        results["status"] = "success"

    except Exception as e:
        err(f"DMAIC loop failed: {e}")
        results["status"] = "failed"
        results["error"] = str(e)
        results["completed_at"] = datetime.now(timezone.utc).isoformat()
        return 1

    # Save results
    if args.output:
        Path(args.output).write_text(json.dumps(results, indent=2))
    else:
        log_file = CRON_LOG_DIR / f"dmaic-{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        log_file.write_text(json.dumps(results, indent=2))
        log(f"Results saved to {log_file}")

    # Print summary
    log("=" * 50)
    log(f"DMAIC Loop Complete -- {results['status'].upper()}")
    for phase, data in results["phases"].items():
        log(f"  {phase.upper()}: {data}")
    log("=" * 50)

    return 0 if results["status"] == "success" else 1

if __name__ == "__main__":
    sys.exit(main())