# Expense-Tracker MCP Server

A lightweight local [MCP](https://modelcontextprotocol.io) server for tracking personal expenses, built with [FastMCP](https://github.com/jlowin/fastmcp) and SQLite.

- Data is stored locally in a SQLite database (`expenses.db`) — no external services, no accounts
- Everything runs on your own machine; mcp host talks to it only over the local connection you set up below

## Demo

https://github.com/user-attachments/assets/5e8326e6-4d50-4f7c-8cc8-0a07ce38ea4b

## Requirements

- Python 3.10+
- [Claude Desktop](https://claude.ai/download)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/ASR134/expense-tracker-mcp-server.git
   cd expense-tracker-mcp-server
   ```

2. **Create a virtual environment and install dependencies**

   ```bash
   pip install uv
   uv sync
   ```



## Connecting to Claude Desktop

1. Open your Claude Desktop config file:
   - **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

2. Add an entry for this server under `mcpServers`, using the **absolute path** for uv and `main.py`:

   ```json
   {
     "mcpServers": {
       "Expense-server": {
        "command": "/absolute/path/to/uv",
        "args": [
            "--directory",
            "/absolute/path/to/expense-tracker-mcp-server",
            "run",
            "main.py"
        ]
        }
     }
   }
   ```


3. **Restart Claude Desktop :** Ensure that Claude-Desktop is not running as background process.

## Author

**ASR134** — [github.com/ASR134](https://github.com/ASR134)