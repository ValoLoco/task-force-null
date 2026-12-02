# Task Force Null - VS Code / Cursor Extension

Native TFN integration for VS Code and Cursor. Deploy squads, manage missions, search armory, view TOC dashboard - all without leaving your editor.

## Features

### Command Palette
- **TFN: Deploy Squad** - Deploy a new mission squad (`Ctrl+Shift+T Ctrl+D`)
- **TFN: Open TOC Dashboard** - Open the Tactical Operations Center (`Ctrl+Shift+T Ctrl+O`)
- **TFN: Search Armory** - Search skills, repositories, and agents
- **TFN: View Current Mission** - View active mission details
- **TFN: Show AAR Viewer** - After Action Review viewer with syntax highlighting
- **TFN: Mission Status** - Quick mission status overview
- **TFN: Configure** - Extension settings

### Activity Bar (TFN Explorer)
- **TOC Dashboard** - Real-time webview dashboard with missions, squads, and TOC status
- **Missions Tree** - Browse and manage missions
- **Squads Tree** - View active squads and their agents
- **Armory Tree** - Browse and search the TFN armory catalog

### Status Bar
- Shows current mission and squad health
- Click to open TOC Dashboard
- Auto-refreshes every 30 seconds (configurable)

### Mission File Editing (tfn.yaml)
- **IntelliSense** - Auto-completion for mission configuration
- **Hover Documentation** - Inline docs for all fields
- **Validation** - Real-time YAML validation with diagnostics
- **Code Actions** - Insert mission template with `Ctrl+.`

### AAR Viewer
- Syntax-highlighted Markdown rendering
- Mission list with AAR availability indicators
- Auto-discovers AARs in `.tfn/aars/`

## Installation

### From VS Code Marketplace (Coming Soon)
```
ext install ValoLoco.task-force-null
```

### From Source (Development)
```bash
cd vscode-extension
npm install
npm run compile
code --install-extension .
```

### For Cursor
The extension works identically in Cursor since it's built on VS Code.

## Configuration

Open Settings (`Ctrl+,`) and search for "TFN":

| Setting | Default | Description |
|---------|---------|-------------|
| `tfn.binaryPath` | `""` (auto-detect) | Path to tfn binary |
| `tfn.cloudMode` | `false` | Use TFN Cloud API instead of local binary |
| `tfn.cloudToken` | `""` | TFN Cloud API token |
| `tfn.autoRefreshInterval` | `30` | Auto-refresh interval (seconds) |
| `tfn.showStatusBar` | `true` | Show TFN status in status bar |

## Usage

### Deploy a Squad
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "TFN: Deploy Squad"
3. Enter mission objective: `"Build REST API with authentication"`
4. Optional: Add arguments like `--squad-size 4 --priority high`

### Open TOC Dashboard
- Click the TFN icon in the Activity Bar, or
- Press `Ctrl+Shift+T Ctrl+O`, or
- Click the status bar item

### Search Armory
1. Command Palette → "TFN: Search Armory"
2. Enter query: `"python debugging"`
3. Optional: Filter by tags: `"skill,repository"`

### Edit Mission Files
Create or open a `tfn.yaml` file:
```yaml
mission:
  name: "My Mission"
  objective: "Ship the feature"
  priority: high

squads:
  - name: "Alpha"
    size: 4
    template: dev
    agents:
      - role: "commander"
      - role: "executor"
      - role: "executor"
      - role: "reviewer"

gates:
  quality:
    - "lint"
    - "test"
    - "security-scan"
```
Press `Ctrl+Space` for completions, hover for docs.

### View AARs
Command Palette → "TFN: Show AAR Viewer" to see After Action Reviews with markdown rendering.

## Requirements

- **TFN Binary** - Install from [GitHub](https://github.com/ValoLoco/task-force-null):
  ```bash
  curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/install.sh | bash
  ```
- **VS Code 1.80+** or **Cursor 0.30+**

## Architecture

All extensions (VS Code, Cursor, Claude MCP, Grok Bot) share the same backend:
- **Local Binary Mode** (default): Calls `tfn` CLI directly
- **Cloud Mode**: Uses TFN Cloud API (requires token)

## Development

```bash
cd vscode-extension
npm install
npm run watch          # Watch for changes
npm run lint           # Run ESLint
npm run package        # Create .vsix package
```

## Publishing

```bash
cd vscode-extension
vsce login ValoLoco
vsce publish
```

## License

MIT - See [LICENSE](../../LICENSE)

## Links

- [TFN Repository](https://github.com/ValoLoco/task-force-null)
- [Documentation](https://github.com/ValoLoco/task-force-null/wiki)
- [Issues](https://github.com/ValoLoco/task-force-null/issues)