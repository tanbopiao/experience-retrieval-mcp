"""MCP server exposing engineering-experience retrieval tools (stdio).

Data provenance: experience points harvested from deep-reads of preserved
upstream open-source repositories (permissive licenses, external lineage).
Entries from in-house repositories are marked internal and hidden from
public tool output unless explicitly requested.
"""
from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from .ledger import load_entries, search

mcp = FastMCP("experience-retrieval-mcp")


def _entry_view(e) -> dict:
    return {
        "date": e.date,
        "source": e.source,
        "experience": e.experience,
        "lineage": e.lineage,
        "tags": list(e.tags),
    }


@mcp.tool()
def search_experience(keyword: str, include_internal: bool = False) -> dict:
    """Search experience points by keyword (matches date, source, text, tags)."""
    entries = load_entries()
    hits = search(entries, keyword, include_internal=include_internal)
    return {"keyword": keyword, "count": len(hits),
            "entries": [_entry_view(e) for e in hits[:20]]}


@mcp.tool()
def recent_experience(limit: int = 5) -> dict:
    """List the most recent experience points (newest first, max 20)."""
    entries = load_entries()
    visible = [e for e in entries if e.lineage == "external" or include_internal_flag()]
    picked = visible[: max(1, min(limit, 20))]
    return {"count": len(picked), "total_visible": len(visible),
            "entries": [_entry_view(e) for e in picked]}


@mcp.tool()
def ledger_stats() -> dict:
    """Show ledger size, date range and lineage breakdown."""
    entries = load_entries()
    external = [e for e in entries if e.lineage == "external"]
    dates = sorted(e.date for e in entries)
    return {
        "total": len(entries),
        "external": len(external),
        "internal": len(entries) - len(external),
        "date_range": [dates[0], dates[-1]] if dates else [],
        "note": "internal-lineage entries are hidden from search/recent by default",
    }


def include_internal_flag() -> bool:
    """Internal entries stay hidden in recent_experience (public safety)."""
    return False


def run() -> None:
    mcp.run(transport="stdio")
