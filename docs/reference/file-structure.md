# File Structure — Task Force Null

Complete repo tree with purpose for every top-level directory and subdirectory.

```
.
├── AGENTS.md              # Unit persona, chain of command, ECC rule
├── README.md              # This file — human entry point; AI reference data below
├── LICENSE                # MIT License
├── scripts/               # Unified CLI + orchestrator scripts
│   ├── tfn.py             # Main CLI (tfn brain, mission, deploy, sync, etc.)
│   ├── verify.sh          # Syntax checks, router/setup smoke tests
│   ├── deploy-squad.sh    # Bootstrap squad deployment
│   ├── sync-armory.sh     # Sync armory from GitHub
│   ├── detect-models.sh   # Probe local OpenAI-compatible endpoints
│   ├── router.py          # Best-fit-first model routing
│   ├── aar.sh             # Record After-Action Review
│   ├── toc.sh             # Tactical Operations Center dashboard
│   ├── install.sh         # One-line installer (Linux/macOS)
│   ├── install.ps1        # One-line installer (Windows PowerShell)
│   ├── install-termux-pi.sh  # Termux Android installer
│   ├── setup.sh           # Interactive first-time bootstrap
│   ├── setup.ps1          # Interactive bootstrap (Windows)
│   └── ...
├── armory/                # Vendored offline ECC + catalog
│   ├── ecc/               # Full affaan-m/ECC tree (offline read-only)
│   ├── catalog.json       # 7-repo skill catalog index
│   ├── founder-playbook/  # 14 business book skills
│   ├── astryx/            # 150 React components
│   ├── modern-web-guidance/  # 50 web platform guides
│   ├── mattpocock-skills/   # 57 TypeScript/engineering skills
│   ├── artex/             # 25 penetration testing skills
│   └── boring-marketing/  # 32 marketing skills
├── brain/                 # Shared AI memory (all agents read this)
│   ├── toc-config.md      # DELEGATE_BLOCKERS, DELEGATE_EXTERNAL, AUTONOMOUS_MODE
│   ├── playbooks/         # ooda-loop, dmaic-loop, handoff-protocol, ...
│   ├── aar-log.md         # Append-only After Action Reviews
│   ├── models.md          # Auto-generated model inventory
│   ├── gate-log.jsonl     # Autonomous gate notifications
│   ├── doctrine.md        # Standing rules, model routing, ECC policy
│   └── ...                # see docs/brain/index.md for full layout
├── missions/              # Per-deployment context
│   ├── setup-mission/     # Default first bootstrap (ACTIVE=1)
│   ├── example-mission/   # Sample follow-on mission
│   ├── field-manual-vault/  # T-REX Arms Field Manual Vault (6,472 MD files)
│   └── brain-sync/        # Brain sync multi-provider CLI
│       ├── README.md      # Quick start guide
│       ├── providers.md   # All 7 providers documented
│       └── security.md    # Security model verified
├── profiles/              # Six lean operator profiles
│   ├── command.md         # Portfolio intent, sole user-facing voice
│   ├── lead.md            # Mission decomposition, routing, go/no-go
│   ├── recon.md           # Verified intel, risks, open questions
│   ├── builder.md         # Smallest in-scope working deliverable
│   ├── medic-qa.md        # Evidence-based verify, 3-line AAR
│   └── comms.md           # Human-facing packaging, approval gates
├── scripts/               # (Top-level for direct access; same as scripts/ above)
│   — see root scripts/ for full list
├── harnesses/             # Hermes / Pi install notes
├── systemd/               # User unit template (Linux)
├── public/                # Website assets (favicon, logo, etc.)
└── docs/                  # Detailed documentation by topic
    ├── quickstart/        # Install + first mission
    ├── cli/               # tfn command reference
    ├── missions/          # Mission format, marketplace, vault
    ├── brain/             # Knowledge compounding, sync, doctrine
    ├── architecture/      # Profiles, chain of command, model routing
    ├── security/          # Scan summary, secrets policy, verify
    └── reference/         # File structure, design principles, ECC
```

## Directory Purpose Summary

| Path | Purpose |
|------|---------|
| `AGENTS.md` | Unit persona, chain of command, ECC rule — read at task start |
| `armory/` | Vendored offline ECC + catalog — **read-only**; never copy skill bodies into `brain/` or missions |
| `brain/` | Shared memory: doctrine, AARs, playbooks, models.md — **compounds** across squads |
| `missions/` | Per-deployment context — changes per deploy; profiles and AGENTS.md stay stable |
| `profiles/` | Six operator profiles — **domain-agnostic**; never carry project specifics |
| `scripts/` | Unified CLI entry point (`tfn`); all scripts are self-contained |
| `docs/` | Detailed topic docs — start with `docs/README.md` |
| `public/` | Website assets; favicon/logo referenced from GitHub raw URLs |

## For AI Agents

The following data is structured for programmatic consumption:

- **File structure**: See `reference/file-structure.md` (plain text, parseable)
- **Model inventory**: See `brain/models.md` (YAML-like table)
- **Skill catalog**: See `armory/catalog.json` (JSON)
- **Operator profiles**: See `profiles/` directory (each is a markdown file with frontmatter)
- **Brain sync providers**: See `docs/cli/brain-sync.md` (structured table)
- **Mission format**: See `missions/format.md` (YAML-like `mission.yaml` spec)

All AI agents should read `AGENTS.md` at task start and reference `docs/README.md` for the documentation map.
