#!/usr/bin/env python3
"""
TFN MCP Server for Claude Desktop
Exposes TFN tools via Model Context Protocol (stdio transport)
Compatible with mcp>=1.0.0
"""

import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

import mcp.types as types
from mcp.server import Server
from mcp.server.stdio import stdio_server


# Find TFN binary
def find_tfn_binary() -> Optional[str]:
    """Locate tfn binary in order of preference."""
    # 1. Check if in PATH
    for path in os.environ.get("PATH", "").split(":"):
        tfn_path = Path(path) / "tfn"
        if tfn_path.exists() and os.access(tfn_path, os.X_OK):
            return str(tfn_path)

    # 2. Check repo dist directory
    repo_root = Path(__file__).resolve().parent.parent.parent
    dist_binary = repo_root / "dist" / "tfn"
    if dist_binary.exists() and os.access(dist_binary, os.X_OK):
        return str(dist_binary)

    # 3. Check common install locations
    for location in [
        Path.home() / ".local" / "bin" / "tfn",
        Path("/usr/local/bin/tfn"),
        Path("/opt/tfn/tfn"),
    ]:
        if location.exists() and os.access(location, os.X_OK):
            return str(location)

    return None


TFN_BINARY = find_tfn_binary()


# MCP Server
server = Server("tfn")


# Define tools
TOOLS = [
    types.Tool(
        name="tfn_deploy",
        description="Deploy a new TFN mission squad",
        inputSchema={
            "type": "object",
            "properties": {
                "mission": {
                    "type": "string",
                    "description": "Mission name or objective description"
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Additional arguments for deployment"
                }
            },
            "required": ["mission"]
        }
    ),
    types.Tool(
        name="tfn_mission_add",
        description="Add a new mission to TFN registry",
        inputSchema={
            "type": "object",
            "properties": {
                "slug": {
                    "type": "string",
                    "description": "Mission slug (lowercase, hyphens)"
                },
                "objective": {
                    "type": "string",
                    "description": "Mission objective sentence"
                }
            },
            "required": ["slug", "objective"]
        }
    ),
    types.Tool(
        name="tfn_toc_status",
        description="Get Tactical Operations Center status",
        inputSchema={
            "type": "object",
            "properties": {
                "mission": {
                    "type": "string",
                    "description": "Optional mission slug to filter"
                }
            }
        }
    ),
    types.Tool(
        name="tfn_armory_search",
        description="Search TFN armory catalog for skills and repositories",
        inputSchema={
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                },
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Filter by tags"
                }
            },
            "required": ["query"]
        }
    ),
    types.Tool(
        name="tfn_version",
        description="Get TFN version info",
        inputSchema={"type": "object", "properties": {}}
    ),
    types.Tool(
        name="tfn_doctor",
        description="Run TFN health check",
        inputSchema={"type": "object", "properties": {}}
    ),
    types.Tool(
        name="tfn_cloud_status",
        description="Check TFN cloud mode status",
        inputSchema={"type": "object", "properties": {}}
    ),
]


async def run_tfn_command(args: List[str]) -> str:
    """Run tfn command and return output. Never hangs: hard kill on timeout."""
    if not TFN_BINARY:
        return "Error: tfn binary not found. Install TFN first: https://github.com/ValoLoco/task-force-null"

    loop = asyncio.get_running_loop()

    def _run():
        proc = subprocess.Popen(
            [TFN_BINARY] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
        try:
            stdout, stderr = proc.communicate(timeout=120)
        except subprocess.TimeoutExpired:
            proc.kill()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
            return "", "timeout", 124
        return stdout, stderr, proc.returncode

    try:
        stdout, stderr, rc = await loop.run_in_executor(None, _run)
        if rc == 0:
            return stdout.strip()
        else:
            return f"Error (code {rc}): {stderr.strip()}"
    except Exception as e:
        return f"Error: {str(e)}"


# Register request handlers using the new MCP API
# add_request_handler(method: str, params_type, handler)
async def _handle_list_tools(request: types.ListToolsRequest) -> types.ListToolsResult:
    return types.ListToolsResult(tools=TOOLS)


async def _handle_call_tool(request: types.CallToolRequest) -> types.CallToolResult:
    name = request.params.name
    arguments = request.params.arguments or {}

    if name == "tfn_deploy":
        mission = arguments.get("mission", "")
        args = arguments.get("args", [])
        result = await run_tfn_command(["deploy", mission] + args)
    elif name == "tfn_mission_add":
        slug = arguments.get("slug", "")
        objective = arguments.get("objective", "")
        result = await run_tfn_command(["mission", "add", slug, objective])
    elif name == "tfn_toc_status":
        mission = arguments.get("mission")
        args = ["toc"]
        if mission:
            args.extend(["--mission", mission])
        result = await run_tfn_command(args)
    elif name == "tfn_armory_search":
        query = arguments.get("query", "")
        tags = arguments.get("tags", [])
        args = ["armory", "search", query]
        if tags:
            args.extend(["--tags", ",".join(tags)])
        result = await run_tfn_command(args)
    elif name == "tfn_version":
        result = await run_tfn_command(["version"])
    elif name == "tfn_doctor":
        result = await run_tfn_command(["doctor"])
    elif name == "tfn_cloud_status":
        result = await run_tfn_command(["cloud", "status"])
    else:
        result = f"Unknown tool: {name}"

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=result)]
    )


server.add_request_handler("tools/list", types.ListToolsRequest, _handle_list_tools)
server.add_request_handler("tools/call", types.CallToolRequest, _handle_call_tool)


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())