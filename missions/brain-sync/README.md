---
type: documentation
tags: [brain-sync, user-guide, quickstart, documentation]
status: current
updated: 2026-12-02
source: "user stated in chat + task force analysis"
---

# Brain Sync: Quick Start Guide

Own your data. Your brain (AARs, missions, config) syncs to a remote Git host of your choice — GitHub, GitLab, Forgejo, Gitea, SSH, HTTP, or local filesystem.

## One-Minute Setup

```bash
# 1. Create your fork on GitHub (or GitLab, Forgejo, Gitea, etc.)
#    Fork: https://github.com/ValoLoco/task-force-null

# 2. Add your fork as a brain remote
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github

# 3. Push your brain
tfn brain push

# 4. Check status
tfn brain status
```

## Provider Quick Reference

| Provider | Example URL | Auth |
|----------|-------------|------|
| GitHub | `https://github.com/YOU/task-force-null.git` | PAT or SSH |
| GitLab | `https://gitlab.com/YOU/task-force-null.git` | PAT |
| Forgejo | `https://forgejo.org/YOU/task-force-null.git` | Token |
| Gitea | `https://gitea.com/YOU/task-force-null.git` | Token |
| SSH | `git@host:YOU/task-force-null.git` | SSH key |
| HTTP | `https://host:port/YOU/repo.git` | Basic/Bearer |
| Local | `/mnt/backups/tfn-brain.git` | None |

## Daily Workflow

```bash
# After deploying a mission (auto-commits to remote)
tfn deploy "my-mission"

# Or manually sync
tfn brain push
tfn brain pull
tfn brain status
```

## Cloud Trial (Lovable)

The website at `task-force-null.buenatura.org` can read your fork and show a TOC dashboard:

1. Connect your GitHub account in the website settings
2. The site reads your fork via GitHub API
3. View missions, AARs, and squad status in the browser
4. Add your own API keys (NIM, xAI, Anthropic, OpenAI) in Settings for paid tier

## Security

| Synced to Remote | Stays Local Only |
|-----------------|------------------|
| `brain/` (AARs, playbooks, doctrine) | API keys, tokens |
| `missions/` (mission state) | SSH private keys |
| `squad.env` (model bindings) | `.env` files |
| `tfn.yaml` (config) | `*.key`, `*.pem` |
| Remote URLs (not tokens) | `FieldManualVault_MD_2026-11.zip` |

## Commands

```
tfn brain remote add <name> <url> [--provider X]   Add a sync remote
tfn brain remote list                                List all remotes
tfn brain remote set-url <name> <url>                Change a remote URL
tfn brain remote remove <name>                       Remove a remote
tfn brain remote default <name>                      Set default remote
tfn brain config [key value]                         Configure auto-push/encrypt
tfn brain push [--remote X]                          Push brain to remote
tfn brain pull [--remote X]                          Pull brain from remote
tfn brain status [--remote X]                        Show sync status
tfn brain wizard                                     Interactive setup
tfn brain connect <url> [--name X]                   Legacy single-remote connect
```

## Support

- Provider setup: `missions/brain-sync/providers.md`
- Security model: `missions/brain-sync/security.md`
- CLI reference: `tfn brain --help`
