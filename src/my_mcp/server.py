"""MCP Server with configurable transport (stdio or HTTP)."""

import argparse
from fastmcp import FastMCP
from my_mcp import hello_world
from my_mcp import security

# Create the MCP server
mcp = FastMCP("my-mcp-server")

# Register modules
hello_world.register(mcp)
security.register(mcp)


def main() -> None:
    """Run the MCP server with specified transport."""
    parser = argparse.ArgumentParser(
        description="Run the MCP server with stdio or HTTP transport"
    )
    parser.add_argument(
        "--transport",
        choices=["stdio", "http"],
        default="stdio",
        help="Transport type (default: stdio)",
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host for HTTP transport (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port for HTTP transport (default: 8000)",
    )
    
    args = parser.parse_args()
    
    if args.transport == "http":
        print(f"Starting MCP server on http://{args.host}:{args.port}")
        mcp.run(transport="sse", host=args.host, port=args.port)
    else:
        # Default stdio transport for MCP clients like Claude Desktop
        mcp.run()


if __name__ == "__main__":
    main()
