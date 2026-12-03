# Task Force Null Documentation

This folder contains detailed documentation for each component. Start with [QUICKSTART.md](./quickstart/README.md).

## Quick Start
- **[QUICKSTART.md](./quickstart/README.md)** — Install, first mission, first deploy
- **[INSTALL.md](./quickstart/INSTALL.md)** — All install methods, flags, Termux, Windows
- **[TUTORIAL.md](./quickstart/TUTORIAL.md)** — Walkthrough: deploy `api-integration-mvp` end-to-end

## CLI Reference
- **[tfn CLI](./cli/tfn.md)** — All commands, flags, examples
- **[Brain Sync](./cli/brain-sync.md)** — `tfn brain remote/push/pull/status/config/wizard`, 7 providers
- **[Armory](./cli/armory.md)** — `tfn armory list/search/info/sync`, 8 repos, 656 skills
- **[Missions](./cli/missions.md)** — `tfn mission list/search/install/upgrade`, 8 pre-built missions
- **[Autonomous](./cli/autonomous.md)** — `AUTONOMOUS_MODE`, gates, `autonomous-loop.py`

## Missions
- **[Mission Format](./missions/format.md)** — `mission.yaml`, `mission.md`, `intel.md`, `board.md`, `squad.env.tmpl`
- **[Mission Marketplace](./missions/marketplace.md)** — 8 pre-built missions, how to add your own
- **[Field Manual Vault](./missions/vault.md)** — 6,472 US military publications, search, install

## Brain (AI Memory)
- **[Brain Index](./brain/index.md)** — `brain/` directory layout, how knowledge compounds
- **[Brain Sync](./brain/sync.md)** — Fork-based sync, provider setup, security model
- **[Rule-of-Two](./brain/rule-of-two.md)** — AAR → playbook promotion workflow
- **[DMAIC Loop](./brain/dmaic.md)** — Nightly improvement loop

## Architecture
- **[Operator Profiles](./architecture/profiles.md)** — Command, Lead, Recon, Builder, Medic QA, Comms
- **[Chain of Command](./architecture/chain-of-command.md)** — Who talks to whom, escalation
- **[Model Routing](./architecture/model-routing.md)** — Best-fit-first, model inventory
- **[TOC Dashboard](./architecture/toc.md)** — Local web dashboard, API endpoints, GPUI

## Security
- **[Security Scan](./security/scan.md)** — PENTEST_REPORT summary, badge URL
- **[Secrets Policy](./security/secrets.md)** — What never goes in git, keyring storage
- **[Verification](./security/verify.md)** — `scripts/verify.sh`, CI checks

## Reference
- **[File Structure](./reference/file-structure.md)** — Complete repo tree with purposes
- **[Design Principles](./reference/design-principles.md)** — Carbon Fiber, YAGNI, on-demand skills
- **[Special Forces Parallel](./reference/special-forces.md)** — MOS mapping, delegation model
- **[ECC Armory](./reference/ecc.md)** — Vendored ECC, offline use, read-only rules
