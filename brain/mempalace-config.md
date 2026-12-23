# MemPalace Memory Layer Configuration

**Memory layer:** MemPalace (PostgreSQL + pgvector)
**Provider:** mempalace
**Namespace:** chato-brain

## Backend Settings

| Setting | Value | Description |
|---------|-------|-------------|
| `backend` | pgvector | Vector store backend |
| `dsn` | `postgresql://chato@localhost/brain` | PostgreSQL connection string |
| `namespace` | `chato-brain` | MemPalace namespace (override per deployment) |
| `embedding_model` | `embeddinggemma` | Embedding model for semantic search |

## MCP Server

| Setting | Value |
|---------|-------|
| `url` | `http://127.0.0.1:2021/mcp` |
| `headers` | `Authorization: Bearer ${MODC_MCP_TOKEN}` |
| `timeout` | 120s |

## Per-Deployment Overrides

Create `missions/<slug>/squad.env` with:

```bash
MEMPALACE_NAMESPACE=<your-namespace>
MEMPALACE_DSN=<your-dsn>
MODC_MCP_TOKEN=<your-token>
```

## Task Activity Logging

After every task, run exactly one command:

```bash
/workspace/second-brain/scripts/brain-log \
  --bot <slug> \
  --task "..." \
  --ran-on "..." \
  --result "..." \
  --path "..."
```

This timestamps the line, appends to the folder mirror, commits it, and queues it for MemPalace.

## Search

```bash
~/bin/brain-search "query"
```

## Notes

- This repo's `brain/` keeps only squad doctrine, playbooks, `models.md`, `toc-config.md`, and `mempalace-config.md`. It is not an activity log.
- Never keep a separate brain folder or private log. Never write secrets.
- Works across all harnesses: Hermes, Pi Coding Agent, Grok Bot, Claude, ChatGPT.