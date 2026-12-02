#!/usr/bin/env python3
"""Command Watcher: tails commander-chat.jsonl and invokes pi for Command replies."""
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(os.environ.get("REPO_ROOT", "/data/workspace/task-force-null")).resolve()
MISSION_SLUG = os.environ.get("MISSION_SLUG", "nim-model-router")
PI_BIN = Path("/data/home/.local/share/mise/installs/pi/latest/pi/pi")
CHAT_LOG = REPO_ROOT / "missions" / MISSION_SLUG / "logs" / "commander-chat.jsonl"
STATE_FILE = REPO_ROOT / ".command-watcher-state.json"

POLL_INTERVAL = 1.0
PI_TIMEOUT = 45  # seconds (fail fast instead of waiting 2 minutes)
COMMAND_MODEL = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"


def utc_now_z() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_state() -> dict[str, Any]:
    if STATE_FILE.is_file():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {"offset": 0, "last_processed_ts": None}


def save_state(state: dict[str, Any]) -> None:
    try:
        STATE_FILE.write_text(json.dumps(state, separators=(",", ":")) + "\n", encoding="utf-8")
    except OSError:
        pass


def append_chat_entry(sender: str, text: str) -> None:
    """Append a message to the chat log via toc_chat module."""
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import toc_chat  # noqa: E402

    entry = toc_chat.append_message(REPO_ROOT, MISSION_SLUG, sender, text)
    print(f"[command-watcher] Posted reply from {sender}: {text[:80]}...", flush=True)


def invoke_pi(prompt: str) -> str | None:
    """Invoke pi in non-interactive mode and return the response."""
    if not PI_BIN.is_file():
        print(f"[command-watcher] ERROR: pi binary not found at {PI_BIN}", flush=True)
        return None

    try:
        # Use --print for non-interactive mode, --no-session for ephemeral
        result = subprocess.run(
            [
                str(PI_BIN),
                "--print",
                "--no-session",
                "--provider",
                "nvidia",
                "--model",
                COMMAND_MODEL,
                "--system-prompt",
                "You are Command, the strategic leader of Task Force Null. "
                "Respond concisely to operator messages. "
                "Keep replies under 200 words. "
                "Use military/operational tone. "
                "Focus on actionable decisions and task assignments.",
                prompt,
            ],
            capture_output=True,
            text=True,
            timeout=PI_TIMEOUT,
            cwd=str(REPO_ROOT),
        )
        if result.returncode != 0:
            print(f"[command-watcher] pi error (code {result.returncode}): {result.stderr[:200]}", flush=True)
            return None
        output = result.stdout.strip()
        if not output:
            print("[command-watcher] pi returned empty output", flush=True)
            return None
        return output
    except subprocess.TimeoutExpired:
        print(f"[command-watcher] pi timed out after {PI_TIMEOUT}s", flush=True)
        return None
    except Exception as e:
        print(f"[command-watcher] pi invocation failed: {e}", flush=True)
        return None


def process_new_lines(state: dict[str, Any]) -> dict[str, Any]:
    """Read new lines from chat log, process user messages, post Command replies."""
    if not CHAT_LOG.is_file():
        return state

    try:
        size = CHAT_LOG.stat().st_size
        offset = state.get("offset", 0)
        if size < offset:
            offset = 0
        if size == offset:
            return state

        with CHAT_LOG.open("r", encoding="utf-8", errors="replace") as fh:
            fh.seek(offset)
            chunk = fh.read()
        state["offset"] = offset + len(chunk)

        for raw_line in chunk.splitlines():
            raw_line = raw_line.strip()
            if not raw_line:
                continue
            try:
                entry = json.loads(raw_line)
            except json.JSONDecodeError:
                continue

            if not isinstance(entry, dict):
                continue
            if not all(k in entry for k in ("ts", "mission", "sender", "text")):
                continue

            # Only react to messages NOT from Command (avoid loops)
            sender = entry.get("sender", "")
            if sender == "command":
                continue

            # Update last processed timestamp
            state["last_processed_ts"] = entry.get("ts")

            # Build context: last few messages for context
            text = entry.get("text", "")
            prompt = f"[Operator {sender}]: {text}"

            print(f"[command-watcher] New message from {sender}: {text[:100]}", flush=True)

            # Invoke pi for Command response
            response = invoke_pi(prompt)
            if response:
                append_chat_entry("command", response)
            else:
                print("[command-watcher] Failed to get pi response", flush=True)

    except OSError as e:
        print(f"[command-watcher] Error reading chat log: {e}", flush=True)

    return state


def main() -> int:
    print(f"[command-watcher] Starting for mission {MISSION_SLUG}", flush=True)
    print(f"[command-watcher] Repo: {REPO_ROOT}", flush=True)
    print(f"[command-watcher] Chat log: {CHAT_LOG}", flush=True)
    print(f"[command-watcher] Pi binary: {PI_BIN}", flush=True)

    CHAT_LOG.parent.mkdir(parents=True, exist_ok=True)

    state = load_state()
    print(f"[command-watcher] Initial state: offset={state.get('offset', 0)}", flush=True)

    shutting_down = False

    def shutdown(signum: int, _frame: Any) -> None:
        nonlocal shutting_down
        print(f"[command-watcher] Shutdown signal {signum}", flush=True)
        shutting_down = True

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    while not shutting_down:
        state = process_new_lines(state)
        save_state(state)
        time.sleep(POLL_INTERVAL)

    print("[command-watcher] Stopped", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())