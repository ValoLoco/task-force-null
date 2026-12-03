# Quick Start — Task Force Null

Get TFN running in under 5 minutes.

## Step 1 — Install (one line)

### Linux / macOS / Windows Git Bash / WSL
```bash
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.sh | bash
```

### Termux (Android)
```bash
curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install-termux-pi.sh | sh
```

### Windows PowerShell
```powershell
irm https://raw.githubusercontent.com/ValoLoco/task-force-null/main/scripts/install.ps1 | iex
```

**Install flags** (append after `| bash`):

| Flag | Purpose |
|------|---------|
| `--mission-slug SLUG` | Mission folder name (default: `setup-mission`) |
| `--harness NAME` | `hermes` \| `pi` \| `claude` \| `grok-bot` \| `cursor` \| `generic` |
| `--non-interactive` | No prompts; use env/flags only |
| `--skip-llm` | Skip local LLM install |
| `--dry-run` | Print actions without executing |

## Step 2 — Verify your install
```bash
cd task-force-null
./scripts/tfn doctor
./scripts/tfn version
```
`doctor` checks harness, armory, models, missions, and updates. Fix anything it flags before proceeding.

## Step 3 — Deploy your first mission
```bash
# List available missions
./scripts/tfn mission list

# Install a mission (creates missions/<slug>/)
./scripts/tfn mission install api-integration-mvp

# Deploy the mission squad
./scripts/tfn deploy my-project "Ship the API integration MVP"

# Start the squad
./scripts/tfn start my-project

# Open the TOC dashboard
./scripts/tfn toc --web
```

## Step 4 — Command your squad
You talk to **Command** only. Lead, Recon, Builder, Medic QA, and Comms coordinate internally.

```bash
# Mission deploy order
./scripts/tfn deploy my-project "Build the landing page"

# Check status
./scripts/toc.sh

# Record an after-action review
./scripts/aar.sh "Outcome" "Friction" "Fix"
```

## Step 5 — Sync your brain (optional)
Push your `brain/`, `missions/`, and config to your own fork:

```bash
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github
tfn brain push
tfn brain status
```

---

## Common Install Options

| Scenario | Command |
|----------|---------|
| CI-friendly, no prompts | `curl … | bash -s -- --non-interactive --skip-llm` |
| Custom mission folder | `curl … | bash -s -- --mission-slug my-squad` |
| With Pi Coding Agent | `curl … | bash -s -- --harness pi --install-harness pi` |
| Skip LLM (cloud models only) | `curl … | bash -s -- --skip-llm` |

## Next Steps

- **[CLI Reference](./cli/tfn.md)** — All `tfn` commands
- **[Missions](./missions/format.md)** — Mission format and marketplace
- **[Brain Sync](./brain/sync.md)** — Fork-based sync across machines
- **[File Structure](./reference/file-structure.md)** — Complete repo tree
