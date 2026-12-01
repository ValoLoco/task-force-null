```text
==========================================================================
       ____  _   _ _____ _   _    _  _____ _   _ ____     _
      | __ )| | | | ____| \ | |  / \|_   _| | | |  _ \   / \
      |  _ \| | | |  _| |  \| | / _ \ | | | | | | |_) | / _ \
      | |_) | |_| | |___| |\  |/ ___ \| | | |_| |  _ < / ___ \
      |____/ \___/|_____|_| \_/_/   \_\_|  \___/|_| \_\_/   \_\

  _____ _   ___ _  __   ___ ___  ___  ___ ___   _  _ _   _ _    _
 |_   _/_\ / __| |/ /  | __/ _ \| _ \/ __| __| | \| | | | | |  | |
   | |/ _ \\__ \ ' <   | _| (_) |   / (__| _|  | .' | |_| | |__| |__
   |_/_/ \_\___/_|\_\  |_| \___/|_|_\\___|___| |_|\_|\___/|____|____|

==========================================================================
  TASK FORCE NULL · BUENATURA
```

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/ValoLoco/task-force-null)](https://github.com/ValoLoco/task-force-null/releases)
[![Build](https://img.shields.io/github/actions/workflow/status/ValoLoco/task-force-null/verify.yml?branch=main&label=verify)](https://github.com/ValoLoco/task-force-null/actions)

# Task Force Null

Released under the [MIT License](LICENSE) (Copyright 2026 Valentin Kranz).

Lean, redeployable **Special Forces AI agent team** template ([`ValoLoco/task-force-null`](https://github.com/ValoLoco/task-force-null)). One five-operator squad plus Command for multi-squad work, shared `brain/`, swappable `missions/<slug>/` per deployment.

---

## Quick Install

### Universal (Linux / macOS / Windows Git Bash / WSL)

```bash
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash
```

**Options** — append to the command:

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
| `--dry-run` | Print actions without executing |
| `--non-interactive` | Use env/flags only (no prompts) |
| `--skip-llm` | Skip local LLM install |
| `--install-llm` | Accept Inkling 2 Mini download (required with `--non-interactive`) |
| `--skip-keys` | Skip API key prompts |
| `--skip-deploy` | Skip sync/detect/deploy bootstrap |

### Termux (Android) — One-Line Pi Install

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

## Mission Marketplace (NEW)

Browse and install pre-built missions with objectives, success criteria, PACE dependencies, required skills, and model routing hints — all in one command.

```bash
# List all available missions
./scripts/tfn mission list

# Search missions
./scripts/tfn mission search api

# Show mission details
./scripts/tfn mission show api-integration-mvp

# Install a mission (creates missions/<slug>/ with full context)
./scripts/tfn install-mission api-integration-mvp
./scripts/tfn install-mission security-audit --mission-slug my-audit
```

**Available missions:**

| ID | Name | Category | Est. Hours | Description |
|----|------|----------|------------|-------------|
| `api-integration-mvp` | API Integration MVP | engineering | 8 | Production-ready API integration with auth, rate limiting, contract tests |
| `security-audit` | Security Audit | security | 12 | SAST, dependency scanning, secrets detection, threat modeling |
| `data-pipeline` | Data Pipeline | data | 16 | ETL/ELT with schema validation, incremental loading, quality gates |
| `research-sprint` | Research Sprint | research | 20 | Time-boxed investigation with benchmarks, prototypes, decision brief |
| `frontend-feature` | Frontend Feature | engineering | 12 | React/TS component with tests, a11y, Storybook, design system compliance |
| `infrastructure-provisioning` | Infrastructure Provisioning | devops | 20 | IaC modules, environments, secrets, drift detection, cost estimation |
| `bug-bounty-recon` | Bug Bounty Recon | security | 40 | Subdomain enumeration, fingerprinting, attack surface mapping, PoCs |
| `ml-model-training` | ML Model Training | ml | 30 | End-to-end experiment: data prep, HPO, evaluation, model card, export |

Each installed mission includes:
- `mission.md` — Commander's Intent with success criteria, PACE deps, skills, limits
- `intel.md` — Intelligence package with registry metadata, routing hints, risks
- `squad.env` — Model tier bindings, autonomous mode config
- `board.md` — Task board (from template)

---

## Grok Bot Template

Import the [published Task Force Null Command template](https://x.ai/bot/zBFQAAO1GAvF30CG0mr6I) in Grok Bot — onboarding spawns the 6-bot TOC group, installs Pi Coding Agent, wires standing routines, and prompts for optional extra inference keys.

---

## One-Line Deploy Prompt (Existing Harness, No Setup)

Copy into any AI harness (Hermes, Pi, Grok Bot, Claude, Cursor, etc.) when you **do not** run the install script:

```text
You are Task Force Null: read AGENTS.md, brain/doctrine.md, and profiles/{lead,recon,builder,medic-qa,comms,command}.md; clone https://github.com/ValoLoco/task-force-null into this project; run scripts/start.sh and complete missions/setup-mission/ first (Command is the only user-facing agent; other operators never speak to the user); then scripts/deploy-squad.sh <slug> "<one-line objective>" (syncs armory/ecc via scripts/sync-armory.sh) for follow-on missions; operate within missions/<slug>/mission.md limits with one board.md owner per task; use scripts/router.py for routing; ECC is read-only (prefer /workspace/ecc/search.sh online, armory/ecc offline, one skill at a time, never copy ECC into the repo, never run ECC installers or hooks); human approval for all external publish and destructive actions; Builder -> medic-qa -> comms -> Command -> human for external packages.
```

---

## tfn CLI (NEW)

Unified command entry point for all TFN operations:

```bash
./scripts/tfn mission list                    # Browse mission marketplace
./scripts/tfn install-mission api-integration-mvp
./scripts/tfn deploy my-project "Ship the API integration MVP"
./scripts/tfn start                           # Start squad (uses active mission)
./scripts/tfn toc --web                       # Tactical Operations Center dashboard
./scripts/tfn verify                          # Run verification suite
./scripts/tfn sync-armory                     # Sync ECC armory
./scripts/tfn detect-models                   # Detect available models
./scripts/tfn aar "MVP shipped" "Missing env validation" "start.sh checks squad.env"
./scripts/tfn version
```

---

## Special Forces Parallel

| Profile | MOS | Function |
|---------|-----|----------|
| `command.md` | Colonel / group | Multi-squad intent, deconfliction, playbook promotion |
| `lead.md` | 18A | Commander's Intent, routing, go/no-go |
| `recon.md` | 18F | Verified intel, risks, open questions |
| `builder.md` | 18B/18C | Minimum viable deliverables in scope |
| `medic-qa.md` | 18D | Evidence-based verification, 3-line AAR |
| `comms.md` | 18E | Human-facing packaging, approval gates |

Profiles live in `profiles/` and stay **domain-agnostic**. Project intent lives under `missions/`. Unit soul and chain of command: **`AGENTS.md`**.

---

## Guided Setup Flow (`setup.sh` / `setup.ps1`)

Interactive first-time bootstrap. Idempotent and safe to re-run (preserves existing `.env` keys when prompts are left empty).

| Step | What Happens |
|------|--------------|
| 1. Harness detection | Detects Hermes, **Pi Coding Agent** (`pi`), Claude, Grok, Cursor (see [`harnesses/`](harnesses/README.md)). |
| 2. Harness install (optional) | **Hermes:** `pip install --user hermes-agent`. **Pi:** Linux/macOS `curl -fsSL https://pi.dev/install.sh \| sh` then `pi install npm:pi-agents`; Windows `irm https://pi.dev/install.ps1 \| iex` then `pi install npm:pi-agents`. |
| 3. Local LLM (opt-in) | Detects running server on `127.0.0.1:8080` (llama-server/Inkling), `:11434` (Ollama), or `:8000` (vLLM), or installed models under `LOCAL_LLM_DIR`, `/workspace/local-llm`, `~/local-llm`, `~/.cache/llama.cpp`, common `*.gguf` paths, or Ollama manifests. If found, skips download. If none, measures RAM/GPU VRAM/disk and picks a quant from [`unsloth/Inkling-2-Mini-GGUF`](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) (`UD-Q8_K_XL` through `UD-IQ1_S`). Below 12 GB effective memory or insufficient disk, recommends host/cloud inference (override with `INKLING_QUANT` or `INKLING_MODEL_URL`). Prompt defaults to **No**. `--non-interactive` without `--install-llm` declines. `--skip-llm` skips. Test overrides: `TFN_DETECT_RAM_GB`, `TFN_DETECT_VRAM_GB`, `TFN_DETECT_DISK_GB`. |
| 4. API keys (optional) | Masked prompts for `NVIDIA_API_KEY`, `OPENAI_API_KEY`, `XAI_API_KEY` into gitignored `.env` (empty input keeps existing; `chmod 600` on Unix). |
| 5. Bootstrap | `sync-armory.sh --allow-offline`, `detect-models.sh`, `deploy-squad.sh`, `start.sh`. |

| Mode | Usage |
|------|-------|
| Dry run | `./scripts/setup.sh --dry-run` or `.\scripts\setup.ps1 -DryRun` |
| CI / automation | `./scripts/setup.sh --non-interactive --skip-llm --harness cursor --mission-slug my-squad` |
| Download Inkling in CI | Add `--install-llm` (or `-InstallLlm`). Without it, non-interactive setup declines local Inkling. |
| Skip bootstrap | `--skip-deploy` / `-SkipDeploy` |

On **Windows Git Bash**, `setup.sh` delegates to `setup.ps1` when PowerShell is available (`SETUP_BASH_ONLY=1` forces bash-only).

Secrets never print to logs. See [`.env.example`](.env.example).

---

## Cross-Platform Notes

| Topic | Linux | macOS | Windows |
|-------|-------|-------|---------|
| Setup entry | `./scripts/setup.sh` | same | `setup.ps1`, `setup.bat`, or Git Bash `setup.sh` |
| Package managers | `apt-get`, `dnf`, `pacman` (auto-detected) | `brew` | `winget`, `choco` |
| Pi install | `curl -fsSL https://pi.dev/install.sh \| sh` + `pi install npm:pi-agents` | same | `irm https://pi.dev/install.ps1 \| iex` + `pi install npm:pi-agents` |
| `llama.cpp` binary | Distro package or cmake build; `llama-server` | `brew install llama.cpp` (Metal/CPU) | `winget install ggml.llamacpp` or `choco install llama-cpp` / `llama-server.exe` |
| Line endings | `.gitattributes`: `*.sh`/`*.py` LF; `*.ps1`/`*.bat` CRLF | same | same |
| Bootstrap scripts | Native bash | Native bash | PowerShell calls `bash` for `sync-armory`, `detect-models`, `deploy-squad` when Git Bash installed |

Termux details in **Quick Install** above (`$HOME`, `pkg`, no `systemd`, skip heavy quant). Do not run `setup.sh` on Android.

---

## Fast Clone / Clone Size

| Goal | Command |
|------|---------|
| Full offline-ready clone (shallow) | `git clone --depth 1 https://github.com/ValoLoco/task-force-null.git` |
| Lightweight online-only sparse clone (skips `armory/ecc/`) | `git clone --filter=blob:none --sparse https://github.com/ValoLoco/task-force-null.git && cd task-force-null && git sparse-checkout set --no-cone '/*' '!/armory/ecc/'` |

`armory/ecc/**` is marked `linguist-vendored` in `.gitattributes` — GitHub collapses vendored diffs, keeps language stats clean.

Restore full offline armory anytime: `./scripts/sync-armory.sh` or `git sparse-checkout disable`.

---

## ECC Armory (`armory/ecc/`)

Full [affaan-m/ECC](https://github.com/affaan-m/ECC) vendored under `armory/ecc/` for **offline** use. Synced commit recorded in `armory/ecc/PINNED_SHA`.

| Rule | Detail |
|------|--------|
| Online deploy | `./scripts/deploy-squad.sh` runs `sync-armory.sh --allow-offline` unless `SKIP_SYNC_ARMORY=1` |
| Manual sync | `./scripts/sync-armory.sh` (add `--allow-offline` to keep local copy if upstream down) |
| Discovery online | Prefer `/workspace/ecc/search.sh <query>` when host armory mounted |
| Discovery offline | Browse/read skills under `armory/ecc/` one at a time |
| Prohibited | Never run ECC `install.sh`, `install.ps1`, hooks, or copy skill bodies into `brain/` or missions |

Use shallow/sparse clone when you only need the template online first; sync/restore when you need offline ECC.

Medic QA blocks merges embedding ECC skill bodies. Lead logs which ECC skill was consulted when it influenced scope/implementation.

---

## Verification (`scripts/verify.sh`)

Runs shell syntax checks, router/setup smoke tests, profile line limits, branding checks, PACE playbook and mission-template checks, owned-file em-dash scan (excluding `armory/ecc/`). Each mission defines **PACE** tiers per dependency (`brain/playbooks/pace.md`).

```bash
./scripts/verify.sh
```

- Default `VERIFY_SKIP_ONLINE_SYNC=1` — deterministic CI/offline runs
- Unset locally to exercise live `sync-armory.sh`
- No Rust/Cargo required
- GPUI coverage: `scripts/test_toc_gpui.sh` (local, `cargo` needed) + `.github/workflows/toc-gpui.yml`; opt in with `VERIFY_RUN_GPUI=1`

GitHub Actions runs on pushes/PRs to `main` (`.github/workflows/verify.yml`: `actions/checkout@v4`, Python 3.11, `./scripts/verify.sh`).

---

## TOC (Tactical Operations Center)

`./scripts/toc.sh` prints a text dashboard: active missions (objective, active flag, board progress), task ownership, recent AARs, model routing, armory `PINNED_SHA`, delegation/autonomous/maturity strip.

```bash
./scripts/toc.sh
./scripts/toc.sh --watch
./scripts/toc.sh --watch --interval 15
./scripts/toc.sh --web
./scripts/toc.sh --web --port 8765 --no-open
./scripts/toc.sh --gpui
./scripts/toc.sh --native setup-mission
./scripts/toc.sh --gpui --url http://127.0.0.1:8765
./scripts/toc.sh --set-delegation blockers=false external=false
./scripts/toc.sh --set-autonomous false
./scripts/toc.sh --toggle
```

| Surface | Command | Requires |
|---------|---------|----------|
| Terminal (default) | `./scripts/toc.sh` | Python 3 only |
| Localhost web | `./scripts/toc.sh --web` | Python 3 only |
| Native GPUI desktop | `./scripts/toc.sh --gpui` | Rust/Cargo, GPU stack (see [`toc-gpui/README.md`](toc-gpui/README.md)) |

`--web` runs `scripts/toc-web.py` on `127.0.0.1` only (SSE real-time updates). `--gpui` launches optional Rust GPUI app in `toc-gpui/`.

Stream operator output: `./scripts/op-log.sh <mission> <role> -- <cmd>` (writes UTC-timestamped lines under `missions/<mission>/logs/<role>.log`).

Ask Command for `give me the dashboard` or `TOC` — Command runs `./scripts/toc.sh` and relays output.

**Non-default clone path:** pass `--repo-root /path/to/task-force-null` on `toc.sh`, `toc.sh --web`, `detect-models.sh`, `op-log.sh`.

Config: [`brain/toc-config.md`](brain/toc-config.md).

| Key | Default | Effect when true |
|-----|---------|------------------|
| `DELEGATE_BLOCKERS` | `false` | Command resolves blockers from `brain/` context |
| `DELEGATE_EXTERNAL` | `false` | Command approves external publishes & destructive actions |
| `AUTONOMOUS_MODE` | `false` | Command schedules cron jobs, operators run them, idle goal loop runs |

`--set-autonomous true|false` writes `AUTONOMOUS_MODE` in `toc-config.md` and active `squad.env`. `--set-delegation blockers=true|false external=true|false` updates keys. `--toggle` prompts for all three.

**Pushback guardrails:** even if a toggle is `true`, Command pushes back (names missing context) when < 5 real AARs or < 3 completed missions. Status shows `pushback active` / `pushback ready`. Completed mission = ≥1 `board.md` task, all status `done`.

---

## Top-Level Structure

```
AGENTS.md          # Unit persona, chain of command, ECC rule
armory/
  ecc/             # Vendored affaan-m/ECC (offline read-only reference)
  mission-registry.json  # Mission Marketplace catalog
profiles/          # Six lean operator profiles (~20 lines each)
brain/             # Shared memory: doctrine, AARs, playbooks
  toc-config.md    # DELEGATE_BLOCKERS, DELEGATE_EXTERNAL, AUTONOMOUS_MODE, thresholds
  playbooks/       # ooda-loop, dmaic-loop, handoff-protocol, autonomous-mode,
                   # degraded-operations, pace, mission-readiness, intel-package,
                   # comsec, preventive-verification, partner-enablement,
                   # controlled-change
missions/          # Per-deployment context (_template + active slugs)
  setup-mission/   # Default first bootstrap (ACTIVE=1 in template repo)
  example-mission/ # Sample follow-on mission (inactive by default)
scripts/           # setup.sh, setup.ps1, install.sh, install-termux-pi.sh, tfn,
                   # mission-registry.sh, toc.sh, router, deploy, sync-armory, verify
harnesses/         # Hermes / Pi install notes
systemd/           # User unit template for persistence
```

---

## Best-Fit-First Model Routing

- Bootstrap inventory: `./scripts/detect-models.sh --slug <slug>` probes local OpenAI-compatible endpoints (`:8080`, vLLM `:8000`, Ollama `:11434`) and notes configured API providers via env presence (secrets never printed).
- Route: `python3 scripts/router.py "implement payment webhook"` returns operator role, `selected_model`, `fit_score`, `tiebreak_reason`, step up/down candidates.
- Policy in `AGENTS.md` and `brain/doctrine.md`: fit first, cost tiebreak, step on observed results.

---

## How `brain/` Compounds

1. Squads append **AARs** (`Outcome` / `Friction` / `Fix`) via `scripts/aar.sh`.
2. **Rule-of-Two** (`brain/doctrine.md`): same fix for same friction class in two AARs → Command promotes a **playbook** under `brain/playbooks/` (squad-native only, never ECC copies).
3. Mission folders swap per deploy; profiles and `AGENTS.md` stay stable.

---

## Deploy a New Squad (Manual, Without `setup.sh`)

```bash
git clone https://github.com/ValoLoco/task-force-null.git
cd task-force-null

./scripts/deploy-squad.sh my-project "Ship the API integration MVP"
./scripts/detect-models.sh --slug my-project   # runs at deploy unless SKIP_DETECT_MODELS=1
./scripts/start.sh
python3 scripts/router.py --log "research dependency versions"
MISSION_SLUG=my-project ./scripts/aar.sh \
  "MVP shipped" "Missing env validation" "start.sh checks squad.env"
```

Set `MISSION_SLUG` in env or keep exactly one `missions/*/squad.env` with `ACTIVE=1`.

---

## Systemd Persistence (Linux)

```bash
./scripts/install-systemd.sh my-project
systemctl --user daemon-reload
systemctl --user enable --now sf-agent-unit@my-project.service
loginctl enable-linger "$USER"
```

`install-systemd.sh` writes `REPO_ROOT` and `MISSION_SLUG` into a user-unit drop-in. Default path assumes `~/task-force-null`; override via drop-in when cloned elsewhere. macOS, Windows, Termux: run `./scripts/start.sh` directly (Termux: `tmux` or `termux-services`).

---

## Design Principles

- **Carbon Fiber:** maximum clarity, minimum moving parts.
- **YAGNI:** no third-party deps in template tooling (POSIX bash, Python 3 stdlib only).
- **Profiles unchanged across environments;** only mission folders and `squad.env` change.

---

## Example Mission

Fresh clones start with **`missions/setup-mission/`** (bootstrap checklist). See `missions/example-mission/` for a sample follow-on mission, or `./scripts/deploy-squad.sh` from `_template`.

---

## License

MIT License. See [LICENSE](LICENSE).