<!-- mcp-name: io.github.tanbopiao/experience-retrieval-mcp -->
# experience-retrieval-mcp

[![MCP server](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp/badges/score.svg)](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp)

MCP server that retrieves engineering experience points harvested from
deep-reads of preserved open-source repositories (the "preservation line").

## What it does

- `search_experience(keyword)` — keyword search across date, source,
  experience text and tags.
- `recent_experience(limit)` — newest entries first.
- `ledger_stats()` — ledger size, date range and lineage breakdown.

## Data & lineage

Bundled entries come from preserved upstream snapshots under permissive
licenses (Apache-2.0 EasyExcel, MIT WePY) — external lineage, safe to
expose. Entries derived from in-house repositories are marked `internal`
and hidden from tool output by default. Extra ledger files in the
`date | source | experience` line format can be mounted via
`EXP_MCP_LEDGER_PATH`.

## Run

```bash
pip install experience-retrieval-mcp
python -m exp_mcp.server   # or: run_server.py
```

Stdio transport; works with any MCP client.

## Source

GitHub: https://github.com/tanbopiao/experience-retrieval-mcp (Apache-2.0)
