# My MCP Server

A Model Context Protocol (MCP) server built with FastMCP 2.14.3, featuring hello world examples and security review capabilities.

## Features

This MCP server includes the following modules:

### Hello World Module

#### 🔧 Tool: `hello_world`
A simple tool that greets users by name.
- **Parameter**: `name` (string, optional, defaults to "World")
- **Returns**: A personalized greeting message

#### 📚 Resource: `hello://greeting`
A static resource providing a greeting message.
- **URI**: `hello://greeting`
- **Returns**: A static hello world greeting

#### 💬 Prompt: `hello_prompt`
A prompt template for explaining topics.
- **Parameter**: `topic` (string, optional, defaults to "MCP servers")
- **Returns**: A formatted prompt template

### Security Module

#### 🔒 Prompt: `security_review`
A comprehensive security review prompt for code changes.
- **Parameters**: 
  - `code_changes` (string, optional): The code changes to review (diff or full code)
  - `language` (string, optional, defaults to "python"): Programming language of the code
- **Returns**: A detailed security review checklist covering:
  - Input validation & sanitization
  - Authentication & authorization
  - Data protection
  - Injection vulnerabilities
  - Cryptography
  - Error handling & logging
  - Dependency & supply chain security
  - API security
  - File handling
  - Business logic flaws

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for package management.

1. Clone the repository:
```bash
git clone <your-repo-url>
cd my-mcp
```

2. Install dependencies (uv will automatically create a virtual environment):
```bash
uv sync
```

## Usage

### Running the Server

The server supports two transport modes: **stdio** (default) and **HTTP**.

#### Option 1: Using stdio transport (default)
Best for MCP clients like Claude Desktop:
```bash
uv run my-mcp
```

#### Option 2: Using HTTP transport
For web-based access and testing:
```bash
uv run my-mcp --transport http
```

You can customize the host and port:
```bash
uv run my-mcp --transport http --host 0.0.0.0 --port 8080
```

#### Option 3: Running directly with Python
```bash
uv run python -m my_mcp.server
uv run python src/my_mcp/server.py --transport http
```

### Server Configuration

The server uses FastMCP and supports:
- **stdio transport**: For MCP clients like Claude Desktop (default)
- **HTTP transport**: Server-Sent Events (SSE) for web-based clients

## Development

### Project Structure

```
my-mcp/
├── src/
│   └── my_mcp/
│       ├── __init__.py          # Package initialization
│       ├── server.py             # MCP server implementation
│       ├── hello_world/          # Hello world module directory
│       │   ├── __init__.py       # Module registration
│       │   ├── tools.py          # Tool implementations
│       │   ├── resources.py      # Resource implementations
│       │   └── prompts.py        # Prompt implementations
│       ├── security/             # Security module directory
│       │   ├── __init__.py       # Module registration
│       │   └── prompts.py        # Security review prompts
│       └── py.typed              # Type checking marker
├── pyproject.toml                # Project configuration
├── .python-version               # Python version specification
└── README.md                     # This file
```

### MCP Client Configuration

#### Configuration for Claude Desktop

Add this server to your Claude Desktop configuration file.

**Configuration File Location:**
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

##### Option 1: stdio Transport (Recommended for Claude Desktop)

```json
{
  "mcpServers": {
    "my-mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Users\\meri-\\Documents\\Projects\\my-mcp",
        "run",
        "my-mcp"
      ]
    }
  }
}
```

**Note**: 
- Adjust the path to match your actual project location
- Use forward slashes on macOS/Linux: `/Users/username/Projects/my-mcp`
- Use double backslashes on Windows: `C:\\Users\\username\\...`

##### Option 2: HTTP Transport (For Remote or Web-based Access)

First, start the server with HTTP transport:
```bash
uv run my-mcp --transport http --host 127.0.0.1 --port 8000
```

Then configure Claude Desktop to connect to the HTTP endpoint:
```json
{
  "mcpServers": {
    "my-mcp-http": {
      "url": "http://127.0.0.1:8000/sse"
    }
  }
}
```

**When to use HTTP transport:**
- Running the server on a remote machine
- Sharing the server across multiple clients
- Debugging with HTTP tools
- Development and testing scenarios

**When to use stdio transport:**
- Local development (recommended)
- Better security (no network exposure)
- Simpler configuration
- Lower latency

#### Configuration for Other MCP Clients

##### Using stdio transport:
```json
{
  "command": "uv",
  "args": ["--directory", "/path/to/my-mcp", "run", "my-mcp"],
  "env": {}
}
```

##### Using HTTP transport:
```json
{
  "url": "http://localhost:8000/sse"
}
```

**Environment Variables** (optional):
You can pass environment variables to customize behavior:
```json
{
  "command": "uv",
  "args": ["--directory", "/path/to/my-mcp", "run", "my-mcp"],
  "env": {
    "LOG_LEVEL": "debug"
  }
}
```

### Testing the Server

You can test the server components programmatically:

```python
from my_mcp import mcp

# The server is now configured with:
# Hello World Module:
# - hello_world tool
# - hello://greeting resource  
# - hello_prompt prompt template
#
# Security Module:
# - security_review prompt
```

## Dependencies

- Python >= 3.14
- fastmcp == 2.14.3

## License

Add your license information here.

## Contributing

Add your contributing guidelines here.
