<!-- mcp-name: io.github.tanbopiao/experience-retrieval-mcp -->
# experience-retrieval-mcp

[![MCP server](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp/badges/score.svg)](https://glama.ai/mcp/servers/tanbopiao/experience-retrieval-mcp)

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
MCP server that retrieves engineering experience points harvested from
deep-reads of preserved open-source repositories (the "preservation line").


## Agent 一键接入

给智能体/Agent 用的最短路径：

```bash
# 1. 安装
pip install experience-retrieval-mcp

# 2. 验证（从源码克隆本仓后）
# 见 README 快速开始
```

完整自装手册（环境确认 → 安装 → 接入方式 → 验证 → 常见问题）见 **[docs/agent-setup.md](docs/agent-setup.md)**。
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
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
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
