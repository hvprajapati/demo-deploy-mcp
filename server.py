"""
Simple MCP server using FastMCP — 4 tools + 2 resources.
Deployable on any cloud platform (Railway, Render, Fly.io, etc.)
"""

import random
from datetime import datetime, timezone

from fastmcp import FastMCP

mcp = FastMCP("My Simple MCP Server")

# ── Resources ────────────────────────────────────────────────────────────────

@mcp.resource("config://settings")
def get_settings() -> dict:
    """Server configuration / settings."""
    return {
        "server_name": "My Simple MCP Server",
        "version": "1.0.0",
        "language": "Python",
        "framework": "FastMCP",
    }


@mcp.resource("stats://server")
def get_stats() -> dict:
    """Live server statistics."""
    return {
        "uptime": "since deployment ☁️",
        "tools_count": 4,
        "resources_count": 2,
        "server_time_utc": datetime.now(timezone.utc).isoformat(),
    }


# ── Tools ────────────────────────────────────────────────────────────────────

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def get_current_time() -> dict:
    """Return the current server time in UTC and local formats."""
    now = datetime.now(timezone.utc)
    return {
        "utc": now.isoformat(),
        "timestamp": int(now.timestamp()),
        "readable": now.strftime("%Y-%m-%d %H:%M:%S UTC"),
    }


@mcp.tool()
def echo(message: str) -> str:
    """Echo back whatever message you send."""
    return f"Echo: {message}"


@mcp.tool()
def random_number(min_val: int = 1, max_val: int = 100) -> dict:
    """Generate a random number in the given range (inclusive)."""
    value = random.randint(min_val, max_val)
    return {
        "value": value,
        "range": {"min": min_val, "max": max_val},
    }


# ── Entrypoint ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # --transport sse → deployable HTTP server (good for cloud)
    # --transport stdio → local Claude Code usage
    mcp.run(transport="sse", host="0.0.0.0", port=8000)
