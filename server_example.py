"""Minimal working MCP server (official Python SDK, FastMCP API).

Install:  pip install "mcp[cli]"
Run:      python server_example.py            (stdio transport)
Inspect:  npx @modelcontextprotocol/inspector python server_example.py

Design notes (security): tools are read-only, inputs validated, no shell,
no arbitrary file paths, small bounded outputs.
"""
from datetime import datetime, timezone

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("aixis-example")

NOTES = {"welcome": "Hello from a minimal MCP server."}


@mcp.tool()
def utc_now() -> str:
    """Return the current UTC time in ISO 8601 format."""
    return datetime.now(timezone.utc).isoformat()


@mcp.tool()
def word_count(text: str) -> int:
    """Count words in the given text (max 100k characters)."""
    if len(text) > 100_000:
        raise ValueError("text too long")
    return len(text.split())


@mcp.resource("notes://{name}")
def get_note(name: str) -> str:
    """Read a note by name from a fixed allowlist (no path access)."""
    if name not in NOTES:
        raise ValueError("unknown note")
    return NOTES[name]


if __name__ == "__main__":
    mcp.run()
