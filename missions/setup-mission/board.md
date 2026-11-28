# Task Board

| ID | Task | Owner | Status | Acceptance |
|----|------|-------|--------|------------|
| T-1 | Verify environment and harness | command | done | Harness named; setup or host paths confirmed |
| T-2 | Confirm armory sync | command | done | `sync-armory.sh --allow-offline` run or skip logged |
| T-3 | Populate model inventory | lead | done | `detect-models.sh --slug setup-mission` updates models |
| T-4 | Introduce operator roles to user | command | done | All six roles explained via Command only |
| T-5 | Capture user goals and next missions | command | done | Goals recorded in intel; next slug agreed |

## Done This Deployment

| ID | Task | Owner | Evidence |
|----|------|-------|----------|
| T-3 | Populate model inventory | lead | `./scripts/detect-models.sh --slug setup-mission` updated `brain/models.md` and `missions/setup-mission/squad.env` (harness: grok-bot) |
| T-1 | Verify environment and harness | command | `pi` 1.6.1 at `/home/box/.local/bin/pi`; `pi-agents` 0.43.1 via `pi list` (`npm:pi-agents`); `./scripts/start.sh` resolves `setup-mission` (only ACTIVE=1); `brain/models.md` harness=`grok-bot` (updated 2026-11-27T10:28:49Z); `llama-server` health `{"status":"ok"}` on `http://127.0.0.1:8080` serving `Inkling-2-Mini-AD-IQ1_S.gguf` (live `--ctx-size 2048` / `n_ctx=2048`; inventory lists 32000) |
| T-2 | Confirm armory sync | command | `./scripts/sync-armory.sh --allow-offline` reached upstream and left `armory/ecc/PINNED_SHA` at `4adeee6732a12d1540f49a4d50a38ce8c97f9a53`; no nested `.git` under `armory/ecc` |
| T-4 | Introduce operator roles to user | command | Command explained all six roles (`command`, `lead`, `recon`, `builder`, `medic-qa`, `comms`) to the owner in chat on 2026-11-27 at about 2:35 PM CET |
| T-5 | Capture user goals and next missions | command | Goals and next slugs recorded in `intel.md` as Command-defined under owner's autonomous go-ahead 2026-11-28; owner did not specify. Next: `example-mission`, then `repo-health`. Not deployed or activated. |
