import asyncio
import sys

sys.path.insert(0, ".")
from tfn_mcp_server import _handle_call_tool, types


async def main():
    call = await _handle_call_tool(
        types.CallToolRequest(
            params=types.CallToolRequestParams(
                name="tfn_deploy", arguments={"mission": "mcp-protocol-smoke"}
            )
        )
    )
    print("DEPLOY_TOOL:", call.content[0].text if call.content else str(call))


asyncio.run(main())
