---
name: tfn-deploy-prompt
description: Deploy a new TFN mission with objective
version: 1.0.0
---

# TFN Deploy Prompt

Use this prompt to deploy a new Task Force Null mission squad.

## Template

```
/tfn deploy "<mission-slug>" "<one-line objective>"
```

## Examples

```bash
# Deploy API integration mission
/tfn deploy "api-integration" "Ship REST API client with auth, retries, and contract tests"

# Deploy security audit mission
/tfn deploy "security-audit" "Complete SAST, dependency scan, and threat model for auth service"

# Deploy research sprint
/tfn deploy "db-evaluation" "Evaluate PostgreSQL vs CockroachDB for multi-region writes"
```

## What Happens

1. Creates `missions/<slug>/` with full context:
   - `mission.md` - Commander's Intent
   - `intel.md` - Intelligence Package
   - `squad.env` - Model bindings
   - `board.md` - Task board (from template)

2. Initializes 6-operator squad:
   - **Command** - User interface, portfolio intent
   - **Lead** - Routing, go/no-go
   - **Recon** - Intel gathering
   - **Builder** - Implementation
   - **Medic QA** - Verification, AARs
   - **Comms** - Human-facing packages

3. Syncs armory/ecc, detects models, starts squad

## Next Steps

After deploy, the squad is ready. Use:
- `/tfn toc` - View dashboard
- `/tfn mission install <id>` - Install from marketplace
- `./scripts/toc.sh --web` - Web dashboard