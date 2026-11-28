# Intel (bootstrap)

## Verified Findings

| ID | Finding | Source | Confidence | Updated |
|----|---------|--------|------------|---------|
| F-1 | Environment and harness verified: `pi` 1.6.1 (`/home/box/.local/bin/pi`); `pi-agents` 0.43.1 installed as `npm:pi-agents`; `./scripts/start.sh` resolves `setup-mission` (only that slug has `ACTIVE=1`); `brain/models.md` harness=`grok-bot` last updated 2026-11-27T10:28:49Z with local Inkling GGUF (`probe_ok`) and `nvidia_nim` (`env_present`). `llama-server` on `127.0.0.1:8080` returns health `ok` and serves `/workspace/local-llm/weights/Inkling-2-Mini-AD-IQ1_S.gguf`. Live server context is `--ctx-size 2048` (`n_ctx=2048`); inventory lists 32000. | `./scripts/start.sh`; `pi --version`; `pi list`; `/home/box/.pi/agent/npm/node_modules/pi-agents/package.json`; `curl http://127.0.0.1:8080/health` and `/v1/models`; `ps` (`pid` 793689); `brain/models.md` | verified | 2026-11-27T13:34:39Z |
| F-2 | Armory sync confirmed: `./scripts/sync-armory.sh --allow-offline` reached `https://github.com/affaan-m/ECC.git` and reported `Synced armory/ecc to affaan-m/ECC commit 4adeee6732a12d1540f49a4d50a38ce8c97f9a53`. `armory/ecc/PINNED_SHA` matches that SHA; no nested `.git` under `armory/ecc`. | `./scripts/sync-armory.sh --allow-offline`; `armory/ecc/PINNED_SHA` | verified | 2026-11-27T13:34:39Z |
| F-3 | Owner authorized Command to finish `setup-mission` autonomously on 2026-11-28 and did not state an objective. Command recorded first follow-on goals from the idle-goal rule in `brain/playbooks/autonomous-mode.md` without enabling `AUTONOMOUS_MODE` or changing delegation. | Owner message 2026-11-28; `brain/playbooks/autonomous-mode.md`; `brain/toc-config.md` | verified | 2026-11-28T07:53:13Z |

## Open Questions

| ID | Question | Owner | Blocking |
|----|----------|-------|----------|
| | | | |

## Closed Questions

| ID | Question | Owner | Resolution |
|----|----------|-------|------------|
| Q-1 | What is the user's first real mission objective? | command | Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify. Next work: close leftover `example-mission` T-2 (Medic QA template AAR), then a `repo-health` mission fixing the `verify.sh`/`test_setup.sh` false failure when local weights already exist and the detect-models context mismatch (inventory 32000 vs live `--ctx-size 2048`, risk R-2). |
| Q-2 | Preferred mission slug after bootstrap? | command | Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify. Next slugs (recorded only, not deployed or activated): `example-mission`, then `repo-health`. |

## Risk Register

| ID | Risk | Mitigation |
|----|------|------------|
| R-1 | Multiple missions with ACTIVE=1 | Only `setup-mission/squad.env` has ACTIVE=1 in template repo |
| R-2 | Live `llama-server` context (`--ctx-size 2048`) is smaller than `brain/models.md` inventory (`32000`) | Recorded under F-1; do not treat 32k context as live capacity until detect-models or the server is rechecked. Queued for `repo-health`. |

## User goals (fill on first run)

- **Stated objective:** Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify. Close leftover `example-mission` T-2 (Medic QA template AAR), then run a repo-health mission that fixes (1) the `verify.sh`/`test_setup.sh` false failure when local Inkling weights already exist and (2) the detect-models context mismatch (inventory lists 32000 tokens while live `llama-server` runs `--ctx-size 2048`, intel risk R-2).
- **Next mission slug(s):** `example-mission`, then `repo-health`. Recorded only; not deployed or activated. Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify.
- **Constraints:** No external comms, no prod deploys, no secrets in the repo, owner approval needed before anything leaves the box. Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify.
