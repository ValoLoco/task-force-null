---
name: tfn-autonomous-prompt
description: Autonomous mission loop with human-in-the-loop gates
version: 1.0.0
---

# TFN Autonomous Mode Prompt

Enable autonomous mission execution with human-in-the-loop gates.

## Enable

```bash
# In Pi (after tfn-squad install)
/tfn config set autonomous true

# Or via CLI
./scripts/toc.sh --set-autonomous true
```

## How It Works

When `AUTONOMOUS_MODE=true`:

1. **Command** schedules standing cron jobs for mission tasks
2. **Squad** executes tasks via router on schedule
3. **Idle loop** runs (from `brain/playbooks/autonomous-mode.md`):
   - Observe: scan active missions for highest-PACE tasks
   - Orient: assess context, resources, blockers
   - Decide: pick next task or wait
   - Act: execute via router, log AAR

## Human-in-the-Loop Gates

The squad **pauses and pings Command** at these gates:

| Gate | Trigger | Command Action |
|------|---------|----------------|
| **External Publish** | Any web/email/social/customer send | Approve/deny package |
| **Destructive Action** | DB delete, infra destroy, credential rotation | Approve/deny with risk assessment |
| **Budget Exceeded** | Model cost > $X (configurable) | Approve/deny continued spend |
| **New Dependency** | New npm/pip/cargo package, external API | Approve/deny with rationale |
| **Doctrine Exception** | Request to bypass AGENTS.md/brain/ limits | Approve/deny with logging |

## Notification Channels

- **TOC Web** -- Real-time badge + toast notification
- **Webhook** -- Configurable POST to URL (Slack, Discord, etc.)
- **Mobile** -- Push via Pi mobile app (future)

## Configuration

```bash
# Set budget gate threshold (USD)
export TFN_AUTONOMOUS_BUDGET_USD=50

# Set webhook for gate notifications
export TFN_GATE_WEBHOOK_URL="https://hooks.slack.com/..."

# Set check interval (seconds)
export TFN_AUTONOMOUS_INTERVAL=300
```

## Pushback Still Applies

Even in autonomous mode:
- `< 5 AARs` or `< 3 completed missions` → all gates require human
- Delegation toggles (`BLOCKERS`, `EXTERNAL`) still default OFF
- Command names missing context at every gate

## Disable

```bash
/tfn config set autonomous false
# or
./scripts/toc.sh --set-autonomous false
```