# PACE Plan

PACE is a military communications and operations redundancy framework: **Primary**, **Alternate**, **Contingency**, and **Emergency**. Each critical dependency gets four pre-planned tiers so the squad switches under stress instead of improvising.

Use with `degraded-operations.md` (outage fallbacks) and `ooda-loop.md` (decide/act on each switch).

## When to build

| Moment | Action |
|--------|--------|
| Mission start | Lead drafts PACE rows in `missions/<slug>/mission.md` for every dependency that can block the objective. |
| New critical dependency | Add a row before work depends on it (LLM, harness, comms channel, repo/CI, data source, external API). |
| After a switch | Update triggers or tiers if reality differed from the plan. |

**Minimum rows for Task Force Null:** inference (LLM), squad comms to Command/human, verification path (`verify.sh` / CI), armory lookup (ECC).

## Tier definitions

| Tier | Meaning | Typical use |
|------|---------|-------------|
| **P (Primary)** | Default under normal conditions. | Best fit model, main channel, live CI. |
| **A (Alternate)** | Approved second path; same intent, different resource. | Cheaper cloud model, backup endpoint, mirror remote. |
| **C (Contingency)** | Degraded but still executes core work. | Local `llama-server`, vendored `armory/ecc/`, offline verify subset. |
| **E (Emergency)** | Stop automated progress; preserve safety and notify human. | Halt, log, Command relays one clear ask. |

## Switch triggers (observable)

Switch **down** one tier when **any** applies (tune per row in the mission table):

- **N failed retries** on the current tier (default N=2 unless mission says otherwise).
- **Timeout** on the dependency (harness hang, API SLA breach, CI queue stuck).
- **Provider outage** or auth failure (401/403/5xx pattern, MCP auth error).
- **Budget cap** hit (`MODEL_TIER_*`, token limit, spend gate).
- **Medic QA** blocks release because the current tier cannot produce verifiable evidence.

Switch **up** when Medic QA confirms the higher tier works again (smoke command named in the mission row, or `./scripts/verify.sh` for repo health).

## Roles

| Role | Duty |
|------|------|
| **Lead (18A)** | Owns the plan at mission start; **decides** tier changes and updates `mission.md`. |
| **Medic QA (18D)** | **Detects** failures from verify output, CI, or acceptance checks; **validates** before stepping back up to P or A. |
| **Comms (18E)** | **Announces** each switch in the human package path (internal record first; Command relays outward). |
| **Recon** | Surfaces outage intel in `intel.md` (source, time, confidence). |
| **Command** | Relays Emergency tier to the human; no tier skip without Lead decision. |

## Announce and log

On every tier change, append one line to `missions/<slug>/logs/lead.log` (via `scripts/op-log.sh` when possible):

```text
PACE switch: <dependency> <from-tier> -> <to-tier> | trigger: <short observable> | owner: lead | validated: <yes|pending|n/a>
```

Comms adds the same fact to the next handoff packet. Emergency (E) always includes what halted, what was preserved, and the single decision the human must make.

## Fall back up

1. Lead names the recovery proof (command, endpoint probe, or verify gate).
2. Medic QA runs it and records pass/fail in the handoff or AAR.
3. Lead moves the active tier up one step only (E to C to A to P), not a jump to P unless A and C were verified or explicitly waived in the mission notes.
4. Log each step-up like a switch-down.

## Worked example (this repo)

**Inference (LLM)**

| Tier | Path |
|------|------|
| P | Grok Bot native inference (harness default). |
| A | Cheaper hosted API model per `brain/models.md` / `squad.env` `MODEL_TIER_*`. |
| C | Local Inkling via `llama-server` on `127.0.0.1:8080` (or Ollama `:11434`) already installed; no surprise downloads. |
| E | Halt model-dependent work; Command asks human for keys, endpoint, or scope reduction. |

Triggers: 2 failed completions on P; MCP inference errors; budget cap; local server down when C is required.

**Comms (squad to human)**

| Tier | Path |
|------|------|
| P | TOC dashboard: `./scripts/toc.sh` (terminal) or `--web` on localhost. |
| A | Commander Chat (`missions/<slug>/logs/commander-chat.jsonl` via web TOC). |
| C | Mission log files under `missions/<slug>/logs/<role>.log` plus `board.md` status. |
| E | Command delivers one direct human message with halt reason and decision request. |

Triggers: TOC process down; web UI unreachable; chat API errors.

Load this playbook when setting or switching a PACE plan. Pair with `degraded-operations.md` and `mission-readiness.md` as needed.