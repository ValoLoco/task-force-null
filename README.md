```text
============================================================================
  ____  _   _ _____ _   _    _  _____ _   _ ____     _
 | __ )| | | | ____| \ | |  / \|_   _| | | |  _ \   / \
 |  _ \| | | |  _| |  \| | / _ \ | | | | | | |_) | / _ \
 | |_) | |_| | |___| |\  |/ ___ \| | | |_| |  _ < / ___ \
 |____/ \___/|_____|_| \_/_/   \_\_|  \___/|_| \_\/_/   \_\

                     BUENATURA

  _____ _   ___ _  __   ___ ___  ___  ___ ___   _  _ _   _ _    _
 |_   _/_\ / __| |/ /  | __/ _ \| _ \/ __| __| | \| | | | | |  | |
   | |/ _ \\__ \ ' <   | _| (_) |   / (__| _|  | .' | |_| | |__| |__
   |_/_/ \_\___/_|\_\  |_| \___/|_|_\___|___| |_|\_|\___/|____|____|
                     TASK FORCE NULL
============================================================================
```

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/ValoLoco/task-force-null)](https://github.com/ValoLoco/task-force-null/releases)
[![Build](https://img.shields.io/github/actions/workflow/status/ValoLoco/task-force-null/verify.yml?branch=main&label=verify)](https://github.com/ValoLoco/task-force-null/actions)
[![Security Scan](https://img.shields.io/endpoint?url=https://tfn.buenatura.org/api/security-badge)](https://github.com/ValoLoco/task-force-null/actions/workflows/security-scan.yml)

![TFN Logo](assets/logo-transparent.png)

# Task Force Null

**Lean, redeployable Special Forces AI agent team template** -- one six-operator squad (Command + Lead + Recon + Builder + Medic QA + Comms) with shared doctrine, swappable missions, and a Tactical Operations Center (TOC) for multi-squad orchestration.

**Mission Control (Managed):** [task-force-null.buenatura.org](https://task-force-null.buenatura.org) -- real-time multi-squad TOC with mission health, operator workload, model cost tracking, delegation toggles, and gate management. Sign-up currently limited to admin; public access planned. Built from [`ValoLoco/task-force-mission-control`](https://github.com/ValoLoco/task-force-mission-control).

**Self-hosted TOC:** Run locally with `tfn toc --web` -- same dashboard, your infrastructure.

---

## Quick Install (One Line)

### Universal (Linux / macOS / Windows Git Bash / WSL)
```bash
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash
```

**Options** -- append to the command:
| Command | Purpose |
|---------|---------|
| `curl … \| bash -s -- --mission-slug my-project` | Custom mission folder |
| `curl … \| bash -s -- --harness pi --install-harness pi` | Install with Pi Coding Agent |
| `curl … \| bash -s -- --non-interactive --skip-llm --mission-slug my-squad` | CI-friendly, no prompts |
| `curl … \| bash -s -- --dry-run` | Print actions only |

| Flag | Description |
|------|-------------|
| `--mission-slug SLUG` | Mission folder name (default: `setup-mission`) |
| `--harness NAME` | `hermes\|pi\|claude\|grok-bot\|cursor\|generic` |
| `--install-harness NAME` | Install `hermes` or `pi` if missing (non-interactive) |

### Mission Control (Managed Dashboard)
**Prefer a hosted dashboard?** [Mission Control](https://task-force-null.buenatura.org) (`ValoLoco/task-force-mission-control`) is the managed web version -- sign in with GitHub, connect your repo, and command your squads from anywhere. No tunnel, no local TOC needed. Sign-up currently admin-only; public access planned.

> **Self-hosted vs Managed:** Self-hosted = full control, offline-capable, zero cost. Managed = zero ops, multi-device, team collaboration, SLA. Both use the same `tfn` CLI and squad template.
| `--dry-run` | Print actions without executing |
| `--non-interactive` | Use env/flags only (no prompts) |
| `--skip-llm` | Skip local LLM install |
| `--install-llm` | Accept Inkling 2 Mini download (required with `--non-interactive`) |
| `--skip-keys` | Skip API key prompts |
| `--skip-deploy` | Skip sync/detect/deploy bootstrap |

### Termux (Android) -- One-Line Pi Install
```bash
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install-termux-pi.sh | sh
```
Runs the full Termux flow: `pkg update && pkg upgrade`, installs Node.js + Git, installs Pi Coding Agent, installs `pi-agents`, verifies with `pi --version`.

> **Do not run the universal curl installer on Android.** Clone into `$HOME` instead, then run the Termux Pi installer above, followed by:
> ```bash
> ./scripts/sync-armory.sh --allow-offline
> ./scripts/detect-models.sh --slug setup-mission
> ./scripts/start.sh
> ```
> Inference: `pkg install llama-cpp` + small 1B–4B Q4_K_M model on `:8080`, or SSH/Tailscale tunnel a remote `llama-server` to `127.0.0.1:8080`.

---

## tfn CLI -- Unified Command Entry Point
```bash
# After install, from repo root:
./scripts/tfn version
./scripts/tfn doctor
./scripts/tfn update --check
./scripts/tfn update --apply
./scripts/tfn sync
./scripts/tfn armory list
./scripts/tfn armory search "tdd"
./scripts/tfn mission list
./scripts/tfn mission install api-integration-mvp
./scripts/tfn deploy my-project "Ship the API integration MVP"
./scripts/tfn start
./scripts/tfn toc --web
./scripts/tfn verify
```

| Command | Description |
|---------|-------------|
| `tfn update [--check\|--apply]` | Check for / apply GitHub updates |
| `tfn version` | Show version + git commit |
| `tfn doctor` | Health check (harness, armory, models, missions, updates) |
| `tfn sync` | Sync armory from GitHub (ECC + vendored) |
| `tfn models` | Detect/list available models |
| `tfn deploy <slug> <objective>` | Deploy new mission squad |
| `tfn mission {list,search,show,install}` | Mission registry operations |
| `tfn start [slug]` | Start squad for mission |
| `tfn toc [flags]` | Tactical Operations Center dashboard |
| `tfn armory {list,search,info,sync}` | Armory catalog (7 repos, 656 skills) |
| `tfn verify` | Run verification suite |

---

## Mission Marketplace (Registry)
Browse and install pre-built missions with objectives, success criteria, PACE dependencies, required skills, and model routing hints -- all in one command.

```bash
# List all available missions
./scripts/tfn mission list

# Search missions
./scripts/tfn mission search "api"

# Show mission details
./scripts/tfn mission show api-integration-mvp

# Install a mission (creates missions/<slug>/ with full context)
./scripts/tfn mission install api-integration-mvp
./scripts/tfn mission install security-audit --mission-slug my-audit
```

**8 pre-built missions included:**
| Mission | Description |
|---------|-------------|
| `api-integration-mvp` | Ship a production API integration with tests, docs, monitoring |
| `security-audit` | Comprehensive security review with findings, fixes, verification |
| `data-pipeline` | Build ETL/ELT pipeline with validation, observability, retries |
| `research-sprint` | Structured research with sources, synthesis, deliverable |
| `bug-bounty-recon` | Automated recon + vulnerability discovery workflow |
| `feature-prototype` | Rapid prototype with spec, implementation, demo, feedback loop |
| `deployment-hardening` | Harden deployment: secrets, rollback, health checks, runbooks |
| `technical-debt-paydown` | Systematic refactor with tests, benchmarks, migration plan |

Each mission packages: `mission.md`, `intel.md`, `squad.env`, `board.md`, and routing hints.

---

## Enhanced TOC Web Dashboard
Mobile-first, real-time Tactical Operations Center with:

- **Mission Health** -- Active missions, board progress, AAR trends
- **Operator Workload** -- Per-operator task counts, log activity, health status
- **Model Cost Tracking** -- Total / today / week spend, budget bar, per-model breakdown
- **Delegation Toggles** -- Pushback-aware switches for Blockers, External, Autonomous
- **Gate Management** -- View/approve/deny human-in-the-loop gates (external publish, destructive action, budget, dependencies, doctrine)
- **Keyboard Shortcuts** -- `R` refresh, `M` missions, `C` costs, `T` toggles, `?` help, `Esc` close
- **SSE Live Updates** -- Real-time state without polling

```bash
# Local web dashboard
./scripts/tfn toc --web --port 8765

# Native GPUI desktop app (Rust)
./scripts/tfn toc --gpui

# Text dashboard
./scripts/tfn toc
```

**API Endpoints:**
- `GET /api/state` -- Full mission + operator + AAR + routing state
- `GET /api/cost` -- Model cost totals, budget, trend
- `GET/POST /api/toggles` -- Delegation flags
- `GET /api/telemetry` -- Operator workload snapshot
- `GET /events` -- Server-Sent Events stream
- `POST /api/board/move` -- Move board tasks
- `POST /api/chat` -- Commander chat

---

## Brain Sync — Fork-Based State Sync

Brain sync keeps your TFN squad state (`brain/`, `missions/`, `squad.env`, `tfn.yaml`) in a remote Git repository you control. It is fork-based: you push your local brain to your own fork, and pull from it on other machines. Nothing leaves your environment unless you push it.

### Quick Start

```bash
# 1. Add a remote (your fork of task-force-null, or any Git host)
./scripts/tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github

# 2. Push your local brain to the remote
./scripts/tfn brain push

# 3. Pull latest brain from remote on another machine
./scripts/tfn brain pull

# 4. Check sync status
./scripts/tfn brain status
```

### Provider Examples

| Provider | Command |
|----------|---------|
| GitHub | `./scripts/tfn brain remote add gh https://github.com/YOURUSER/task-force-null.git --provider github` |
| GitLab | `./scripts/tfn brain remote add gl https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab` |
| Forgejo | `./scripts/tfn brain remote add fj https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo` |
| Gitea | `./scripts/tfn brain remote add gt https://gitea.com/YOURUSER/task-force-null.git --provider gitea` |
| SSH | `./scripts/tfn brain remote add ssh git@git.example.com:USER/repo.git --provider ssh` |
| HTTP(S) | `./scripts/tfn brain remote add http https://git.example.com/USER/repo.git --provider http` |
| Local | `./scripts/tfn brain remote add local /path/to/backup.git --provider local` |

Or use the interactive wizard:

```bash
./scripts/tfn brain wizard
```

### Security Model: What is Synced vs Local-Only

**Synced (pushed to remote):** `brain/` (doctrine, AARs, playbooks, models.md), `missions/` (board.md, intel.md), `squad.env`, `tfn.yaml`.

**Local-only (never synced):** `.env` (API keys and secrets), `armory/ecc/` (vendored ECC read-only reference), `build/`, `dist/`, `node_modules/`, `.git/`.

Enable encryption at rest with `./scripts/tfn brain config encrypt true`. The remote host never sees plaintext.

### Cloud Trial vs Self-Hosted

| Option | Where it runs | Cost | Best for |
|--------|--------------|------|----------|
| Managed Mission Control | `task-force-null.buenatura.org` | Free trial, paid tiers | Multi-squad, team collaboration |
| Self-hosted TOC | Your machine, `tfn toc --web` | Free | Full control, offline-capable |
| Air-gapped local | Local filesystem remote | Free | Highly sensitive environments |

### Full Reference

See `missions/brain-sync/README.md` for the complete provider setup guide, security model details, and troubleshooting.

---

## Skill Genome / Auto-Promotion Engine
Automates the **Rule-of-Two**: when Medic QA logs the same fix pattern twice across missions, auto-generates a playbook draft under `brain/playbooks/` with title, friction signature, fix, and confidence score. Command reviews/approves via TOC.

```bash
# Scan for Rule-of-Two patterns
./scripts/tfn armory sync  # or run directly:
python3 scripts/skill-genome.py scan

# Check promotion status
python3 scripts/skill-genome.py status

# Promote approved patterns
python3 scripts/skill-genome.py promote

# Export as Pi package for other TFN instances
python3 scripts/skill-genome.py export
```

**Export:** `@buenatura/tfn-skill-genome` -- portable playbook engine for any TFN deployment.

---

## Harness-Agnostic Agent Runtime (Pi Plugin)
Package the full 6-operator squad + Command + routing + TOC + AAR + mission lifecycle as a Pi package. Zero setup -- no cloning, no scripts.

```bash
# Install in any Pi environment (Termux, desktop, CI)
pi install npm:@buenatura/tfn-squad

# Use immediately
/tfn deploy "ship the dashboard"
```

**What's included:**
- 6 operator skills (`tfn-command`, `tfn-lead`, `tfn-recon`, `tfn-builder`, `tfn-medic-qa`, `tfn-comms`)
- `/tfn` Pi extension with unified CLI
- 5 prompts (TOC, Marketplace, Skill Genome, Autonomous, Deploy)
- 2 themes (TFN Dark / Light)

---

## Autonomous Mission Loop with Human-in-the-Loop Gates
Flip the default: **`AUTONOMOUS_MODE=true`** out of the box. Squad wakes up, reads `missions/active/*.md`, picks highest-PACE task, executes via router, logs AAR, advances mission -- **pauses at gates** and pings Command.

**5 Gate Types:**
| Gate | Trigger | Resolution |
|------|---------|------------|
| `external_publish` | Publish, deploy, release, push, send, notify | Command approval via TOC/webhook |
| `destructive_action` | Delete, destroy, drop, remove, rotate, revoke | Command approval |
| `budget_exceeded` | Model spend ≥ `$TFN_AUTONOMOUS_BUDGET_USD` (default $50) | Command approval |
| `new_dependency` | Install, add package, npm/pip/cargo add | Command approval |
| `doctrine_exception` | Deviation from `brain/doctrine.md` | Command approval |

```bash
# Run autonomous loop (continuous)
python3 scripts/autonomous-loop.py --repo-root .

# Single cycle
python3 scripts/autonomous-loop.py --once

# Resolve gates from CLI
python3 scripts/gate-resolve.py list
python3 scripts/gate-resolve.py approve <mission> <task_id>
python3 scripts/gate-resolve.py deny <mission> <task_id>
```

**Notifications:** Webhook (`TFN_GATE_WEBHOOK_URL`) + TOC gate log (`brain/gate-log.jsonl`)

---

## Grok Bot Template
Import the [published Task Force Null Command template](https://x.ai/bot/zBFQAAO1GAvF30CG0mr6I) in Grok Bot -- onboarding spawns the 6-bot TOC group, installs Pi Coding Agent, wires standing routines, and prompts for optional extra inference keys.

---

## Special Forces Parallel

| Profile | MOS | Function |
|---------|-----|----------|
| `command.md` | Colonel / group | Multi-squad intent, deconfliction, playbook promotion |
| `lead.md` | 18A Team Leader | Commander's Intent, routing, go/no-go |
| `recon.md` | 18F Intel Sergeant | Verified intel, risks, open questions |
| `builder.md` | 18B/18C Weapons & Engineering | Minimum viable deliverables in scope |
| `medic-qa.md` | 18D Medical & Sustainment | Evidence-based verification, 3-line AAR |
| `comms.md` | 18E Comms Sergeant | Human-facing packaging, approval gates |

Profiles live in `profiles/` and stay **domain-agnostic**. Project intent lives under `missions/`. Unit soul and chain of command: **`AGENTS.md`**.

---

## Guided Setup Flow (`setup.sh` / `setup.ps1`)

Interactive first-time bootstrap. Idempotent and safe to re-run (preserves existing `.env` keys when prompts are left empty).

| Step | What Happens |
|------|--------------|
| 1. Harness detection | Detects Hermes, **Pi Coding Agent** (`pi`), Claude, Grok, Cursor |
| 2. Harness install (optional) | **Hermes:** `pip install --user hermes-agent`. **Pi:** `curl -fsSL https://pi.dev/install.sh \| sh` then `pi install npm:pi-agents` |
| 3. Local LLM (opt-in) | Detects running server on `127.0.0.1:8080` (llama-server), `:11434` (Ollama), `:8000` (vLLM), or local `*.gguf`; picks quant from `unsloth/Inkling-2-Mini-GGUF` when hardware fits. **Defaults to No** (`[y/N]`). |
| 4. API keys (optional) | Masked prompts for `NVIDIA_API_KEY`, `OPENAI_API_KEY`, `XAI_API_KEY` into gitignored `.env` (`chmod 600`) |
| 5. Bootstrap | `sync-armory.sh --allow-offline`, `detect-models.sh`, `deploy-squad.sh`, `start.sh` |

| Mode | Usage |
|------|-------|
| Dry run | `./scripts/setup.sh --dry-run` or `.\scripts\setup.ps1 -DryRun` |
| CI / automation | `./scripts/setup.sh --non-interactive --skip-llm --harness cursor --mission-slug my-squad` |
| Download Inkling in CI | Add `--install-llm`. Without it, non-interactive setup declines local Inkling. |
| Skip bootstrap | `--skip-deploy` / `-SkipDeploy` |

---

## Cross-Platform Notes

| Topic | Linux | macOS | Windows |
|-------|-------|-------|---------|
| Setup entry | `./scripts/setup.sh` | same | `setup.ps1`, `setup.bat`, or Git Bash `setup.sh` |
| Package managers | `apt-get`, `dnf`, `pacman` | `brew` | `winget`, `choco` |
| Pi install | `curl -fsSL https://pi.dev/install.sh \| sh` + `pi install npm:pi-agents` | same | `irm https://pi.dev/install.ps1 \| iex` + `pi install npm:pi-agents` |
| `llama.cpp` binary | Distro package or cmake build | `brew install llama.cpp` | `winget install ggml.llamacpp` or `choco install llama-cpp` |
| Line endings | `.gitattributes`: `*.sh` / `*.py` LF; `*.ps1` / `*.bat` CRLF | same | same |

---

## ECC Armory (`armory/ecc/`)

Full [affaan-m/ECC](https://github.com/affaan-m/ECC) vendored under `armory/ecc/` for **offline** use (72 agents, 328 skills, 99 commands, hooks, rules). Synced commit in `armory/ecc/PINNED_SHA`.

| Rule | Detail |
|------|--------|
| Online deploy | `./scripts/deploy-squad.sh` runs `scripts/sync-armory.sh --allow-offline` |
| Manual sync | `./scripts/sync-armory.sh` (add `--allow-offline` if upstream down) |
| Discovery online | Prefer `/workspace/ecc/search.sh <query>` when host armory mounted |
| Discovery offline | Browse and read skills under `armory/ecc/` one at a time |
| **Prohibited** | Never run ECC installers, hooks, or copy skill bodies into `brain/` or missions |

---

## Armory Catalog (8 Repos, 712 Skills)

Unified index of all vendored skill repositories -- **on-demand access, never preload all skills**.

```bash
# List all repos
./scripts/tfn armory list

# Search across all skills
./scripts/tfn armory search "tdd"
./scripts/tfn armory search "penetration testing"

# Show repo details
./scripts/tfn armory info artex

# Sync specific repo
./scripts/tfn armory sync artex
```

| Repository | Skills | Tags | Access |
|------------|--------|------|--------|
| ECC | 328 | agents, skills, commands, hooks, rules | `/workspace/ecc/search.sh` |
| Founder Playbook | 14 | business, strategy, founder, books, diagnose | offline |
| Astryx Design System | 150 | react, components, ui, theming, meta | offline |
| Modern Web Guidance | 50 | web, platform, guides, evals, chrome | offline |
| Matt Pocock Skills | 57 | typescript, tdd, debugging, architecture | offline |
| legaldatahunter | 960 | legal, open-data, 110-countries, legislation, case-law | offline |
| ARTEX Pen Testing | 25 | security, red-team, autonomous, go | offline |
| Boring Marketing | 32 | seo, copywriting, positioning, ads, email | offline |

```## Security Scan

**2026-12-01** — Automated security review complete.

- **Overall Status:** SECURE — Zero critical/high vulnerabilities
- **Findings:** 12 total (2 Medium, 4 Low, 6 Informational)
- **All vendored repos** tracked for vulnerabilities via `armory/catalog.json`
- **PENTEST_REPORT.md** — Full report in repo root
- **Next scan:** On next release/PR merge (automated via `tfn doctor --security`)

_Cyclic security scanning is a core guarantee: every release includes a pen test and security scan, ensuring the armory never accumulates vulnerabilities unnoticed._
```

**Doctrine:** Search catalog → load ONE skill → use → discard. Never load all 656 skills at once.

---

## Verification (`scripts/verify.sh`)

```bash
./scripts/verify.sh
```
Runs shell syntax checks, router/setup smoke tests, profile line limits, branding checks, owned-file em-dash scan (excluding `armory/ecc/`). GitHub Actions runs same on pushes/PRs to `main`.

---

## Best-Fit-First Model Routing

- Bootstrap inventory: `./scripts/detect-models.sh --slug <slug>` probes local OpenAI-compatible endpoints (`:8080`, vLLM `:8000`, Ollama `:11434`) and notes configured API providers via env presence.
- Route: `python3 scripts/router.py "implement payment webhook"` returns operator role, `selected_model`, `fit_score`, `tiebreak_reason`, step up/down candidates.
- Policy in `AGENTS.md` and `brain/doctrine.md`: fit first, cost tiebreak, step on observed results.

---

## How `brain/` Compounds

1. Squads append **AARs** (`Outcome` / `Friction` / `Fix`) via `scripts/aar.sh`.
2. **Rule-of-Two** (`brain/doctrine.md`): same fix for same friction class in two AARs → Command promotes **playbook** under `brain/playbooks/` (squad-native only, never ECC copies).
3. Mission folders swap per deploy; profiles and `AGENTS.md` stay stable.

---

## Deploy a New Squad (Manual)

```bash
git clone https://github.com/ValoLoco/task-force-null.git
cd task-force-null

./scripts/tfn deploy my-project "Ship the API integration MVP"
./scripts/tfn start
python3 scripts/router.py --log "research dependency versions"
MISSION_SLUG=my-project ./scripts/aar.sh \
  "MVP shipped" "Missing env validation" "start.sh checks squad.env"
```

Set `MISSION_SLUG` in environment or keep exactly one `missions/*/squad.env` with `ACTIVE=1`.

---

## Systemd Persistence (Linux)

```bash
./scripts/install-systemd.sh my-project
systemctl --user daemon-reload
systemctl --user enable --now sf-agent-unit@my-project.service
loginctl enable-linger "$USER"
```

---

## Top-Level Structure

```
AGENTS.md              # Unit persona, chain of command, ECC rule
armory/
  ecc/                 # Vendored affaan-m/ECC (offline read-only)
  catalog.json         # 7-repo skill catalog index
  founder-playbook/    # 14 business book skills
  astryx/              # 150 React components
  modern-web-guidance/ # 50 web platform guides
  mattpocock-skills/   # 57 TypeScript/engineering skills
  artex/               # 25 penetration testing skills
  boring-marketing/    # 32 marketing skills
profiles/              # Six lean operator profiles
brain/                 # Shared memory: doctrine, AARs, playbooks
  toc-config.md        # DELEGATE_BLOCKERS, DELEGATE_EXTERNAL, AUTONOMOUS_MODE
  playbooks/           # ooda-loop, dmaic-loop, handoff-protocol, ...
  aar-log.md           # Append-only After Action Reviews
  models.md            # Auto-generated model inventory
  gate-log.jsonl       # Autonomous gate notifications
missions/              # Per-deployment context
  setup-mission/       # Default first bootstrap (ACTIVE=1)
  example-mission/     # Sample follow-on mission
scripts/               # tfn, setup, toc, router, deploy, sync, verify, ...
harnesses/             # Hermes / Pi install notes
systemd/               # User unit template
```

---

## Design Principles

- **Carbon Fiber:** maximum clarity, minimum moving parts.
- **YAGNI:** no third-party deps in template tooling (POSIX bash, Python 3 stdlib only).
- **Profiles unchanged across environments;** only mission folders and `squad.env` change.
- **On-demand skill access:** search armory catalog → load one skill → use → discard.

---

## Example Mission

Fresh clones start with **`missions/setup-mission/`** (bootstrap checklist). See `missions/example-mission/` for a sample follow-on mission, or `./scripts/tfn mission install api-integration-mvp` from the registry.

**Reference missions available:**
- `missions/field-manual-vault/` — T-REX Arms Field Manual Vault (6,472 US military publications, MD-only 787 MB). Search with `python3 scripts/vault-search.py --branch army --type FM`.

---

## License

MIT License. See [LICENSE](LICENSE).
