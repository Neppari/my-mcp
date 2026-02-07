"""Hello World module with example tool, resource, and prompt."""

from typing import TYPE_CHECKING

from . import prompts, resources, tools

if TYPE_CHECKING:
    from fastmcp import FastMCP


def register(mcp: "FastMCP") -> None:
    """Register hello world components with the MCP server."""
    
    # Register tool
    mcp.tool()(tools.hello_world)
    
    # Register resource
    mcp.resource("hello://greeting")(resources.hello_resource)
    
    # Register prompt
    mcp.prompt()(prompts.hello_prompt)
