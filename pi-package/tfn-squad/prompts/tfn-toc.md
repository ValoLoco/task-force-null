---
name: tfn-toc-prompt
description: View Tactical Operations Center dashboard
version: 1.0.0
---

# TFN TOC Prompt

View the Tactical Operations Center dashboard for mission status, operator roster, costs, and more.

## Commands

```bash
# Text dashboard (default)
/tfn toc

# Web dashboard (localhost)
/tfn toc --web

# Watch mode (live updates)
/tfn toc --watch --interval 15

# GPUI native desktop (requires Rust/Cargo)
/tfn toc --gpui
```

## Dashboard Sections

| Section | Description |
|---------|-------------|
| **Active Missions** | Mission cards with progress, kanban, objectives |
| **Model Costs** | Total/today/week spend, budget utilization bar |
| **Delegation Toggles** | Blockers/External/Autonomous switches with pushback status |
| **Operator Roster** | 6 operators with workload visualization |
| **Operator Logs** | Live log streaming per operator |
| **Recent AARs** | After Action Reviews with friction/fix |
| **Model Routing** | Harness, inventory, overrides, bindings |
| **Armory Status** | ECC sync status, PINNED_SHA |

## Keyboard Shortcuts (Web)

| Key | Action |
|-----|--------|
| `R` | Refresh all |
| `M` | Focus missions |
| `C` | Focus costs |
| `T` | Toggle theme |
| `?` | Show shortcuts |
| `Esc` | Close panels/drawer |

## Mobile

- Slide-out drawer for panel navigation
- Touch-friendly toggle switches
- Responsive grid layout
- Theme follows system preference