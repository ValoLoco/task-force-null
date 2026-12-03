# Intel: Brain Sync Provider Research

Task: t_ba3b0c42 (Brain Sync: Provider Research: GitHub, GitLab, Forgejo, Gitea, SSH, HTTP, local)
Assignee: tfn-recon
Recon complete: yes

## Verified Findings

| ID | Finding | Source | Timestamp (UTC) | Confidence | Risks | Open Questions |
|----|---------|--------|-----------------|------------|-------|----------------|
| F-1 | GitHub: create PAT at https://github.com/settings/personal-access-tokens/new. Fine-grained token (github_pat_*) recommended: repo selection = the fork, Repository permissions Contents: Read and write. Classic token (ghp_*) needs `repo` scope. PATs authenticate Git over HTTPS only, not SSH. Token shown once. | docs.github.com: Managing your personal access tokens; About authentication to GitHub; GitHub credential types reference | 2026-12-02T11:37:14Z | verified | Wrong repo selection or missing Contents:write blocks push; org-enforced fine-grained tokens sit in pending state until admin approval; fine-grained expiry default 30 days, max 366 days | none |
| F-2 | GitLab: create PAT at https://gitlab.com/-/user_settings/personal_access_tokens. Scopes read_repository (pull) + write_repository (push), or `api` for both. Prefix glpat_*. Username: any non-blank string; password: the token, over HTTPS. Token shown once; cannot be redisplayed. Expiry required, max 365 days by default (GitLab 16+). Self-hosted: replace gitlab.com with instance host. | docs.gitlab.com/user/profile/personal_access_tokens; Access token scopes | 2026-12-02T11:37:14Z | verified | Token expires after max 365 days and push fails; `write_repository` does not authenticate API, only Git-over-HTTP | none |
| F-3 | Forgejo: token UI at Settings -> Applications, https://INSTANCE/user/settings/applications (e.g. https://forgejo.org/user/settings/applications), then Generate token. API fallback: POST /users/:name/tokens authenticated with BasicAuth (password). Token shown once. | forgejo.org/docs/latest/user/api-usage; Codeberg access-token doc (Forgejo-based); Forgejo issues #7404, #7831 | 2026-12-02T11:37:14Z | verified | Some Forgejo versions 302-redirect /user/settings/applications (trailing slash workaround) or route Generate token back to /user/settings; SaaS forgejo.org token UI not directly confirmed | Confirm forgejo.org SaaS exposes token UI; instance version differences |
| F-4 | Gitea: token UI at Settings -> Applications, https://gitea.com/user/settings/applications ("Manage Access Tokens" -> Generate Token). Scopes: repository read + write. Token shown once in a toast, not redisplayable. Classic tokens are 40 hex chars; fine-grained gitea_pat_* is enterprise-only. Self-hosted: replace gitea.com with instance host. | docs.gitea.com/development/api-usage | 2026-12-02T11:37:14Z | verified | Token lost forever if not copied immediately; fine-grained tokens require enterprise license | none |
| F-5 | SSH: generate ssh-keygen -t ed25519 -C "tfn@host"; add ~/.ssh/id_ed25519.pub to the git host account (GitHub: Settings -> SSH and GPG keys); test ssh -T git@HOST; known_hosts populated on first successful connect. URL format: git@HOST:USER/REPO.git. | Local SSH standard practice; git remote over SSH | 2026-12-02T11:37:14Z | verified | Host-key mismatch or missing known_hosts entry blocks non-interactive sync; SSH agent forwarding needed on some hosts | none |
| F-6 | HTTP(S): URL https://HOST:PORT/USER/REPO.git with basic auth or bearer token via git credential helper, or token embedded in URL (https://TOKEN@HOST/...). Embedding the token leaks it to .git/config and shell history; prefer a credential helper. | Git credential practice; GitLab docs (token as password over HTTPS) | 2026-12-02T11:37:14Z | verified | Credential leakage via URL in remote config and shell history; basic auth rejected by hosts that require tokens | none |
| F-7 | Local filesystem: git init --bare /path/to/REPO.git (or init a normal repo); no auth, no network, filesystem access only. URL format: /path/to/REPO.git. | git standard | 2026-12-02T11:37:14Z | verified | No offsite redundancy by itself; permission denied if the target directory is not writable | none |
| F-8 | CLI status: scripts/tfn.py implements `tfn brain connect <url>`, `tfn brain push`, `tfn brain pull`, `tfn brain status`. There is NO `tfn brain remote add --provider <provider>` command in the current build. | scripts/tfn.py argparse, lines 1443-1450 (verified by grep) | 2026-12-02T11:37:14Z | verified | providers.md `tfn brain remote add --provider` examples are target-CLI contract, not runnable today; builder must not promise the --provider flag | When will remote add be implemented; keep fork-centric connect or support arbitrary remotes |

## Risk Register

| ID | Risk | Mitigation |
|----|------|------------|
| R-1 | `tfn brain remote add --provider <provider>` does not exist in scripts/tfn.py; example commands in providers.md will fail if run as-is. | Document `tfn brain connect <url>` as the working command today; provider authentication applies at push time via credential helper (HTTPS) or SSH agent (SSH). |
| R-2 | Forgejo/Gitea self-hosted token URL requires replacing the domain with the instance hostname; some Forgejo versions redirect /user/settings/applications. | Tell users to substitute their instance host; add trailing slash if the page 302s. |
| R-3 | Token expiry: GitHub fine-grained default 30 days (max 366); GitLab max 365 days, required. Expired token = push fails silently. | Rotate before expiry; check `tfn brain status` after push failures. |
| R-4 | SSH known_hosts: first connect prompts host-key verification; non-interactive sync fails until populated. | Run `ssh-keyscan HOST >> ~/.ssh/known_hosts` or accept host key interactively once. |
| R-5 | Token embedded in remote URL leaks to .git/config and shell history. | Use a credential helper (Git Credential Manager) or `git credential` store; never commit a URL containing a token. |

## Open Questions

| ID | Question | Owner | Blocking |
|----|----------|-------|----------|
| Q-1 | Implement `tfn brain remote add --provider <provider>` as specified, or keep fork-centric `tfn brain connect <url>`? | Lead | no |
| Q-2 | Encrypt tokens at rest (age/GPG) before storing in the OS credential store? | Lead | no |
| Q-3 | What self-hosted Forgejo/Gitea instance URLs will the team use? | command | no |

## Sources

- GitHub PAT management: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- GitHub auth/credential types: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github
- GitLab personal access tokens: https://docs.gitlab.com/user/profile/personal_access_tokens/
- GitLab token scopes: https://docs.gitlab.com/security/tokens/access_token_scopes/
- Forgejo API usage: https://forgejo.org/docs/latest/user/api-usage/
- Gitea API usage: https://docs.gitea.com/development/api-usage/
- CLI source: scripts/tfn.py (brain subcommands: connect, push, pull, status)
