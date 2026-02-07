"""Hello World prompts."""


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
