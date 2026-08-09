import asyncio
from mcp.client import Client
import server

async def main():
    async with Client(server.mcp) as client:
        result = await client.call_tool("get_product_stock", {"product_name": "Mouse Logitech"})
        print(result)

asyncio.run(main())
