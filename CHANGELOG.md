# Changelog

All notable changes to Task Force Null are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.4.0] - 2026-12-03

### Added

- Source-sync pipeline: `scripts/manifest.py`, `scripts/sync_template.py`, `template/manifest.json`, `template/SKILL.md`, `template/template.json`, and `.github/workflows/template-sync.yml` (regenerates `template/` on main pushes; draft PR, no Grok republish).
- Manifest polling and provisioning: `scripts/tfn-poll.sh`, `scripts/provision-taskforce.sh`, `scripts/test_source_sync.sh`, `tfn poll`, and `tfn provision` (fast-forward align and `.tfn-synced-hash` tracking).
- Operator avatar plumbing: `assets/operators/<slug>.png` convention, `avatars` manifest surface, `template.json` `avatars` map, and `assets/operators/README.md` (PNG binaries land in a follow-up commit).
- Brain Sync multi-provider CLI (`tfn brain` remotes, `missions/brain-sync/`) for fork-based user data.
- Field Manual Vault mission (`missions/field-manual-vault/`, `scripts/vault-install.sh`, `scripts/vault-search.py`).

### Changed

- `VERSION` set to `v0.4.0`; README documents Grok Bot template, three TOC surfaces, avatars, provision, and poll; armory wording uses **328 vendored skills** from the broader catalog where appropriate.
- Transparent logo in README; security and mission docs aligned with repo layout (no `docs/` or `public/` tree).

## [0.3.0] - 2026-12-01

### Added

- Mission Marketplace registry and `tfn mission` commands.
- Enhanced TOC web dashboard (`scripts/toc-web.py`, PR #17).
- Skill Genome auto-promotion engine (`scripts/skill-genome.py`, PR #18).
- Harness-agnostic Pi plugin runtime (PR #19).
- Autonomous mission loop with human-in-the-loop gates (PR #20).
- PACE playbook and mission template tiers (PR #15).
- Unified `tfn` CLI, armory catalog, Termux Pi installer, and verify hardening.
