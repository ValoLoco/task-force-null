# Source sync, manifest, poll, and provision

Published Grok template: [Task Force Null Command](https://x.ai/bot/zBFQAAO1GAvF30CG0mr6I)

## Pipeline

1. `scripts/manifest.py` fingerprints fixed surfaces and writes `template/manifest.json`.
2. `scripts/sync_template.py` refreshes `template/SKILL.md`, `template/template.json`, and the manifest.
3. `.github/workflows/template-sync.yml` runs on `main` pushes, regenerates, and opens or updates draft PR `bot/template-sync` when `template/` drifts. Pushes that change only `template/` are ignored to prevent sync loops. The workflow never republishes the Grok template.

## Manifest format

Committed `template/manifest.json` uses schema version 1 with exactly:

| Field | Meaning |
|-------|---------|
| `schema` | Always `1` |
| `hash` | First 12 hex chars of a stable SHA-256 over surface fingerprints |
| `generated` | ISO timestamp in `Europe/Madrid` |
| `version` | Contents of repo `VERSION` |
| `surfaces` | Sorted surface names that changed since the previous manifest hash |

Example (illustrative):

```json
{
  "generated": "2026-12-02T19:30:00+01:00",
  "hash": "a1b2c3d4e5f6",
  "schema": 1,
  "surfaces": ["scripts", "playbooks"],
  "version": "v0.3.0"
}
```

Surface roots: `profiles`, `playbooks`, `skills`, `scripts`, `missions`, `armory` (catalog and pins only), `vault`, `toc`, `docs`.

Internal fingerprints live in `template/.manifest-state.json` (not part of the public manifest schema).

## Poll

```bash
./scripts/tfn-poll.sh                  # fetch manifest from raw main URL
./scripts/tfn-poll.sh --local template/manifest.json
./scripts/tfn poll --pull                # via tfn.py
```

Prints `UP_TO_DATE` or `CHANGED <surfaces>`. With `--pull`, runs a fast-forward-only `git pull` and updates `.tfn-synced-hash`.

## Provisioning entry point

Single path for new task forces and for the getting-started skill:

```bash
./scripts/provision-taskforce.sh <taskforce-name> [--repo-dir DIR] [--dry-run]
./scripts/tfn provision <taskforce-name> [--repo-dir DIR] [--dry-run]
```

The script ensures a checkout, runs `tfn poll --pull` once, writes `.tfn-synced-hash` and `.tfn-taskforce.json`, and prints `ALIGNED <hash>` or exits with `MISALIGNED <reason>`.

Existing task forces should schedule `tfn poll` and use `--pull` only when the remote hash moves.