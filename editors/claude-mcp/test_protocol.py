import asyncio
import sys

sys.path.insert(0, ".")
from tfn_mcp_server import _handle_call_tool, _handle_list_tools, types


async def main():
    res = await _handle_list_tools(types.ListToolsRequest())
    names = [t.name for t in res.tools]
    print("TOOLS:", ",".join(names))
    required = {"tfn_deploy", "tfn_mission_add", "tfn_toc_status", "tfn_armory_search"}
    print("REQUIRED_PRESENT:", required <= set(names))
    call = await _handle_call_tool(
        types.CallToolRequest(params=types.CallToolRequestParams(name="tfn_version", arguments={}))
    )
    text = call.content[0].text if call.content else str(call)
    print("VERSION_TOOL:", text)


asyncio.run(main())
