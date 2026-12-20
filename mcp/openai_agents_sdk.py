"""Connect the OpenAI Agents SDK to the hosted Zyla API Hub MCP server.

Requires the openai-agents package (pip install openai-agents) and ZYLA_API_KEY.
The server is remote Streamable HTTP; no local process or stdio bridge is used.
The example asks the agent for one visa-sponsored tech job over the MCP call_api tool.
"""
import asyncio
import os

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

MCP_URL = "https://mcp.zylalabs.com/mcp"
QUESTION = (
    "Search for one Python job with visa sponsorship using Zyla API Hub API 15880, "
    "endpoint 46674 with keyword python and maxResults 1. Report the title, company, "
    "location and apply URL from the returned row."
)


async def main() -> None:
    token = os.environ["ZYLA_API_KEY"]
    async with MCPServerStreamableHttp(
        name="Zyla API Hub",
        params={
            "url": MCP_URL,
            "headers": {"Authorization": f"Bearer {token}"},
            "timeout": 30,
        },
        cache_tools_list=True,
    ) as server:
        agent = Agent(
            name="Zyla API Hub assistant",
            instructions=(
                "You have the Zyla API Hub MCP tools. Use search_catalog and get_api_info "
                "to confirm an API before calling it, and say which API, endpoint and "
                "request parameters you used. Failed calls are free; successful calls use "
                "Zyla Credits."
            ),
            mcp_servers=[server],
        )
        result = await Runner.run(agent, QUESTION)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
