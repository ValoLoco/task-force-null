# TFN MCP Server for Claude

Exposes Task Force Null tools to Claude (Desktop / Code) via the Model Context Protocol, stdio transport. Backed by the same `tfn` binary (or cloud API) used by the VS Code / Cursor and Grok extensions.

## Tools

| Tool | Purpose |
|------|---------|
| `tfn_deploy` | Deploy a new TFN mission squad (`tfn deploy <mission>`) |
| `tfn_mission_add` | Register a new mission (`tfn mission add <slug> <objective>`) |
| `tfn_toc_status` | Tactical Operations Center status (`tfn toc`) |
| `tfn_armory_search` | Search the TFN armory catalog (`tfn armory search <query>`) |
| `tfn_version` | TFN version |
| `tfn_doctor` | TFN health check |
| `tfn_cloud_status` | TFN cloud mode status |

## Install

### Claude Desktop

Add to `~/.claude.json` (or `Claude settings > Developer > MCP`):

```json
{
  "mcpServers": {
    "tfn": {
      "command": "python3",
      "args": ["/absolute/path/to/task-force-null/editors/claude-mcp/tfn_mcp_server.py"],
      "env": {}
    }
  }
}
```

### Claude Code

```bash
claude mcp add tfn python3 /absolute/path/to/task-force-null/editors/claude-mcp/tfn_mcp_server.py
```

## Backend

Auto-detects the local `tfn` binary (PATH, `~/.local/bin/tfn`, `dist/tfn`, `/usr/local/bin/tfn`, `/opt/tfn/tfn`). Cloud mode is configured through the `tfn` CLI (`tfn cloud login`).

## Example

In Claude: `@tfn deploy "ship API"` → runs `tfn deploy ship API` and returns the squad deployment output.

## Publishing

Publishing to the Claude extensions marketplace requires human approval (`DELEGATE_EXTERNAL=false` by default in `brain/toc-config.md`). The server is packaged and ready to publish on approval.

## License

MIT
