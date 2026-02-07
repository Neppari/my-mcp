"""Hello World tools."""


def hello_world(name: str = "World") -> str:
    """
    A simple hello world tool that greets someone.
    
    Args:
        name: The name to greet (defaults to "World")
    
    Returns:
        A greeting message
    """
    return f"Hello, {name}! Welcome to my MCP server."
