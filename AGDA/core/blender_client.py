
import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = StdioServerParameters(
    command="uv",
    args=[
        "--directory",
        r"D:\AGDA\integrations\blender-mcp",
        "run",
        "--python",
        "3.11",
        "blender-mcp"
    ]
)

async def main():
    print("\n[AGDA] Connecting to Blender...")

    try:
        async with stdio_client(SERVER) as (read, write):
            async with ClientSession(read, write) as session:

                await session.initialize()
                print("[AGDA] Connection successful!")

                response = await session.list_tools()

                print(f"\n[AGDA] Discovered {len(response.tools)} tools")

                for tool in response.tools:
                    print("\n------------------------------")
                    print("TOOL:", tool.name)
                    print("DESCRIPTION:", tool.description)
                    print("INPUT SCHEMA:")

                    print(json.dumps(
                        tool.input_schema,
                        indent=4,
                        default=str
                    ))

                # Test actual tool invocation
                print("\n[AGDA] Testing get_status...")

                result = await session.call_tool(
                    "get_status",
                    arguments={}
                )

                print("\n[AGDA] STATUS RESULT:")

                for item in result.content:
                    if hasattr(item, "text"):
                        print(item.text)

                print("\n[AGDA] All tests completed.")

    except Exception as error:
        print("\n[AGDA ERROR]", repr(error))

if __name__ == "__main__":
    asyncio.run(main())
