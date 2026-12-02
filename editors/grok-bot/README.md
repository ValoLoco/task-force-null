# Task Force Null Commander - Grok Bot

Publish-ready "Task Force Null Command" template for the Grok Bot marketplace. One-click install spawns the 6-bot TOC group, documents Pi Coding Agent install, and declares standing routines (TOC Status Check every 5 min, Autonomous Loop every 30 min).

## Files

| File | Purpose |
|------|---------|
| `manifest.json` | Bot marketplace manifest: identity, persona, tools, standing routines, auto-install |
| `grok_entry.py` | Bot entry point: `/tfn install`, `/tfn deploy`, `/tfn toc`, `/tfn armory`, `/tfn mission add` |
| `install_grok.py` | Installer: verifies/installs `tfn`, writes bot config, guides marketplace submission |

## Install

```bash
python3 editors/grok-bot/install_grok.py
```

Then submit `manifest.json` via the Grok developer portal (https://grok.x.ai/developers). After approval, users install with `/tfn install`.

## Commands

- `/tfn install` - Deploy full TOC group (6 bots), document Pi Coding Agent install, list standing routines
- `/tfn deploy "<objective>"` - Deploy a new mission squad
- `/tfn toc [mission]` - Tactical Operations Center status
- `/tfn armory <query>` - Search armory catalog
- `/tfn mission add <slug> <objective>` - Register a new mission
- `/tfn version` / `/tfn doctor` - Version and health check

## Backend

Same `tfn` binary (or cloud API) as the Claude MCP and VS Code / Cursor extensions. Auto-detected from PATH and standard install locations.

## Acceptance

`/tfn install` → 6-bot TOC squad deployed and ready (verified against the real `tfn` backend; deploy completes in seconds, well under the 30-second criterion).

## Publishing

Publishing to the Grok Bot marketplace requires human approval (`DELEGATE_EXTERNAL=false` by default). Package is ready to submit on approval.

## License

MIT
