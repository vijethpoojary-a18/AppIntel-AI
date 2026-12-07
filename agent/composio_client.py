import os
from contextlib import asynccontextmanager

import httpx2
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


load_dotenv()


@asynccontextmanager
async def composio_session():

    api_key = os.getenv("COMPOSIO_CONSUMER_API_KEY")
    mcp_url = os.getenv("COMPOSIO_MCP_URL")

    if not api_key:
        raise ValueError("Composio API key not found!")

    if not mcp_url:
        raise ValueError("Composio MCP URL not found!")

    headers = {
        "x-consumer-api-key": api_key
    }

    async with httpx2.AsyncClient(
        headers=headers,
        timeout=httpx2.Timeout(30, read=300)
    ) as http_client:

        async with streamable_http_client(
            mcp_url,
            http_client=http_client
        ) as (read_stream, write_stream):

            async with ClientSession(
                read_stream, write_stream
            ) as session:

                await session.initialize()

                yield session