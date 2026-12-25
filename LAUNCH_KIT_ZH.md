# 中文社区发布工具包（V2EX · 掘金 · Linux.do · 知乎）

## 1. V2EX (`/go/create` 或 `/go/share`)
**标题：** `开源了首个可复现的 GEO 工具横向基准测试 + 10,344 个全球域名 AI 搜索就绪度数据（MIT / CSV / JSON）`

**正文：**
```text
做了一个开源基准测试仓库：https://github.com/emirflux/open-geo-benchmarks

原因很简单：现在市面上做 ChatGPT / Perplexity / Claude 搜索优化（GEO / AEO）的工具很多，但基本都是黑盒仪表盘，没人用一套公开、可复现的测试集横向对比这些工具本身（比如 OAI-SearchBot 与 GPTBot 的区分、零幻觉 JSON-LD、本地解析延迟与成本、框架补丁与第三方引用提取）。

仓库包含（MIT 开源，零 API Key 可直接跑）：
1. `python bench/run_geo_engine_bench.py` 一键本地 5 项测试（webxtract 提取中位数 6.523ms/页、BS4 1.694ms/页、$0 成本）
2. 诚实的能力对比矩阵（多 Prompt UI 看板明确推荐 Elmo / Ansvisor，爬虫日志推荐 GEOInflow）
3. 10,344 个全球域名真实抓取数据（4,573 个 HTTP 200 可达）：53.1% 缺少核心 Entity JSON-LD，Linear(82)、GitHub(82)、PostHog(70)、Databricks(70)、Vimeo(36) 都存在明显缺口。

欢迎给自己的开源 GEO 工具提 PR 加入基准！
配套文档基准：https://github.com/emirflux/coding-agent-sdk-bench
```

## 2. 掘金 (Juejin) / 知乎专栏标题
- `实测 10,344 个全球网站：为什么 53.1% 缺少 AI 搜索所需的结构化数据？（附开源基准与 CSV 数据）`
- 标签：`AI`, `SEO`, `GEO`, `开源`, `Claude Code`, `MCP`

## 3. Linux.do 简短帖
```text
分享两个刚整理好的开源数据集（都带英文 + 简体中文 README 和 CSV/JSON）：
1. open-geo-benchmarks（GEO 工具 5 项可复现测试 + 10,344 域名 AI 搜索数据）：https://github.com/emirflux/open-geo-benchmarks
2. coding-agent-sdk-bench（50 个热门 API/SDK 文档对 Claude Code / Cursor 的可读性实测）：https://github.com/emirflux/coding-agent-sdk-bench
3. slimdom（3.2MB Rust CLI + MCP，把臃肿电商/SaaS HTML 压缩 90-97%）：https://github.com/emirflux/slimdom

如果觉得数据有用欢迎点个 Star，也欢迎提 PR 补充你喜欢的工具。
```
