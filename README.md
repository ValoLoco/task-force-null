<img src="assets/logo-transparent.png" width="32" height="32" alt="TFN Logo" style="vertical-align: middle;" />  # Task Force Null 

TASK FORCE NULL · BUENATURA

**Lean, redeployable Special Forces AI agent team template.** One six-operator squad (Command + Lead + Recon + Builder + Medic QA + Comms) with shared doctrine, swappable missions, and a Tactical Operations Center (TOC) for multi-squad orchestration.

-

## Quick Start - Install & Deploy in 5 Minutes

```bash
# 1. Install
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash

# 2. Verify
cd task-force-null
./scripts/tfn doctor

# 3. Deploy a mission
./scripts/tfn mission install api-integration-mvp
./scripts/tfn deploy my-project "Ship the API integration MVP"
./scripts/tfn start my-project
```

### Install Options

| Flag | Purpose |
|------|---------|
| `--mission-slug SLUG` | Mission folder name |
| `--harness NAME` | `hermes\|pi\|claude\|grok-bot\|cursor\|generic` |
| `--non-interactive` | No prompts; env/flags only |
| `--dry-run` | Print actions without executing |

**Termux (Android):** `curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install-termux-pi.sh \| sh`

-

## Self-Hosted vs Managed Mission Control

| Feature | Self-Hosted (Free) | Managed Mission Control (Beta) |
|---------|-------------------|--------------------------------|
| **Dashboard** | Run locally: `tfn toc --web` | Live at `task-force-null.buenatura.org` |
| **Data** | Your machine; never leaves | Reads your GitHub/GitLab fork |
| **Keys** | Stay local only | API keys stored behind login; never in browser |
| **Setup** | One-line installer | Sign in with GitHub; we provision TOC |
| **Notifications** | Terminal only | Slack, Discord, email on gates |
| **Access** | Full control, offline-capable | Zero ops, multi-device, team collaboration |

**Both use the same `tfn` CLI and squad template.** Self-hosted = full control, zero cost. Managed = zero ops, team collaboration.

```bash
# Launch Mission Control (sign in with GitHub)
# Or run locally:
./scripts/tfn toc --web
```

-

## Operators - Your AI Squad

| Role | Core Duty |
|------|-----------|
| <img src="assets/operators/command.png" width="28" height="28" alt="Command" style="vertical-align: middle;" /> **Command** | Your single point of contact. Turns intent into missions. |
| <img src="assets/operators/lead.png" width="28" height="28" alt="Lead" style="vertical-align: middle;" /> **Lead** | Breaks down missions, assigns tasks, keeps the plan on track. |
| <img src="assets/operators/recon.png" width="28" height="28" alt="Recon" style="vertical-align: middle;" /> **Recon** | Gathers intel, finds risks, answers questions. |
| <img src="assets/operators/builder.png" width="28" height="28" alt="Builder" style="vertical-align: middle;" /> **Builder** | Writes code, ships deliverables. |
| <img src="assets/operators/medic-qa.png" width="28" height="28" alt="Medic QA" style="vertical-align: middle;" /> **Medic QA** | Verifies work, catches regressions, writes after-action reports. |
| <img src="assets/operators/comms.png" width="28" height="28" alt="Comms" style="vertical-align: middle;" /> **Comms** | Packages output, guards the approval gate. |

Badges are `assets/operators/<slug>.png` (1254x1254) and are mirrored to `task-force-mission-control/public/operators/<slug>.png`.

**Command is the only operator you talk to directly.** The rest coordinate internally via the kanban board and after-action reports.

-

## Mission Marketplace

8 pre-built missions install in one command:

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

```bash
# List missions
./scripts/tfn mission list

# Install a mission
./scripts/tfn mission install security-audit
```

-

## Brain Sync - Fork-Based Knowledge Base

Your TFN brain (`brain/`, `missions/`, `squad.env`, `tfn.yaml`) syncs to a Git remote **you control**. Secrets never leave your machine.

- **7 providers**: GitHub, GitLab, Forgejo, Gitea, SSH, HTTP(S), local
- **Push/pull**: `tfn brain push` / `tfn brain pull`
- **Status**: `tfn brain status`
- **What syncs**: `brain/`, `missions/`, `squad.env`, `tfn.yaml` (no secrets)
- **What never syncs**: API keys, SSH keys, `.env` files

```bash
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github
tfn brain push
tfn brain status
```

-

## Skill Armory - 656 Skills (On-Demand)

Unified index of 8 vendored repos - **search → load one → use → discard**. Never preload all 656 skills.

```bash
# Search skills
./scripts/tfn armory search "tdd"
./scripts/tfn armory search "penetration testing"

# Show repo details
./scripts/tfn armory info artex

# Sync specific repo
./scripts/tfn armory sync artex
```

-

## TOC Dashboard - Tactical Operations Center

```bash
# Text dashboard (terminal)
./scripts/tfn toc

# Web dashboard (localhost)
./scripts/tfn toc --web

# Native GPUI desktop (Rust/Cargo)
./scripts/tfn toc --gpui
```

Web dashboard shows: mission health, operator workload, model cost tracking, delegation toggles, gate management, SSE live updates.

-

## Security

- **2026-12-01**: Automated security review complete
- **Status**: SECURE - Zero critical/high vulnerabilities
- **Findings**: 12 total (2 Medium, 4 Low, 6 Informational)
- **Scan badge**: `https://tfn.buenatura.org/api/security-badge`
- **Cyclic scanning**: Every release includes a pen test and security scan

-

## Design Principles

- **Carbon Fiber**: maximum clarity, minimum moving parts
- **YAGNI**: no third-party deps in template tooling (POSIX bash, Python 3 stdlib only)
- **On-demand skill access**: search armory catalog → load one skill → use → discard

-

## File Structure - Quick Reference

```
AGENTS.md              # Unit persona, chain of command, ECC rule
armory/                # Vendored offline ECC + catalog (read-only)
brain/                 # Squad doctrine, AARs, playbooks (task activity goes to the company second brain via brain-log)
missions/              # Per-deployment context
profiles/              # Six lean operator profiles
scripts/               # Unified CLI entry point (tfn + helpers)
docs/                  # Detailed documentation by topic
public/                # Website assets
```

See `docs/README.md` for the full documentation map.

-

## License

MIT License. See [LICENSE](LICENSE).

-

## For AI Agents

This README serves as a **human entry point**. AI agents should:

1. Read `AGENTS.md` at task start
2. Reference `docs/README.md` for the full documentation map
3. Use structured data from:
   - `brain/models.md` - model inventory
   - `armory/catalog.json` - skill catalog
   - `profiles/` - operator profiles
   - `docs/cli/brain-sync.md` - sync commands
   - `docs/quickstart/INSTALL.md` - install methods

All agents follow `AGENTS.md` doctrine: speak in clear operational sentences. Prefer verified artifacts over memory. Record friction in AARs, promote fixes only by Rule-of-Two. After every task, log it with exactly one command: `/workspace/second-brain/scripts/brain-log --bot <slug> --task "..." --ran-on "..." --result "..." --path "..."` (company second brain rule, Val0x, set 2026-11-28, updated 2026-12-10).
