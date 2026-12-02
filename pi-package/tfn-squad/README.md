# @buenatura/tfn-squad

Task Force Null -- 6-operator AI squad as a Pi package. Zero-setup deployment.

## Install

```bash
pi install npm:@buenatura/tfn-squad
```

## Usage

After install, run `pi reload` then use the `/tfn` command:

```bash
# Deploy a mission
/tfn deploy "api-integration" "Ship REST API client with auth and tests"

# View dashboard
/tfn toc

# Browse mission marketplace
/tfn mission list

# Install a pre-built mission
/tfn mission install security-audit

# Manage skill genome
/tfn skill-genome scan
/tfn skill-genome promote --all
/tfn skill-genome export
```

## What's Included

### 6-Operator Squad
| Operator | Role | MOS |
|----------|------|-----|
| **Command** | Colonel / Group | Multi-squad intent, user interface |
| **Lead** | 18A | Commander's Intent, routing |
| **Recon** | 18F | Verified intel, risks |
| **Builder** | 18B/18C | Minimum viable deliverables |
| **Medic QA** | 18D | Evidence-based verification |
| **Comms** | 18E | Human-facing packages |

### Extensions
- `/tfn` command suite (deploy, toc, mission, skill-genome)

### Skills (6)
- `tfn-command.md` - Command operator
- `tfn-lead.md` - Lead operator
- `tfn-recon.md` - Recon operator
- `tfn-builder.md` - Builder operator
- `tfn-medic-qa.md` - Medic QA operator
- `tfn-comms.md` - Comms operator

### Prompts (5)
- `tfn-deploy.md` - Mission deployment
- `tfn-toc.md` - Dashboard usage
- `tfn-marketplace.md` - Mission marketplace
- `tfn-skill-genome.md` - Auto-promotion engine
- `tfn-autonomous.md` - Autonomous mode

### Themes (2)
- `tfn-dark.json` - Carbon Fiber dark
- `tfn-light.json` - Carbon Fiber light

## Mission Marketplace

8 pre-built missions across engineering, security, data, research, devops, ML:

| Mission | Category | Hours |
|---------|----------|-------|
| api-integration-mvp | engineering | 8 |
| security-audit | security | 12 |
| data-pipeline | data | 16 |
| research-sprint | research | 20 |
| frontend-feature | engineering | 12 |
| infrastructure-provisioning | devops | 20 |
| bug-bounty-recon | security | 40 |
| ml-model-training | ml | 30 |

## Skill Genome

Auto-promotes recurring fixes to playbooks via Rule-of-Two. Exportable as Pi package for other TFN instances.

## Requirements

- Pi Coding Agent (`pi`, `pi-agents`)
- Node.js 22.19+
- Works in: Termux, Desktop, CI, anywhere Pi runs

## License

MIT - Copyright 2026 Valentin Kranz