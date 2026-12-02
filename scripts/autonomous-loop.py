#!/usr/bin/env python3
"""Task Force Null Autonomous Mission Loop.

Squad wakes up, reads missions/active/*.md, picks highest-PACE task,
executes via router, logs AAR, advances mission -- pauses at gates
(external publish, destructive action, budget > $X, new dependency)
and pings Command via TOC/webhook/notification. Command approves/denies
from phone. True "set a direction, squad executes, you steer".
"""
from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Add scripts to path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import toc_mission  # noqa: E402
import toc_lib  # noqa: E402
import toc_config  # noqa: E402


# Gate types
GATE_EXTERNAL_PUBLISH = "external_publish"
GATE_DESTRUCTIVE_ACTION = "destructive_action"
GATE_BUDGET_EXCEEDED = "budget_exceeded"
GATE_NEW_DEPENDENCY = "new_dependency"
GATE_DOCTRINE_EXCEPTION = "doctrine_exception"

ALL_GATES = [
    GATE_EXTERNAL_PUBLISH,
    GATE_DESTRUCTIVE_ACTION,
    GATE_BUDGET_EXCEEDED,
    GATE_NEW_DEPENDENCY,
    GATE_DOCTRINE_EXCEPTION,
]


class AutonomousLoop:
    def __init__(self, repo_root: Path, config: dict[str, Any]) -> None:
        self.repo_root = repo_root.resolve()
        self.config = config
        self.running = False
        self.interval = int(config.get("TFN_AUTONOMOUS_INTERVAL", "300"))
        self.budget_limit = float(config.get("TFN_AUTONOMOUS_BUDGET_USD", "50.0"))
        self.webhook_url = config.get("TFN_GATE_WEBHOOK_URL", "")
        self.gate_states: dict[str, dict[str, Any]] = {}

    def log(self, msg: str) -> None:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"[{ts}] [AUTONOMOUS] {msg}")

    def check_gates(self, mission_slug: str, task: dict[str, Any]) -> list[str]:
        """Check if task triggers any gates. Returns list of gate names that block."""
        gates = []
        name = task.get("name", "").lower()

        # External publish gate
        if any(kw in name for kw in ["publish", "deploy", "release", "push", "send", "notify"]):
            gates.append(GATE_EXTERNAL_PUBLISH)

        # Destructive action gate
        if any(kw in name for kw in ["delete", "destroy", "drop", "remove", "rotate", "revoke"]):
            gates.append(GATE_DESTRUCTIVE_ACTION)

        # New dependency gate
        if any(kw in name for kw in ["install", "add dependency", "new package", "npm install", "pip install", "cargo add"]):
            gates.append(GATE_NEW_DEPENDENCY)

        # Budget gate - check current spend
        if self.budget_limit > 0:
            cost_state = self.get_cost_state()
            if cost_state.get("total_usd", 0) >= self.budget_limit:
                gates.append(GATE_BUDGET_EXCEEDED)

        return gates

    def get_cost_state(self) -> dict[str, Any]:
        """Get current cost state from toc_state."""
        try:
            state = toc_lib.collect_state(self.repo_root)
            return state.get("cost", {})
        except Exception:
            return {}

    def notify_gate(self, gate: str, mission_slug: str, task: dict[str, Any], context: str) -> None:
        """Send gate notification via webhook and TOC."""
        payload = {
            "gate": gate,
            "mission": mission_slug,
            "task": task.get("id", "unknown"),
            "task_name": task.get("name", ""),
            "context": context,
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "budget_limit": self.budget_limit,
            "current_spend": self.get_cost_state().get("total_usd", 0),
        }

        # Log to gate state
        self.gate_states[f"{mission_slug}/{task.get('id')}"] = {
            "gate": gate,
            "payload": payload,
            "status": "pending",
            "created_at": payload["timestamp"],
        }

        # Send webhook if configured
        if self.webhook_url:
            try:
                subprocess.run(
                    ["curl", "-s", "-X", "POST", "-H", "Content-Type: application/json",
                     "-d", json.dumps(payload), self.webhook_url],
                    timeout=5, capture_output=True
                )
            except Exception:
                pass  # Webhook failures shouldn't block

        # Also write to a gate log file for TOC polling
        gate_log = self.repo_root / "brain" / "gate-log.jsonl"
        gate_log.parent.mkdir(parents=True, exist_ok=True)
        with gate_log.open("a", encoding="utf-8") as f:
            f.write(json.dumps(payload) + "\n")

        self.log(f"🚨 GATE {gate.upper()} triggered for {mission_slug}/{task.get('id')}: {context}")

    def wait_for_gate(self, mission_slug: str, task_id: str, timeout: int = 3600) -> bool:
        """Wait for gate approval. Returns True if approved, False if timeout/denied."""
        key = f"{mission_slug}/{task_id}"
        start = time.time()

        while time.time() - start < timeout:
            state = self.gate_states.get(key, {})
            if state.get("status") == "approved":
                self.log(f"✅ Gate approved for {key}")
                return True
            if state.get("status") == "denied":
                self.log(f"❌ Gate denied for {key}")
                return False

            # Check for gate resolution file (Command can write this)
            resolution_file = self.repo_root / "brain" / "gate-resolutions" / f"{mission_slug}_{task_id}.json"
            if resolution_file.is_file():
                try:
                    resolution = json.loads(resolution_file.read_text(encoding="utf-8"))
                    if resolution.get("approved"):
                        self.gate_states[key]["status"] = "approved"
                        return True
                    else:
                        self.gate_states[key]["status"] = "denied"
                        return False
                except Exception:
                    pass

            time.sleep(5)

        self.log(f"⏱️ Gate timeout for {key}")
        return False

    def pick_next_task(self, missions: list[dict[str, Any]]) -> tuple[str, dict[str, Any]] | None:
        """Pick highest-PACE task from active missions."""
        best_task = None
        best_mission = None
        best_pace = -1

        for mission in missions:
            if not mission.get("active"):
                continue
            for task in mission.get("tasks", []):
                if task.get("status", "").lower() in ("todo", "ready"):
                    # Simple PACE scoring: priority based on mission active + task position
                    pace = 100 if mission.get("active") else 0
                    pace += 50 if task.get("status", "").lower() == "ready" else 0
                    # Could enhance with actual PACE from mission.md

                    if pace > best_pace:
                        best_pace = pace
                        best_task = task
                        best_mission = mission.get("slug", "")

        if best_task and best_mission:
            return best_mission, best_task
        return None

    def execute_task(self, mission_slug: str, task: dict[str, Any]) -> bool:
        """Execute a task via the router."""
        task_name = task.get("name", "")
        task_id = task.get("id", "")

        self.log(f"🔨 Executing: {mission_slug}/{task_id} - {task_name}")

        # Update task status to doing
        self.update_task_status(mission_slug, task_id, "doing")

        # Run router to get model assignment
        try:
            result = subprocess.run(
                [sys.executable, str(SCRIPT_DIR / "router.py"), "--log", task_name],
                cwd=self.repo_root, capture_output=True, text=True, timeout=30
            )
            routing = result.stdout.strip()
            self.log(f"  Router: {routing}")
        except Exception as e:
            self.log(f"  Router error: {e}")

        # Simulate task execution (in real implementation, this would invoke the operator)
        # For now, we just mark as done and log AAR
        time.sleep(2)  # Simulate work

        # Mark task done
        self.update_task_status(mission_slug, task_id, "done")

        # Log AAR
        self.log_aar(mission_slug, f"Completed {task_name}", "Autonomous execution", "Task completed via autonomous loop")

        return True

    def update_task_status(self, mission_slug: str, task_id: str, status: str) -> None:
        """Update task status in board.md."""
        board_path = self.repo_root / "missions" / mission_slug / "board.md"
        if not board_path.is_file():
            return

        text = board_path.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()

        for i, line in enumerate(lines):
            if f"| {task_id} |" in line and "|" in line:
                cells = [c.strip() for c in line.split("|")]
                if len(cells) >= 4:
                    # Find status column
                    for j, cell in enumerate(cells):
                        if cell.lower() in ("todo", "doing", "done", "ready", "in progress"):
                            cells[j] = status
                            lines[i] = " | ".join(cells)
                            board_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
                            break
                break

    def log_aar(self, mission_slug: str, outcome: str, friction: str, fix: str) -> None:
        """Append AAR entry."""
        aar_path = self.repo_root / "brain" / "aar-log.md"
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        entry = f"\n## {ts} | mission:{mission_slug}\n- Outcome: {outcome}\n- Friction: {friction}\n- Fix: {fix}\n"

        try:
            with aar_path.open("a", encoding="utf-8") as f:
                f.write(entry)
        except Exception:
            pass

    def run_cycle(self) -> None:
        """Run one autonomous cycle."""
        self.log("🔄 Autonomous cycle starting...")

        # Collect state
        try:
            state = toc_lib.collect_state(self.repo_root)
        except Exception as e:
            self.log(f"State collection failed: {e}")
            return

        missions = state.get("missions", [])

        # Check pushback - don't run if pushback active
        pushback = state.get("status_strip", {}).get("maturity", {}).get("pushback", "")
        if pushback == "pushback active":
            self.log("⛔ Pushback active - autonomous loop paused")
            return

        # Pick next task
        picked = self.pick_next_task(missions)
        if not picked:
            self.log("📭 No ready tasks found")
            return

        mission_slug, task = picked
        task_id = task.get("id", "")

        # Check gates
        gates = self.check_gates(mission_slug, task)
        if gates:
            for gate in gates:
                self.notify_gate(gate, mission_slug, task, f"Task '{task.get('name')}' requires {gate} approval")

            # Wait for all gates
            all_approved = True
            for gate in gates:
                if not self.wait_for_gate(mission_slug, task_id):
                    all_approved = False
                    self.log_aar(mission_slug, f"Gate {gate} denied", f"Gate {gate} not approved", "Escalate to human for manual execution")
                    break

            if not all_approved:
                return

        # Execute task
        self.execute_task(mission_slug, task)

    def run(self) -> None:
        """Main autonomous loop."""
        self.running = True
        self.log("🚀 Autonomous mission loop started")

        # Signal handlers
        def signal_handler(signum, frame):
            self.log("🛑 Shutdown signal received")
            self.running = False

        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)

        while self.running:
            try:
                self.run_cycle()
            except Exception as e:
                self.log(f"Cycle error: {e}")

            if self.running:
                time.sleep(self.interval)

        self.log("👋 Autonomous loop stopped")


def load_autonomous_config(repo: Path) -> dict[str, Any]:
    """Load config from environment and squad.env files."""
    config = dict(os.environ)

    # Also load from active squad.env
    missions = repo / "missions"
    if missions.is_dir():
        for env_path in missions.glob("*/squad.env"):
            try:
                text = env_path.read_text(encoding="utf-8", errors="replace")
                for line in text.splitlines():
                    if "=" in line and not line.startswith("#"):
                        key, val = line.split("=", 1)
                        config[key.strip()] = val.strip()
            except Exception:
                pass

    return config


def main() -> int:
    parser = argparse.ArgumentParser(description="TFN Autonomous Mission Loop")
    parser.add_argument("--repo-root", default=".", help="Repository root")
    parser.add_argument("--interval", type=int, help="Cycle interval seconds")
    parser.add_argument("--once", action="store_true", help="Run one cycle and exit")
    args = parser.parse_args()

    repo = Path(args.repo_root).resolve()
    config = load_autonomous_config(repo)

    if args.interval:
        config["TFN_AUTONOMOUS_INTERVAL"] = str(args.interval)

    loop = AutonomousLoop(repo, config)

    if args.once:
        loop.run_cycle()
        return 0

    loop.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())