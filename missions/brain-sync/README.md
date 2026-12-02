# Brain Sync — Quick Start & Provider Setup

Brain sync keeps your TFN squad state (`brain/`, `missions/`, `squad.env`, `tfn.yaml`) in a remote Git repository you control. It is fork-based: you push your local brain to your own fork, and pull from it on other machines. Nothing leaves your environment unless you push it.

## Quick Start

From the TFN repo root:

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

## Provider Setup Instructions

### GitHub

```bash
./scripts/tfn brain remote add github-backup https://github.com/YOURUSER/task-force-null.git --provider github
./scripts/tfn brain push
```

Use HTTPS with a personal access token, or SSH with `git@github.com:USER/task-force-null.git`.

### GitLab

```bash
./scripts/tfn brain remote add gitlab-backup https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab
./scripts/tfn brain push
```

### Forgejo

```bash
./scripts/tfn brain remote add forgejo-backup https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo
./scripts/tfn brain push
```

### Gitea

```bash
./scripts/tfn brain remote add gitea-backup https://gitea.com/YOURUSER/task-force-null.git --provider gitea
./scripts/tfn brain push
```

### SSH (any Git host)

```bash
./scripts/tfn brain remote add ssh-backup git@git.example.com:USER/task-force-null.git --provider ssh
./scripts/tfn brain push
```

### HTTP(S) (any Git host)

```bash
./scripts/tfn brain remote add http-backup https://git.example.com/USER/task-force-null.git --provider http
./scripts/tfn brain push
```

### Local filesystem (air-gapped or same-machine backup)

```bash
./scripts/tfn brain remote add local-backup /home/YOURUSER/backups/task-force-null.git --provider local
./scripts/tfn brain push
```

### Interactive wizard

```bash
./scripts/tfn brain wizard
```

## Config Options

```bash
# Enable auto-push after every change
./scripts/tfn brain config auto-push true

# Enable encryption at rest (requires GPG setup)
./scripts/tfn brain config encrypt true

# View current config
./scripts/tfn brain config
```

## Security Model

### What is synced (pushed to remote)

| Item | Synced? | Notes |
|------|---------|-------|
| `brain/` directory | Yes | Doctrine, AARs, playbooks, models.md, sync-config.json |
| `missions/` directory | Yes | Mission context, board.md, intel.md, squad.env |
| `squad.env` | Yes | Environment variables (API keys masked in setup) |
| `tfn.yaml` | Yes | Squad configuration |

### What stays local-only

| Item | Local-only? | Reason |
|------|-------------|--------|
| `.env` | Yes | Never committed; API keys and secrets stay on your machine |
| `armory/ecc/` | Yes | Vendored ECC is read-only reference, never synced |
| `build/`, `dist/` | Yes | Build artifacts, regenerated locally |
| `node_modules/` | Yes | Dependencies, installed locally |
| `.git/` | Yes | Git metadata, not part of brain sync |

### Encryption

Set `encrypt true` to encrypt brain contents before pushing. Requires GPG or age keys configured locally. The remote host never sees plaintext.

### Cloud trial vs self-hosted

| Option | Where it runs | Cost | Best for |
|--------|--------------|------|----------|
| **Managed Mission Control** | `task-force-null.buenatura.org` | Free trial, paid tiers | Multi-squad, team collaboration, no ops |
| **Self-hosted TOC** | Your machine, `tfn toc --web` | Free | Full control, offline-capable, zero cost |
| **Air-gapped local** | Local filesystem remote | Free | Highly sensitive environments, no network |

Both use the same `tfn` CLI and squad template. Switch between them at any time.

## Troubleshooting

### No remote configured

```
Error: No remote configured. Add one: tfn brain remote add <name> <url>
```

Fix: Run `./scripts/tfn brain remote add myfork <URL> --provider <provider>`.

### Push rejected (non-fast-forward)

```
Error: Failed to push to remote 'myfork'
```

Fix: Run `./scripts/tfn brain pull --remote myfork` first to merge remote changes, then push again.

### Pull conflict

Fix: Resolve conflicts in `brain/sync-config.json` or mission files, then commit and push.

### Git not found

Fix: Install Git (`apt-get install git`, `brew install git`, or `winget install Git.Git`).

### Provider auto-detect fails

Fix: Specify provider explicitly: `--provider github|gitlab|forgejo|gitea|ssh|http|local`.

### Authentication fails (GitHub/GitLab/Forgejo/Gitea)

Fix: Use a personal access token instead of your password, or configure SSH keys. For HTTPS:
```
https://TOKEN@github.com/YOURUSER/task-force-null.git
```

### Local remote path does not exist

Fix: Create the directory first, or initialize it as a bare repo:
```
git init --bare /path/to/backup.git
```

## Related Commands

| Command | Purpose |
|---------|---------|
| `tfn brain remote add` | Add a sync remote |
| `tfn brain remote list` | List configured remotes |
| `tfn brain remote set-url` | Change a remote URL |
| `tfn brain remote default` | Set default remote |
| `tfn brain push` | Push local brain to remote |
| `tfn brain pull` | Pull remote brain to local |
| `tfn brain status` | Show sync status |
| `tfn brain config` | View/edit sync options |
| `tfn brain wizard` | Interactive setup wizard |
