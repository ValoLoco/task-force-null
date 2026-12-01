#!/usr/bin/env python3
"""TFN Gate Resolution CLI - Command approves/denies autonomous gates."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add scripts to path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))


def list_pending_gates(repo: Path) -> list[dict]:
    """List all pending gates from gate-log.jsonl."""
    gate_log = repo / "brain" / "gate-log.jsonl"
    if not gate_log.is_file():
        return []

    gates = []
    with gate_log.open("r", encoding="utf-8") as f:
        for line in f:
            try:
                gate = json.loads(line.strip())
                # Check if resolved
                resolution_file = repo / "brain" / "gate-resolutions" / f"{gate['mission']}_{gate['task']}.json"
                if not resolution_file.is_file():
                    gates.append(gate)
            except Exception:
                pass
    return gates


def resolve_gate(repo: Path, mission: str, task: str, approved: bool, reason: str = "") -> bool:
    """Resolve a gate (approve/deny)."""
    resolution_dir = repo / "brain" / "gate-resolutions"
    resolution_dir.mkdir(parents=True, exist_ok=True)

    resolution_file = resolution_dir / f"{mission}_{task}.json"
    resolution = {
        "mission": mission,
        "task": task,
        "approved": approved,
        "reason": reason,
        "resolved_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "resolved_by": "command",
    }

    resolution_file.write_text(json.dumps(resolution, indent=2), encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="TFN Gate Resolution - Command approves/denies autonomous gates")
    parser.add_argument("--repo-root", default=".", help="Repository root")

    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List pending gates")
    p_list.set_defaults(func=lambda args: list_cmd(args))

    p_resolve = sub.add_parser("resolve", help="Resolve a gate (approve/deny)")
    p_resolve.add_argument("mission", help="Mission slug")
    p_resolve.add_argument("task", help="Task ID")
    p_resolve.add_argument("--approve", action="store_true", help="Approve the gate")
    p_resolve.add_argument("--deny", action="store_true", help="Deny the gate")
    p_resolve.add_argument("--reason", default="", help="Reason for decision")
    p_resolve.set_defaults(func=lambda args: resolve_cmd(args))

    args = parser.parse_args()
    repo = Path(args.repo_root).resolve()

    if args.command == "list":
        return list_cmd(args, repo)
    elif args.command == "resolve":
        return resolve_cmd(args, repo)

    return 0


def list_cmd(args, repo: Path) -> int:
    gates = list_pending_gates(repo)
    if not gates:
        print("No pending gates.")
        return 0

    print("Pending Gates:")
    print("-" * 80)
    for gate in gates:
        print(f"Mission: {gate['mission']}")
        print(f"  Task: {gate['task']} - {gate['task_name']}")
        print(f"  Gate: {gate['gate']}")
        print(f"  Context: {gate['context']}")
        print(f"  Since: {gate['timestamp']}")
        print(f"  Budget: ${gate.get('current_spend', 0):.4f} / ${gate.get('budget_limit', 0):.2f}")
        print()
    return 0


def resolve_cmd(args, repo: Path) -> int:
    if not args.approve and not args.deny:
        print("Error: must specify --approve or --deny")
        return 1
    if args.approve and args.deny:
        print("Error: cannot both approve and deny")
        return 1

    approved = args.approve
    action = "approved" if approved else "denied"

    if resolve_gate(repo, args.mission, args.task, approved, args.reason):
        print(f"✅ Gate {action} for {args.mission}/{args.task}")
        if args.reason:
            print(f"   Reason: {args.reason}")
        return 0
    else:
        print(f"❌ Failed to {action} gate")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())