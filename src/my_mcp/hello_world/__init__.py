"""Hello World module with example tool, resource, and prompt."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fastmcp import FastMCP


def register(mcp: "FastMCP") -> None:
    """Register hello world components with the MCP server."""
    
    @mcp.tool()
    def hello_world(name: str = "World") -> str:
        """
        A simple hello world tool that greets someone.
        
        Args:
            name: The name to greet (defaults to "World")
        
        Returns:
            A greeting message
        """
        return f"Hello, {name}! Welcome to my MCP server."
    
    @mcp.resource("hello://greeting")
    def hello_resource() -> str:
        """
        A hello world resource that provides a greeting message.
        
        Returns:
            A static greeting message
        """
        return "Hello from the MCP resource! This is a static greeting."
    
    @mcp.prompt()
    def hello_prompt(topic: str = "MCP servers") -> str:
        """
        A hello world prompt template.
        
        Args:
            topic: The topic to include in the prompt (defaults to "MCP servers")
        
        Returns:
            A prompt template for hello world
        """
        return f"""You are a helpful assistant. Please help explain {topic} to the user.

Start by saying hello and then provide a brief explanation about {topic}.

Be friendly and informative!"""
