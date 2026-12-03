---
type: research
tags: [brain-sync, git-providers, setup-guide, documentation]
status: current
updated: 2026-12-02
source: "user stated in chat + provider documentation verified by recon (see missions/brain-sync/intel.md)"
---

# Brain Sync: Provider Research

Supported remote providers for TFN brain sync (`tfn brain remote add`). Each provider has its own authentication model and URL format.

> **CLI status (verified against scripts/tfn.py):** the current build implements `tfn brain connect <url>`, `tfn brain push`, `tfn brain pull`, and `tfn brain status`. There is **no** `tfn brain remote add --provider <provider>` command yet. The `--provider` examples below are the target-CLI contract from the mission acceptance criteria; today use `tfn brain connect <url>` then `tfn brain push`. Provider authentication is applied at push time via the git credential helper (HTTPS) or SSH agent (SSH).

## Provider Reference Table

| Provider | URL Format | Auth Method | Token Type | Example |
|----------|-----------|-------------|------------|---------|
| GitHub | `https://github.com/USER/REPO.git` | Personal Access Token (PAT) or OAuth | `ghp_*` classic, `github_pat_*` fine-grained | `tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github` |
| GitLab | `https://gitlab.com/USER/REPO.git` | Personal Access Token | `glpat_*` | `tfn brain remote add myfork https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab` |
| Forgejo | `https://INSTANCE/USER/REPO.git` | Access Token | forgejo token | `tfn brain remote add myfork https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo` |
| Gitea | `https://INSTANCE/USER/REPO.git` | Access Token | gitea token | `tfn brain remote add myfork https://gitea.com/YOURUSER/task-force-null.git --provider gitea` |
| SSH | `git@HOST:USER/REPO.git` | SSH Key (ed25519/rsa) | SSH private key | `tfn brain remote add myfork git@github.com:YOURUSER/task-force-null.git --provider ssh` |
| HTTP(S) | `https://HOST:PORT/USER/REPO.git` | Basic Auth or Token | bearer/basic | `tfn brain remote add myfork https://HOST:PORT/USER/REPO.git --provider http` |
| Local | `/path/to/REPO.git` or `/path/to/REPO/` | None (filesystem) | none | `tfn brain remote add backup /mnt/backups/tfn-brain.git --provider local` |

## Provider-Specific Setup

### GitHub (github.com)

1. Fork `ValoLoco/task-force-null` at `github.com/YOURUSER/task-force-null`.
2. Go to Settings > Developer settings > Personal access tokens > Fine-grained tokens: https://github.com/settings/personal-access-tokens/new
3. Create a fine-grained token: repository access = your fork only, Repository permissions: Contents: Read and write (classic alternative: `repo` scope).
4. Add remote:
   ```bash
   tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github
   ```
   Working today:
   ```bash
   tfn brain connect https://github.com/YOURUSER/task-force-null.git
   tfn brain push
   ```
5. When pushing over HTTPS, Git prompts for username (your GitHub username) and password (paste the PAT). PATs work over HTTPS only, not SSH.
6. Optionally cache the token: `git config --global credential.helper cache` or install Git Credential Manager.

Token prefixes: classic `ghp_*`, fine-grained `github_pat_*`. Fine-grained expiry is mandatory (default 30 days, max 366 days); org-enforced tokens start in `pending` until approved.

### GitLab (gitlab.com)

1. Fork `ValoLoco/task-force-null` at `gitlab.com/YOURUSER/task-force-null`.
2. Go to User Settings > Access Tokens > Personal access tokens: https://gitlab.com/-/user_settings/personal_access_tokens
3. Create token with scopes: `read_repository` and `write_repository` (or `api` for both). Set expiry (max 365 days).
4. Add remote:
   ```bash
   tfn brain remote add myfork https://gitlab.com/YOURUSER/task-force-null.git --provider gitlab
   ```
   Working today:
   ```bash
   tfn brain connect https://gitlab.com/YOURUSER/task-force-null.git
   tfn brain push
   ```
5. When Git prompts, username = any non-blank string, password = the PAT. Token prefix: `glpat_*`. Token is shown once and cannot be redisplayed.

Self-hosted GitLab: replace `gitlab.com` with your instance host, e.g. `https://gitlab.example.com/-/user_settings/personal_access_tokens`.

### Forgejo (forgejo.org or self-hosted)

1. Create an account at `forgejo.org` or on your self-hosted instance.
2. Fork `ValoLoco/task-force-null`.
3. Go to Settings > Applications: https://INSTANCE/user/settings/applications (replace INSTANCE with your host, e.g. https://forgejo.org/user/settings/applications).
4. Generate a token with repository read/write access. Token is shown once.
5. Add remote:
   ```bash
   tfn brain remote add myfork https://forgejo.org/YOURUSER/task-force-null.git --provider forgejo
   ```
   Working today:
   ```bash
   tfn brain connect https://forgejo.org/YOURUSER/task-force-null.git
   tfn brain push
   ```

API fallback: `POST /users/:name/tokens` authenticated with BasicAuth (password). Some Forgejo versions 302-redirect `/user/settings/applications` (add a trailing slash) or route Generate token back to `/user/settings`.

### Gitea (gitea.com or self-hosted)

1. Create an account at `gitea.com` or on your self-hosted instance.
2. Fork `ValoLoco/task-force-null`.
3. Go to Settings > Applications > Manage Access Tokens: https://gitea.com/user/settings/applications (replace `gitea.com` with your instance host).
4. Generate a token with repository read + write scope. Token appears once in a toast and is not redisplayable.
5. Add remote:
   ```bash
   tfn brain remote add myfork https://gitea.com/YOURUSER/task-force-null.git --provider gitea
   ```
   Working today:
   ```bash
   tfn brain connect https://gitea.com/YOURUSER/task-force-null.git
   tfn brain push
   ```

Classic tokens are 40 hex characters; fine-grained `gitea_pat_*` tokens are enterprise-only.

### SSH (any git host)

1. Generate a key: `ssh-keygen -t ed25519 -C "tfn@yourhost"`.
2. Add `~/.ssh/id_ed25519.pub` to your git host account (GitHub: Settings > SSH and GPG keys).
3. Test the connection: `ssh -T git@HOST`.
4. Populate known_hosts if needed: `ssh-keyscan HOST >> ~/.ssh/known_hosts`.
5. Add remote:
   ```bash
   tfn brain remote add myfork git@github.com:YOURUSER/task-force-null.git --provider ssh
   ```
   Working today:
   ```bash
   tfn brain connect git@github.com:YOURUSER/task-force-null.git
   tfn brain push
   ```

SSH avoids token management but requires key setup on each machine and an SSH agent for passphrase-protected keys.

### HTTP(S) Generic

1. Ensure the git server allows HTTPS push.
2. Configure authentication: basic auth or bearer token via a git credential helper (preferred) or embed the token in the URL: `https://TOKEN@HOST:PORT/USER/REPO.git`.
3. Add remote:
   ```bash
   tfn brain remote add myfork https://HOST:PORT/USER/REPO.git --provider http
   ```
   Working today:
   ```bash
   tfn brain connect https://HOST:PORT/USER/REPO.git
   tfn brain push
   ```

Warning: embedding a token in the remote URL leaks it to `.git/config` and shell history. Use a credential helper instead.

### Local Filesystem (backups, network drives, USB)

1. Create or identify a local directory: `/mnt/backups/tfn-brain.git`.
2. Initialize as bare repo: `git init --bare /mnt/backups/tfn-brain.git`.
3. Add remote:
   ```bash
   tfn brain remote add backup /mnt/backups/tfn-brain.git --provider local
   ```
   Working today:
   ```bash
   tfn brain connect /mnt/backups/tfn-brain.git
   tfn brain push
   ```

No auth and no network required; works only on machines with filesystem access to the path.

## Authentication Methods per Provider

| Provider | HTTPS token | SSH key | Basic auth | Credential helper |
|----------|-------------|---------|------------|-------------------|
| GitHub | PAT (fine-grained recommended) | Yes | No | Yes |
| GitLab | PAT (`glpat_*`) | Yes | No | Yes |
| Forgejo | Access token | Yes | API BasicAuth | Yes |
| Gitea | Access token | Yes | No | Yes |
| SSH | No | Yes | No | No (ssh-agent) |
| HTTP(S) | Token or password | No | Yes | Yes |
| Local | No | No | No | No |

## Known Limitations and Quirks

- GitHub PATs authenticate HTTPS Git only; SSH remotes require an SSH key.
- GitHub fine-grained tokens default to 30-day expiry (max 366 days); org-enforced tokens require admin approval.
- GitLab PATs expire after at most 365 days; expiry is mandatory on GitLab 16+.
- Gitea tokens are shown once (toast); losing the token means generating a new one.
- Forgejo token UI path varies by version: Settings > Applications at `/user/settings/applications`; some versions redirect or mis-route the Generate token button.
- Embedding a token in `https://TOKEN@HOST/...` leaks it to `.git/config` and shell history.
- SSH first connect requires host-key verification; non-interactive sync fails until `known_hosts` contains the host.
- Local provider gives no offsite redundancy by itself and fails on permission-denied if the directory is not writable.
- `tfn brain remote add --provider` is not implemented in the current build (see CLI status box); use `tfn brain connect <url>`.

## Token Creation URLs

| Provider | Token Creation Page |
|----------|--------------------|
| GitHub | https://github.com/settings/personal-access-tokens/new |
| GitLab | https://gitlab.com/-/user_settings/personal_access_tokens |
| Forgejo | https://INSTANCE/user/settings/applications (e.g. https://forgejo.org/user/settings/applications) |
| Gitea | https://INSTANCE/user/settings/applications (e.g. https://gitea.com/user/settings/applications) |
| SSH | Host account SSH keys page (e.g. https://github.com/settings/keys) |
| HTTP(S) | Provider-specific; configure via git credential helper |
| Local | None |

## Example Workflow

```bash
# 1. Add your GitHub fork as the default remote (target CLI)
tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git --provider github

# Equivalent command that works in the current build:
tfn brain connect https://github.com/YOURUSER/task-force-null.git

# 2. Push your local brain (AARs, missions, config)
tfn brain push

# 3. On another machine, connect and pull
tfn brain connect https://github.com/YOURUSER/task-force-null.git
tfn brain pull

# 4. Check sync status
tfn brain status
```

## Next Actions

1. Create your fork on your chosen provider.
2. Generate the appropriate token/key at the token creation URL above.
3. Run `tfn brain connect <url>` (or `tfn brain remote add <name> <url> --provider <provider>` once implemented).
4. Run `tfn brain push`.
5. On other machines, run `tfn brain pull`.
