# tfn CLI Reference

Single command entry point: `./scripts/tfn <command> [args]`

## Core Commands

| Command | Description |
|---------|-------------|
| `tfn version` | Show version + git commit hash |
| `tfn --version`, `tfn -V` | Print the `VERSION` file only |
| `tfn doctor` | Health check (harness, armory, models, missions, updates) |
| `tfn update [--check\|--apply]` | Check for / apply GitHub updates |
| `tfn sync` | Sync armory from GitHub (ECC + vendored) |
| `tfn verify` | Run verification suite |

## Link

`tfn link` hands off to `tfn-link` on `PATH`. The pairing key is chosen in this order: `--key <KEY>` or `-k <KEY>` (also `--key=<KEY>` and `-k<KEY>`), then a non-empty `TFN_LINK_KEY`, then one stdin line when stdin is not a terminal. Each value is trimmed (trailing CR and surrounding whitespace removed). An empty or whitespace-only value counts as not provided and falls through to the next source. A blank stdin line leaves the key unset.

When a non-empty `--key` or `-k` is present, `tfn` exports the trimmed value as `TFN_LINK_KEY` and runs `tfn-link link` with the other arguments. The key flag and the key value are not passed on argv. Stderr gets one line: `hint: set TFN_LINK_KEY instead of --key; command-line keys are visible in the process list`.

`status`, `stop`, `-h`, `--help`, `-V`, and `--version` do not read stdin. A missing `tfn-link` exits 127.

| Command | Runs |
|---------|------|
| `tfn link` | `tfn-link link` |
| `tfn link --key <KEY>` | `tfn-link link` with `TFN_LINK_KEY` set |
| `tfn link status` | `tfn-link status` |
| `tfn link stop` | `tfn-link stop` |

## Mission Commands

| Command | Description |
|---------|-------------|
| `tfn mission list` | List all available missions |
| `tfn mission search <query>` | Search missions by keyword |
| `tfn mission show <slug>` | Show mission details |
| `tfn mission install <slug>` | Install mission to `missions/<slug>/` |
| `tfn mission upgrade [slug]` | Upgrade installed missions |
| `tfn deploy <slug> <objective>` | Deploy new mission squad |
| `tfn start [slug]` | Start squad for mission |

## Brain Sync

| Command | Description |
|---------|-------------|
| `tfn brain remote add <name> <url> --provider X` | Add a brain remote |
| `tfn brain remote list` | List configured remotes |
| `tfn brain remote set-url <name> <url>` | Change remote URL |
| `tfn brain remote remove <name>` | Remove a remote |
| `tfn brain remote default <name>` | Set default remote |
| `tfn brain push [--remote X]` | Push brain to remote |
| `tfn brain pull [--remote X]` | Pull brain from remote |
| `tfn brain status [--remote X]` | Show sync status |
| `tfn brain config [key value]` | Configure auto-push/encrypt |
| `tfn brain wizard` | Interactive setup |
| `tfn brain connect <url>` | Legacy connect |

Providers: GitHub, GitLab, Forgejo, Gitea, SSH, HTTP(S), local.

## Armory (Skills)

| Command | Description |
|---------|-------------|
| `tfn armory list` | List all skill repos |
| `tfn armory search <query>` | Search across all skills |
| `tfn armory info <repo>` | Show repo details |
| `tfn armory sync <repo>` | Sync specific repo |

## TOC Dashboard

| Command | Description |
|---------|-------------|
| `tfn toc` | Text dashboard (terminal) |
| `tfn toc --web` | Web dashboard at `http://127.0.0.1:8765` |
| `tfn toc --gpui` | Native GPUI desktop app (Rust/Cargo required) |

## Autonomous Mode

| Command | Description |
|---------|-------------|
| `tfn autonomous start` | Start autonomous loop |
| `tfn autonomous stop` | Stop autonomous loop |
| `tfn autonomous status` | Show current state |

Set `AUTONOMOUS_MODE=true` in `brain/toc-config.md` or active `squad.env`.

## Examples

```bash
# Health check
./scripts/tfn doctor

# Install a mission and deploy
./scripts/tfn mission install security-audit
./scripts/tfn deploy my-audit "Run comprehensive security review"

# Sync brain to your fork
tfn brain remote add myfork https://github.com/YOU/task-force-null.git --provider github
tfn brain push

# Search skills
./scripts/tfn armory search "tdd"

# Open web dashboard
./scripts/tfn toc --web
```
