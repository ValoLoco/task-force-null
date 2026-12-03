#!/usr/bin/env python3
"""Deterministic board executor for Task Force Null (speed-optimized).

Parses missions/<slug>/board.md tasks, routes each pending task to an operator
via scripts/router.py, invokes pi with fast lightweight models, appends the
result to the operator log under missions/<slug>/logs/<operator>.log, and
advances the board task status through the cycle todo -> in_progress -> review
-> done.

LLM inference is reserved for open-ended reasoning. State parsing, board moves,
and log writes are deterministic and script-driven. Pi invocations are spaced
and backed off on 429 rate-limit errors from the NVIDIA NIM provider.
"""
from __future__ import annotations

import json
import os
import subprocess  # nosec  # nosec
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import router  # noqa: E402
import toc_actions  # noqa: E402
import toc_chat  # noqa: E402
import toc_mission  # noqa: E402
import toc_state  # noqa: E402

REPO_ROOT = Path(os.environ.get("REPO_ROOT", "/data/workspace/task-force-null")).resolve()
PI_BIN = Path("/data/home/.local/share/mise/installs/pi/latest/pi/pi")

# Fast model tiers by task complexity. Lightweight models answer in ~3-5s;
# the heavy ultra-550b is reserved for complex frontier tasks only.
MODEL_SIMPLE = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"
MODEL_MODERATE = "nvidia/nemotron-3.5-lightning-30b-a3b"
MODEL_COMPLEX = "nvidia/nemotron-3-ultra-550b-a55b"

# Deterministic spacing between pi invocations (seconds). Protects against the
# shared NVIDIA NIM key hitting 429 when multiple operators run back-to-back.
BASE_SPACING = 5.0
# Backoff multiplier applied after a 429 rate-limit error.
BACKOFF_MULTIPLIER = 2.0
MAX_BACKOFF = 60.0
PI_TIMEOUT = 45  # seconds (fail fast instead of waiting 3 minutes)


def utc_now_z() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_path(repo: Path, slug: str, operator: str) -> Path:
    p = repo / "missions" / slug / "logs" / ("%s.log" % operator)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def model_for_complexity(complexity: str) -> str:
    """Pick the fastest model that can handle the task complexity."""
    if complexity in ("frontier", "complex"):
        return MODEL_COMPLEX
    if complexity == "moderate":
        return MODEL_MODERATE
    return MODEL_SIMPLE


def model_for_provider(provider: str, selected: str | None) -> str:
    """Map a router selection to a concrete pi model id.

    Router bindings may return "provider:<name>" (from squad.env MODEL_BIND_*),
    which is not a valid pi model id. Fall back to a known good model for the
    provider.
    """
    if selected and not selected.startswith("provider:"):
        return selected
    defaults = {
        "nvidia": MODEL_MODERATE,
        "openai": "gpt-4o-mini",
        "anthropic": "claude-3-haiku",
        "xai": "grok-3",
        "openrouter": MODEL_MODERATE,
    }
    return defaults.get(provider, MODEL_MODERATE)


def append_operator_log(repo: Path, slug: str, operator: str, text: str) -> None:
    path = log_path(repo, slug, operator)
    entry = {"ts": utc_now_z(), "mission": slug, "sender": operator, "text": text}
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, separators=(",", ":")) + "\n")


def invoke_pi(prompt: str, model: str, provider: str) -> str | None:
    """Invoke pi in non-interactive mode and return the response text."""
    if not PI_BIN.is_file():
        print("[agent-runner] ERROR: pi binary not found at %s" % PI_BIN, flush=True)
        return None
    try:
        result = subprocess.run(
            [
                str(PI_BIN),
                "--print",
                "--no-session",
                "--provider",
                provider,
                "--model",
                model,
                "--system-prompt",
                "You are a Task Force Null operator. Respond concisely to the "
                "assigned task. Keep replies under 200 words. Use an "
                "operational tone and focus on actionable decisions.",
                prompt,
            ],
            capture_output=True,
            text=True,
            timeout=PI_TIMEOUT,
            cwd=str(REPO_ROOT),
        )
        if result.returncode != 0:
            err = result.stderr.strip()
            is_429 = "429" in err or "rate" in err.lower()
            print(
                "[agent-runner] pi error (code %s, 429=%s): %s"
                % (result.returncode, is_429, err[:200]),
                flush=True,
            )
            return ("429" if is_429 else None, err)
        output = result.stdout.strip()
        if not output:
            print("[agent-runner] pi returned empty output", flush=True)
            return None
        return output
    except subprocess.TimeoutExpired:
        print("[agent-runner] pi timed out after %ds" % PI_TIMEOUT, flush=True)
        return None
    except Exception as e:
        print("[agent-runner] pi invocation failed: %s" % e, flush=True)
        return None


def run_for_mission(slug: str, limit: int = 0) -> int:
    """Execute pending board tasks for one mission. Returns tasks processed."""
    repo = REPO_ROOT
    board = repo / "missions" / slug / "board.md"
    if not board.is_file():
        print("[agent-runner] board not found: %s" % board, flush=True)
        return 1
    if not toc_chat.validate_mission_slug(repo, slug)[0] == "":
        print("[agent-runner] invalid mission slug: %s" % slug, flush=True)
        return 1

    tasks = toc_mission.parse_tasks(board.read_text(encoding="utf-8", errors="replace"))
    if not tasks:
        print("[agent-runner] no tasks found on board for %s" % slug, flush=True)
        return 0

    processed = 0
    spacing = BASE_SPACING

    for task in tasks:
        status = (task.get("status") or "").strip().lower()
        if status in ("done", "complete", "closed"):
            continue
        if limit > 0 and processed >= limit:
            break

        task_id = task.get("id", "")
        owner = (task.get("owner") or "").strip().lower()
        name = task.get("name", "")

        # Route the task to an operator and best-fit model via router.py.
        payload = router.build_payload(repo, "%s: %s" % (task_id, name))
        role = payload.get("role") or owner or "builder"
        complexity = payload.get("complexity") or "simple"
        provider = "nvidia"
        model_id = model_for_complexity(complexity)

        # Only the assigned owner acts; skip tasks owned by an idle operator.
        if owner and owner != role and owner != "-":
            print(
                "[agent-runner] %s owner=%s routed-role=%s -> assigning to %s"
                % (task_id, owner, role, role),
                flush=True,
            )
            owner = role

        print(
            "[agent-runner] %s -> %s (%s, complexity=%s, model=%s): %s"
            % (task_id, owner, role, complexity, model_id, name[:80]),
            flush=True,
        )

        prompt = (
            "Mission: %s\nTask %s (%s): %s\nOperator: %s\n"
            "Produce the work product or next action for this task. "
            "Be concise and actionable." % (slug, task_id, role, name, owner)
        )

        # Invoke pi with backoff on 429.
        backoff = spacing
        result = None
        for attempt in range(4):
            result = invoke_pi(prompt, model_id, provider)
            if isinstance(result, tuple) and result[0] == "429":
                print(
                    "[agent-runner] 429 rate limit on %s, backing off %.0fs"
                    % (task_id, backoff),
                    flush=True,
                )
                time.sleep(backoff)
                backoff = min(backoff * BACKOFF_MULTIPLIER, MAX_BACKOFF)
                continue
            break

        if isinstance(result, tuple):
            # Non-429 error or exhausted retries.
            print("[agent-runner] %s failed after retries: %s" % (task_id, result[1][:200]), flush=True)
            append_operator_log(repo, slug, owner, "FAILED %s: %s" % (task_id, result[1][:300]))
            spacing = min(spacing * BACKOFF_MULTIPLIER, MAX_BACKOFF)
            time.sleep(spacing)
            processed += 1
            continue

        if not result:
            print("[agent-runner] %s pi returned no output, not advancing board" % task_id, flush=True)
            append_operator_log(repo, slug, owner, "FAILED %s: pi returned no output" % task_id)
            spacing = min(spacing * BACKOFF_MULTIPLIER, MAX_BACKOFF)
            time.sleep(spacing)
            processed += 1
            continue

        output = result
        append_operator_log(repo, slug, owner, "%s\n---\n%s" % (task_id, output))
        print("[agent-runner] %s reply from %s (%d chars)" % (task_id, owner, len(output)), flush=True)

        # Advance board status one step in the cycle.
        err, status_code, updated = toc_actions.move_board_task(
            repo, slug, task_id, toc_actions.next_task_status(status)
        )
        if err:
            print("[agent-runner] board move failed for %s: %s" % (task_id, err), flush=True)
        else:
            print(
                "[agent-runner] %s advanced: %s -> %s"
                % (task_id, status, (updated or {}).get("status", "?")),
                flush=True,
            )

        processed += 1
        # Only decay spacing on success; keep it low between successful calls.
        spacing = max(BASE_SPACING, spacing / BACKOFF_MULTIPLIER)
        time.sleep(spacing)

    print("[agent-runner] processed %s task(s) for %s" % (processed, slug), flush=True)
    return 0


def main() -> int:
    parser = __import__("argparse").ArgumentParser(
        description="Execute pending board tasks for a mission deterministically."
    )
    parser.add_argument("mission", help="Mission slug (e.g. website-pwa)")
    parser.add_argument("--limit", type=int, default=0, help="Max tasks to process this run")
    args = parser.parse_args()

    slug = args.mission.strip()
    if not toc_chat.slug_syntax_ok(slug):
        print("error: invalid mission slug: %s" % slug, file=sys.stderr)
        return 2
    return run_for_mission(slug, args.limit)


if __name__ == "__main__":
    raise SystemExit(main())
