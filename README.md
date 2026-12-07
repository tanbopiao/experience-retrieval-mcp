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

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（21 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智 AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
