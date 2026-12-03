# Brain Sync — Fork-Based State Sync

Your TFN brain (`brain/`, `missions/`, `squad.env`, `tfn.yaml`, `sync-config.json`) syncs to a Git remote **you control**. Secrets (API keys, SSH keys) never leave your machine.

## Providers (7)

| Provider | URL Format | Auth | Example |
|----------|-----------|------|---------|
| GitHub | `github.com/YOU/repo.git` | PAT or SSH | `git@github.com:YOU/task-force-null.git` |
| GitLab | `gitlab.com/YOU/repo.git` | PAT | `https://gitlab.com/YOU/task-force-null.git` |
| Forgejo | `forgejo.org/YOU/repo.git` | Token | `https://forgejo.org/YOU/task-force-null.git` |
| Gitea | `gitea.com/YOU/repo.git` | Token | `https://gitea.com/YOU/task-force-null.git` |
| SSH | `user@host:/path/repo.git` | SSH key | `git@myserver:~/task-force-null.git` |
| HTTP(S) | `https://host/repo.git` | Basic/Bearer | `https://git.myserver.com/repo.git` |
| Local | `/path/to/repo` | None | `/mnt/backups/tfn-brain.git` |

## Commands

```bash
# Add a remote (auto-detects provider from URL)
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github

# List remotes
tfn brain remote list

# Set default remote
tfn brain remote default myfork

# Push brain to remote
tfn brain push

# Pull from remote
tfn brain pull

# Check status
tfn brain status

# Interactive setup
tfn brain wizard

# Configure auto-push/encrypt
tfn brain config auto_push true
tfn brain config encrypt true
```

## What Syncs (git-tracked)

```
brain/              # Doctrine, AARs, playbooks, models.md
missions/           # Mission folders (board.md, intel.md, squad.env.tmpl)
squad.env           # Active mission env (no secrets)
tfn.yaml            # CLI config (no secrets)
sync-config.json    # Brain sync remotes + settings (no secrets)
```

## What Never Syncs (local-only)

- `~/.config/tfn/cloud.json` — OAuth tokens (encrypted, OS keyring)
- SSH keys, API keys, GPG keys
- Any `.env` files with secrets

## Security Model

- Provider auth tokens stored in OS keyring, never in git
- Remote URL and settings stored in `sync-config.json` (no tokens)
- Push/pull are git operations over your chosen transport
- You own the fork; cloud reads your fork via API (optional)

## Full Guide

See `missions/brain-sync/README.md` — complete quick start guide with provider setup steps, token creation URLs, and example commands.
