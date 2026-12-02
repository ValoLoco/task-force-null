---
type: research
tags: [brain-sync, git-providers, setup-guide, documentation]
status: current
updated: 2026-12-02
source: "user stated in chat + provider documentation"
---

# Brain Sync: Provider Research

Supported remote providers for TFN brain sync (`tfn brain remote add`). Each provider has its own authentication model and URL format.

## Provider Reference Table

| Provider | URL Format | Auth Method | Token Type | Example |
|----------|-----------|-------------|------------|---------|
| GitHub | `https://github.com/USER/REPO.git` | Personal Access Token (PAT) or OAuth | `ghp_*` or OAuth token | `tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github` |
| GitLab | `https://gitlab.com/USER/REPO.git` | Personal Access Token | `glpat_*` | `tfn brain remote add myfork https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab` |
| Forgejo | `https://forgejo.org/USER/REPO.git` | Access Token | forgejo token | `tfn brain remote add myfork https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo` |
| Gitea | `https://gitea.com/USER/REPO.git` | Access Token | gitea token | `tfn brain remote add myfork https://gitea.com/YOURUSER/task-force-null.git --provider gitea` |
| SSH | `git@HOST:USER/REPO.git` | SSH Key (ed25519/rsa) | SSH private key | `tfn brain remote add myfork git@github.com:YOURUSER/task-force-null.git --provider ssh` |
| HTTP(S) | `https://HOST:PORT/USER/REPO.git` | Basic Auth or Token | bearer/basic | `tfn brain remote add myfork https://HOST:PORT/USER/REPO.git --provider http` |
| Local | `/path/to/REPO.git` or `/path/to/REPO/` | None (filesystem) | none | `tfn brain remote add backup /mnt/backups/tfn-brain.git --provider local` |

## Provider-Specific Setup

### GitHub

1. Create a fork of `ValoLoco/task-force-null` at `github.com/YOURUSER/task-force-null`
2. Go to Settings → Developer settings → Personal access tokens → Fine-grained tokens
3. Create token with: `Contents: read+write`, `Metadata: read`
4. Add remote:
   ```bash
   tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github
   ```
5. When pushing, use the PAT as the password (or configure credential helper)

### GitLab

1. Fork `ValoLoco/task-force-null` at `gitlab.com/YOURUSER/task-force-null`
2. Go to User Settings → Access Tokens
3. Create token with: `read_repository`, `write_repository`
4. Add remote:
   ```bash
   tfn brain remote add myfork https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab
   ```

### Forgejo (forgejo.org or self-hosted)

1. Create account at `forgejo.org` or self-hosted instance
2. Fork `ValoLoco/task-force-null`
3. Go to Settings → Access Tokens
4. Create token with write access
5. Add remote:
   ```bash
   tfn brain remote add myfork https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo
   ```

### Gitea (gitea.com or self-hosted)

1. Create account at `gitea.com` or self-hosted instance
2. Fork `ValoLoco/task-force-null`
3. Go to Settings → Access Tokens
4. Create token with repository write access
5. Add remote:
   ```bash
   tfn brain remote add myfork https://gitea.com/YOURUSER/task-force-null.git --provider gitea
   ```

### SSH (any git host)

1. Generate SSH key: `ssh-keygen -t ed25519 -C "tfn@yourhost"`
2. Add public key to your git host account
3. Test connection: `ssh -T git@HOST`
4. Add remote:
   ```bash
   tfn brain remote add myfork git@github.com:YOURUSER/task-force-null.git --provider ssh
   ```

### HTTP(S) Generic

1. Ensure the git server allows HTTP(S) push
2. Configure authentication (basic auth or bearer token) via credential helper
3. Add remote:
   ```bash
   tfn brain remote add myfork https://HOST:PORT/USER/REPO.git --provider http
   ```

### Local Filesystem (backups, network drives, USB)

1. Create or identify a local directory: `/mnt/backups/tfn-brain.git`
2. Initialize as bare repo: `git init --bare /mnt/backups/tfn-brain.git`
3. Add remote:
   ```bash
   tfn brain remote add backup /mnt/backups/tfn-brain.git --provider local
   ```

## Authentication Notes

- **Tokens never go in git.** Store them in your OS keyring or use `git credential` helpers.
- **GitHub fine-grained PATs** are preferred over classic PATs — they allow repo-scoped permissions.
- **SSH keys** avoid token management entirely but require key setup on each machine.
- **Local provider** requires no auth but only works on machines with filesystem access.

## Token Creation URLs

| Provider | Token Creation Page |
|----------|--------------------|
| GitHub | https://github.com/settings/personal-access-tokens/new |
| GitLab | https://gitlab.com/-/user_settings/personal_access_tokens |
| Forgejo | https://forgejo.org/user/settings/access_tokens |
| Gitea | https://gitea.com/user/settings/access_tokens |

## Example Workflow

```bash
# 1. Add your GitHub fork as the default remote
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github

# 2. Push your local brain (AARs, missions, config)
tfn brain push

# 3. On another machine, clone and pull
tfn brain pull

# 4. Check sync status
tfn brain status
```

## Security Model

| What's Synced | Where | Secret? |
|--------------|-------|---------|
| `brain/` (AARs, playbooks, models.md, doctrine) | Git remote | No |
| `missions/` (active mission state) | Git remote | No |
| `squad.env` (model bindings, not secrets) | Git remote | No (no API keys) |
| `tfn.yaml` (config) | Git remote | No |
| API keys, tokens, passwords | OS keyring / local only | **Yes — never in git** |
| `brain/sync-config.json` (remote URLs only) | Git remote | No (URLs are public) |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Push rejected (non-fast-forward) | Run `tfn brain pull --remote <name>` first, then push again |
| Authentication failed | Check your PAT/token hasn't expired; regenerate if needed |
| Remote not found | Verify the URL and that you have access to the repo |
| "Not a git repository" | Ensure the remote URL points to a valid git repository |
| Local provider: permission denied | Ensure you have write access to the target directory |

## Next Actions

1. Create your fork on your chosen provider
2. Generate the appropriate token/key
3. Run `tfn brain remote add <name> <url> --provider <provider>`
4. Run `tfn brain push`
5. On other machines, run `tfn brain pull`