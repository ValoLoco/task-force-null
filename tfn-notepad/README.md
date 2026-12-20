# TFN Notepad PWA

Mobile-first, installable Progressive Web App for Task Force Null. Replaces standard phone notes apps with TFN-integrated journaling, mission design, and Command triage.

## What it does

| Feature | Description |
|---|---|
| **Notes** | Create, edit, delete notes with title, content, tags, priority, and mission slug |
| **Command Triage** | Flag any note "Assign to Command" — lands in the Command queue with one-click kanban task YAML copy |
| **Mission Designer** | Build TFN `MISSION.md` artifacts: Commander's Intent, scope, RoE, success criteria, timeline, references |
| **Policy Parser** | Paste a policy URL or text — extracts scope, rules of engagement, and reporting channel automatically |
| **Validation** | Slug format enforced (`<target>-<program-type>-<YYYY-MM-DD>`); required fields block export until fixed |
| **Mission Graph** | SVG handoff map (RECON→BUILDER→MEDIC→COMMS) with optional Three.js 3D view toggle |
| **Autosave** | IndexedDB autosave within 500ms of keystroke; draft recovery on reload; `beforeunload` safety net |
| **Offline** | Service worker cached; IndexedDB local-first storage; works without network |
| **PWA** | `manifest.json` + `sw.js` — "Add to Home Screen" on Android and iOS |

## File structure

```
tfn-notepad/
├── index.html      # Self-contained app (HTML/CSS/JS, zero build step)
├── manifest.json   # PWA install manifest
├── sw.js           # Service worker for offline caching
└── README.md       # This file
```

## How Command consumes it

The Notepad is chat-bound to Command — it produces machine-readable TFN artifacts, you paste them here:

1. **Note → Command triage**: Mark a note "Assign to Command", open the Command queue, click "Copy spec" — paste the kanban task YAML to Command to spawn squads
2. **Mission Designer**: Fill in Commander's Intent, scope, RoE, etc. — click "Download MISSION.md" or "Download task YAML" — paste into Command for mission setup
3. **Policy parser**: Paste a policy URL or text in the References field, click "Parse policy" — auto-fills scope/RoE/reporting channel

## TFN squad handoff mapping

| TFN squad | Input from Notepad | Output |
|---|---|---|
| RECON | Mission slug + scope from `MISSION.md` | `intel/intel.md` + `intel/raw/` |
| BUILDER | Priority targets from success criteria | `tools/` + `tools/results/` |
| MEDIC-QA | Findings for verification | `findings/verified-*.md` |
| COMMS | Verified findings | `reports/disclosure-*.md` |

## Installation

Open `index.html` in a mobile browser, then "Add to Home Screen" from the browser menu. The install prompt also appears automatically on first visit.

## Development

Zero build step — edit `index.html` directly. The app uses:
- **IndexedDB** (with `localStorage` fallback) for local-first storage
- **Service worker** for offline caching
- **Three.js** (loaded from unpkg, optional) for the 3D mission graph view
- **Inline SVG** for the default graph view (no dependencies)

## License

Internal TFN tool — part of the Task Force Null source repository.
