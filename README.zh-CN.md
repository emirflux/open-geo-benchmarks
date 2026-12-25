[English](README.md) · **简体中文** · [交互式看板 (Pages)](https://emirflux.github.io/open-geo-benchmarks/)

# Open GEO Benchmarks (`v2026.12.25`)

**首个可复现的开源与商业 GEO 工具横向基准测试 + 全球 10,344 个域名 AI 搜索就绪度实测指数。**

- **全球 10,344 个域名实测**（`4,573` 个 HTTP 200 可达）：**53.1%** 缺少核心 Entity JSON-LD，仅 **24.1%** 发布了 `/llms.txt` —— 包括 **Linear (82)**、**GitHub (82)**、**PostHog (70)**、**Databricks (70)** 与 **Vimeo (36)**。
- **诚实的 GEO 引擎对比**：零 API 成本一键复现 5 项本地基准测试（`python bench/run_geo_engine_bench.py`）。
- **无一家通吃**：我们在自托管多 Prompt 看板领域明确致敬 [`elmohq/elmo`](https://github.com/elmohq/elmo) 与 [`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor)，在 AI 爬虫日志分析领域致敬 [`yaojingang/GEOInflow`](https://github.com/yaojingang/GEOInflow)。

**数据下载：** [`geo-engines-matrix.csv`](data/geo-engines-matrix.csv) · [`engine-bench-results.json`](data/engine-bench-results.json) · [`global-top-100.csv`](data/global-top-100.csv) · [`category-summary.csv`](data/category-summary.csv)  
**技术支持：** [OrnitoRank (MIT 开源)](https://github.com/emirflux/ornitorank?utm_source=github&utm_medium=open_geo_benchmarks_zh) · [ornitorank.me](https://ornitorank.me/?utm_source=github&utm_medium=open_geo_benchmarks_zh) · [Coding-Agent SDK Bench](https://github.com/emirflux/coding-agent-sdk-bench)

---

## 1. GEO 引擎客观能力对比

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/geo-engines-benchmark-dark.svg">
    <img src="assets/geo-engines-benchmark-light.svg" width="960" alt="Open GEO Engine Capability Matrix (2026)">
  </picture>
</p>

### 一键复现本地基准测试（零 API Key）

```bash
pip install ornitorank          # 可选加速：pip install "ornitorank[fast]"
python bench/run_geo_engine_bench.py
```

| 测试项 | 指标 | 实测结果 | 成本 |
| :--- | :--- | :--- | :---: |
| **T1** | `robots.txt` 爬虫区分（`OAI-SearchBot` ≠ `GPTBot`） | **20 / 20 (100.0%)** | `$0.00` |
| **T2** | 零幻觉 JSON-LD 与 XSS 安全 | **5 / 5 (100.0%)** | `$0.00` |
| **T3a** | 提取延迟 — `webxtract` GBDT (+ 表格/外联解析) | **中位数 6.523 ms/页** (`134.0 页/秒`) | `$0.00` |
| **T3b** | 提取延迟 — `BeautifulSoup` 回退 | **中位数 1.694 ms/页** (`516.3 页/秒`) | `$0.00` |
| **T4** | 框架补丁生成（Next.js / Shopify / WordPress / ikas） | **4 / 4 零幻觉** (`0.03–0.15 ms`) | `$0.00` |
| **T5** | Citation Hijack 证据提取（5 个测评页） | **5 个机会、3 张对比表、4 组片段、5 条外联线索** | `$0.00` |

---

## 2. 全球 Top 100 品牌 AI 搜索就绪度

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/global-brands-spectrum-dark.svg">
    <img src="assets/global-brands-spectrum-light.svg" width="960" alt="Global SaaS, AI and GEO Brands AI Readiness Scores (Dec 2026)">
  </picture>
</p>

完整数据：[`data/global-top-100.csv`](data/global-top-100.csv) · 分类汇总：[`data/category-summary.csv`](data/category-summary.csv)。

---

## 许可证与生态

- **在线工具：** [Agent Docs QA](https://ornitorank.me/tools/agent-docs-qa) · [Citation Hijack](https://ornitorank.me/tools/citation-hijack) · [AI Revenue Attribution](https://ornitorank.me/tools/ai-traffic-tracker)
- **关联开源项目：** [emirflux/coding-agent-sdk-bench](https://github.com/emirflux/coding-agent-sdk-bench) · [emirflux/slimdom](https://github.com/emirflux/slimdom)
- **协议：** [MIT License](LICENSE) · 欢迎 PR：[CONTRIBUTING.md](CONTRIBUTING.md)
