<!-- mcp-name: io.github.tanbopiao/experience-retrieval-mcp -->
# experience-retrieval-mcp

[![MCP server](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp/badges/score.svg)](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp)

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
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
**Ecosystem**: this work belongs to the [Yuanshu tool shelf](https://github.com/tanbopiao) (21 MCP servers, auto-aggregated).
Siblings: [tanze](https://github.com/tanbopiao/tanze) (deep research) · [pialuo](https://github.com/tanbopiao/pialuo) (web extraction) · [wengu](https://github.com/tanbopiao/wengu) (cross-session memory) · [jiwei](https://github.com/tanbopiao/jiwei) (pixel effects) · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime) (constraint governance) · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine) (verifiable evaluation) · [All works](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Website</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal navigation</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is experience-retrieval-mcp?**
experience-retrieval-mcp (experience-retrieval-mcp) — MCP server that retrieves engineering experience points harvested from deep-reads of preserved open-source repositories . It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
