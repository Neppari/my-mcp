"""Security module with code review prompts and tools."""

from typing import TYPE_CHECKING

from . import prompts

if TYPE_CHECKING:
    from fastmcp import FastMCP


def register(mcp: "FastMCP") -> None:
    """Register security components with the MCP server."""
    
    # Register prompts
    mcp.prompt()(prompts.security_review)
