**English** · [简体中文](README.zh-CN.md) · [Interactive Explorer (Pages)](https://emirflux.github.io/open-geo-benchmarks/)

# Open GEO Benchmarks (`v2026.12.25`)

**The first reproducible benchmark comparing open-source & commercial GEO engines alongside a live Global Top 100 AI Search Readiness Index (`n = 10,344` audited domains).**

- **10,344 global domains audited** (`4,573` HTTP 200 reachable): **53.1%** lack core Entity JSON-LD and only **24.1%** publish `/llms.txt` — including **Linear (82)**, **GitHub (82)**, **PostHog (70)**, **Databricks (70)**, and **Vimeo (36)**.
- **Honest GEO Engine Benchmark:** Reproducible 5-test local harness (`$0` API cost) comparing bot separation, zero-hallucination JSON-LD, millisecond extraction latency, framework code fixers, and Citation Hijack evidence extraction across open-source and SaaS tools.
- **No tool wins every category:** We explicitly credit [`elmohq/elmo`](https://github.com/elmohq/elmo) and [`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor) for self-hosted multi-prompt UI tracking, and [`yaojingang/GEOInflow`](https://github.com/yaojingang/GEOInflow) for AI crawler log analytics.

**Download Data:** [`geo-engines-matrix.csv`](data/geo-engines-matrix.csv) · [`engine-bench-results.json`](data/engine-bench-results.json) · [`global-top-100.csv`](data/global-top-100.csv) · [`category-summary.csv`](data/category-summary.csv)  
**Powered by:** [OrnitoRank (MIT Open Source)](https://github.com/emirflux/ornitorank?utm_source=github&utm_medium=open_geo_benchmarks) · [ornitorank.me](https://ornitorank.me/?utm_source=github&utm_medium=open_geo_benchmarks) · [Coding-Agent SDK Bench](https://github.com/emirflux/coding-agent-sdk-bench)

---

## 1. Open-Source & Commercial GEO Engine Benchmark

<p align="center">
  <a href="https://ornitorank.me/?utm_source=github&utm_medium=open_geo_benchmarks_chart">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/geo-engines-benchmark-dark.svg">
      <img src="assets/geo-engines-benchmark-light.svg" width="960" alt="Open GEO Engine Capability Matrix (2026)">
    </picture>
  </a>
</p>

### Reproduce the Local 5-Test Benchmark (Zero API Keys)

```bash
pip install ornitorank          # optional speedup: pip install "ornitorank[fast]"
python bench/run_geo_engine_bench.py
```

Latest measured run (`2026-12-25`, full JSON in [`data/engine-bench-results.json`](data/engine-bench-results.json)):

| Test | Dimension | Measured Result | Cost |
| :--- | :--- | :--- | :---: |
| **T1** | `robots.txt` Bot Separation (`OAI-SearchBot` ≠ `GPTBot`) | **20 / 20 (100.0%)** | `$0.00` |
| **T2** | Zero-Hallucination JSON-LD & XSS Safety | **5 / 5 (100.0%)** | `$0.00` |
| **T3a** | Extraction Latency — `webxtract` GBDT (+ BS4 table/hint pass) | **6.523 ms/page median** (`p95: 17.985 ms`, `134.0 pages/s`) | `$0.00` |
| **T3b** | Extraction Latency — `BeautifulSoup` fallback | **1.694 ms/page median** (`p95: 3.688 ms`, `516.3 pages/s`) | `$0.00` |
| **T3c** | *Reference baseline (not locally run): Playwright + cloud LLM* | *~2,000–5,000 ms/page typical* | *~$5–$20 / 1k* |
| **T4** | Framework Patch Generators (`Next.js`, `Shopify`, `WordPress`, `ikas`) | **4 / 4 zero-hallucination** (`0.03–0.15 ms`) | `$0.00` |
| **T5** | Citation Hijack Evidence Extraction (5 review pages) | **5 opps, 3 tables, 4 snippet sets, 5 outreach hints** (`9.109 ms avg`) | `$0.00` |

> **Methodology note:** `T3a` (`webxtract`) runs both the tiny GBDT boilerplate remover (which isolates clean article prose for competitor snippet extraction) and a single `BeautifulSoup` pass for comparison tables and outreach links. Tool maintainers are invited to submit reproducible adapters via [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 2. Global Top 100 SaaS, AI & GEO Brands Index

<p align="center">
  <a href="https://ornitorank.me/?utm_source=github&utm_medium=open_geo_benchmarks_global">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/global-brands-spectrum-dark.svg">
      <img src="assets/global-brands-spectrum-light.svg" width="960" alt="Global SaaS, AI and GEO Brands AI Readiness Scores (Dec 2026)">
    </picture>
  </a>
</p>

Extracted from OrnitoRank's ethical `OrnitoBot/1.0` crawl of **10,344 public domains** (`4,573` HTTP 200 reachable). Full dataset: [`data/global-top-100.csv`](data/global-top-100.csv).

### Category Summary (`n = 10,344` Audited)

| Cohort | Audited | Reachable (HTTP 200) | Mean Score | Entity JSON-LD % | `/llms.txt` % | Search Bots Blocked % |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `agency` | 55 | 37 | **95.5** | 81.1% | 59.5% | 0.0% |
| `ai` | 93 | 78 | **95.2** | 75.6% | 67.9% | 0.0% |
| `competitors` (SEO/GEO) | 22 | 19 | **93.6** | 73.7% | 68.4% | 0.0% |
| `indie_saas` | 78 | 72 | **93.2** | 68.1% | 66.7% | 0.0% |
| `saas` | 158 | 150 | **92.7** | 67.3% | 74.7% | 0.0% |
| `ecommerce` | 139 | 109 | **92.2** | 69.7% | 75.2% | 0.0% |
| `global_web` | 9,799 | 4,108 | **83.7** | 44.2% | 18.8% | 6.4% |

### Notable Gaps vs. Leaders (Selected from `global-top-100.csv`)

| Brand | Domain | Cohort | Score | Entity JSON-LD | `/llms.txt` | Main Findings |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Vimeo** | `vimeo.com` | SaaS | **36** | No | Yes | `META_NOINDEX`, `MISSING_ENTITY_SCHEMA` |
| **Fray AI** | `fray.ai` | Competitors | **61** | No | Yes | `MISSING_ENTITY_SCHEMA`, `MISSING_TITLE`, `MISSING_META_DESCRIPTION` |
| **PostHog** | `posthog.com` | SaaS | **70** | No | Yes | `MISSING_ENTITY_SCHEMA`, `MISSING_TITLE`, `MISSING_CANONICAL` |
| **Databricks** | `databricks.com` | SaaS | **70** | No | Yes | `MISSING_ENTITY_SCHEMA`, `MISSING_TITLE`, `MISSING_CANONICAL` |
| **Scrunch AI** | `scrunchai.com` | Competitors | **78** | No | Yes | `MISSING_ENTITY_SCHEMA`, `MISSING_CANONICAL` |
| **Clearscope** | `clearscope.io` | Competitors | **78** | No | No | `MISSING_ENTITY_SCHEMA`, `MISSING_CANONICAL`, `LLMS_TXT_MISSING` |
| **Linear** | `linear.app` | SaaS | **82** | No | Yes | `MISSING_ENTITY_SCHEMA` |
| **GitHub** | `github.com` | SaaS | **82** | No | Yes | `MISSING_ENTITY_SCHEMA` |
| **AthenaHQ** | `athenahq.ai` | Competitors | **82** | No | Yes | `MISSING_ENTITY_SCHEMA` |
| **SE Ranking** | `seranking.com` | Competitors | **82** | No | No | `MISSING_ENTITY_SCHEMA`, `LLMS_TXT_MISSING` |
| **BrightEdge** | `brightedge.com` | Competitors | **98** | Yes | Yes | `MISSING_OPENGRAPH` |
| **Profound** | `tryprofound.com` | Competitors | **100** | Yes | No | `LLMS_TXT_MISSING` |
| **Peec AI** | `peec.ai` | Competitors | **100** | Yes | Yes | — |
| **Otterly.AI** | `otterly.ai` | Competitors | **100** | Yes | Yes | — |
| **Stripe** | `stripe.com` | SaaS | **100** | Yes | Yes | — |
| **Vercel** | `vercel.com` | SaaS | **100** | Yes | Yes | — |
| **Supabase** | `supabase.com` | SaaS | **100** | Yes | Yes | — |

---

## Live Ecosystem

- **Agent Docs QA (`1. READ`):** [ornitorank.me/tools/agent-docs-qa](https://ornitorank.me/tools/agent-docs-qa?utm_source=github&utm_medium=open_geo_benchmarks_footer)
- **Citation Hijack (`2. RECOMMEND`):** [ornitorank.me/tools/citation-hijack](https://ornitorank.me/tools/citation-hijack?utm_source=github&utm_medium=open_geo_benchmarks_footer)
- **AI Revenue Attribution (`3. PROVE`):** [ornitorank.me/tools/ai-traffic-tracker](https://ornitorank.me/tools/ai-traffic-tracker?utm_source=github&utm_medium=open_geo_benchmarks_footer)
- **Companion Benchmark:** [emirflux/coding-agent-sdk-bench](https://github.com/emirflux/coding-agent-sdk-bench) · **HTML Compressor (Rust + MCP):** [emirflux/slimdom](https://github.com/emirflux/slimdom)
- **License:** [MIT License](LICENSE) · PRs welcome via [CONTRIBUTING.md](CONTRIBUTING.md).
