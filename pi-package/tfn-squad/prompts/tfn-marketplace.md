---
name: tfn-marketplace-prompt
description: Browse and install missions from TFN Mission Marketplace
version: 1.0.0
---

# TFN Mission Marketplace Prompt

Browse and install pre-built missions with objectives, success criteria, PACE dependencies, required skills, and model routing hints.

## Commands

```bash
# List all missions
/tfn mission list

# Search missions
/tfn mission search api
/tfn mission search security

# Show mission details
/tfn mission show api-integration-mvp

# Install a mission
/tfn mission install api-integration-mvp
/tfn mission install security-audit --slug my-audit
```

## Available Missions

| ID | Name | Category | Est. Hours | Description |
|----|------|----------|------------|-------------|
| `api-integration-mvp` | API Integration MVP | engineering | 8 | Production-ready API integration with auth, rate limiting, contract tests |
| `security-audit` | Security Audit | security | 12 | SAST, dependency scanning, secrets detection, threat modeling |
| `data-pipeline` | Data Pipeline | data | 16 | ETL/ELT with schema validation, incremental loading, quality gates |
| `research-sprint` | Research Sprint | research | 20 | Time-boxed investigation with benchmarks, prototypes, decision brief |
| `frontend-feature` | Frontend Feature | engineering | 12 | React/TS component with tests, a11y, Storybook, design system compliance |
| `infrastructure-provisioning` | Infrastructure Provisioning | devops | 20 | IaC modules, environments, secrets, drift detection, cost estimation |
| `bug-bounty-recon` | Bug Bounty Recon | security | 40 | Subdomain enumeration, fingerprinting, attack surface mapping, PoCs |
| `ml-model-training` | ML Model Training | ml | 30 | End-to-end experiment: data prep, HPO, evaluation, model card, export |

## What You Get

Each installed mission includes:
- `mission.md` - Commander's Intent with success criteria, PACE deps, skills, limits
- `intel.md` - Intelligence package with metadata, routing hints, risks
- `squad.env` - Model tier bindings, autonomous mode config
- `board.md` - Task board (from template)

## Custom Missions

For custom objectives not in marketplace:
```bash
/tfn deploy "my-slug" "Ship the custom feature with tests and docs"
```