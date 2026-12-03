# Brain Sync Security Model

## What's in Git (synced to remote)

| Item | Synced? | Notes |
|------|---------|-------|
| `brain/` directory | Yes | Doctrine, AARs, playbooks, models.md, sync-config.json |
| `missions/` directory | Yes | Mission context, board.md, intel.md, squad.env |
| `squad.env` | Yes | Environment variables (API keys masked in setup; no raw secrets) |
| `tfn.yaml` | Yes | Squad configuration (no secrets) |
| `brain/sync-config.json` | Yes | Remote URLs and provider config (no tokens) |

## What stays Local-Only (never committed)

| Item | Local-only? | Reason |
|------|-------------|--------|
| `.env` | Yes | API keys and secrets stay on your machine; see `.env.example` for template |
| `.key` | Yes | Private keys / SSH keys never synced |
| `.pem` | Yes | Certificate/key files never synced |
| `secrets/` | Yes | Any secrets directory never synced |
| `FieldManualVault_MD_2026-11.zip` | Yes | Large binary vault, not part of brain sync |
| `armory/ecc/` | Yes | Vendored ECC is read-only reference, never synced |
| `build/`, `dist/` | Yes | Build artifacts, regenerated locally |
| `node_modules/` | Yes | Dependencies, installed locally |
| `.git/` | Yes | Git metadata, not part of brain sync |

## .gitignore coverage

The following patterns are enforced in `.gitignore` to prevent accidental commits:

- `.env`, `.env.*` (except `.env.example`)
- `*.key` — private key files
- `*.pem` — certificate/key files
- `secrets/` and `secrets/*` — any secrets directory
- `FieldManualVault_MD_2026-11.zip` — Field Manual Vault archive

## Encryption

Set `encrypt true` via `tfn brain config encrypt true` to encrypt brain contents before pushing. Requires GPG or age keys configured locally. The remote host never sees plaintext.

## Token handling

- `brain/sync-config.json` stores remote URLs and provider names only — no authentication tokens.
- For HTTPS remotes, use a personal access token in the URL (`https://TOKEN@github.com/...`) or configure SSH keys; tokens are never stored in the config file.
- `squad.env` contains model bindings and mission config only; no API keys.

## Verification checklist

- [ ] No secrets in any committed file (verified via git history scan)
- [ ] `squad.env` and `tfn.yaml` contain configuration only, no secrets
- [ ] `brain/sync-config.json` contains no tokens
- [ ] `.gitignore` covers `.env`, `*.key`, `*.pem`, `secrets/`, `FieldManualVault_MD_2026-11.zip`
- [ ] Push/pull round-trip preserves all brain content
- [ ] `tfn doctor --security` passes (0 critical, 0 high)
- [ ] `scripts/verify.sh` passes (excluding pre-existing failures)