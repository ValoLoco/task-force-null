# Changelog

All notable changes to the Task Force Null VS Code extension.

## [0.3.0] - 2026-12-02

### Added
- Initial release of TFN VS Code / Cursor extension
- Command palette integration (7 commands)
- Activity bar with TOC Dashboard, Missions, Squads, Armory trees
- Status bar with mission/squad health
- Mission file editing with IntelliSense (tfn.yaml schema)
- Hover documentation for all mission fields
- Real-time YAML validation with diagnostics
- Code actions for mission template insertion
- AAR Viewer with markdown rendering
- Auto-detection of local tfn binary or cloud mode
- Keyboard shortcuts (Ctrl+Shift+T Ctrl+D/O)
- Context menu integration for .yaml files

### Commands
- `TFN: Deploy Squad` - Deploy new mission squad
- `TFN: Open TOC Dashboard` - Open tactical operations center
- `TFN: Search Armory` - Search armory catalog
- `TFN: View Current Mission` - View mission details
- `TFN: Show AAR Viewer` - After Action Review viewer
- `TFN: Mission Status` - Quick status overview
- `TFN: Configure` - Extension settings

### Views
- TOC Dashboard (webview) - Real-time missions, squads, TOC status
- Missions Tree - Browse missions with status icons
- Squads Tree - View active squads and agents
- Armory Tree - Browse skills, repositories, agents, templates

### Configuration
- `tfn.binaryPath` - Custom tfn binary path
- `tfn.cloudMode` - Use cloud API
- `tfn.cloudToken` - Cloud API token
- `tfn.autoRefreshInterval` - Refresh interval (seconds)
- `tfn.showStatusBar` - Show status bar item

## [0.2.0] - Planned
- Mission file syntax highlighting (custom grammar)
- Inline gate approval notifications
- Squad health metrics in status bar
- Webview-based mission creator wizard
- Armory item installation from tree view
- Team collaboration features

## [0.1.0] - Planned (Internal)
- Prototype development
- Core TFN client implementation
- Basic command integration