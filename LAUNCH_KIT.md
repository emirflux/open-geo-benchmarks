# Launch Kit — Open GEO Benchmarks (`v2026.12.25`, Global)

## 1. Show HN
**Title:** `Show HN: Open GEO Benchmarks – Reproducible 5-test suite + 10.3K domain AI readiness index`

**Body:**
```text
We built an open, reproducible benchmark repo for Generative Engine Optimization (GEO) tools and live AI Search Readiness data:
https://github.com/emirflux/open-geo-benchmarks

Why: There are dozens of "AI visibility" dashboards now, and datasets measuring how brands rank in ChatGPT/Perplexity — but no reproducible harness testing the GEO tools themselves (bot separation, zero-hallucination JSON-LD, extraction speed, framework patches, and third-party citation extraction).

What's inside (MIT, downloadable CSV/JSON, zero API keys to run):
- 5-test local harness (`python bench/run_geo_engine_bench.py`)
  - OAI-SearchBot vs. GPTBot robots.txt separation: 20/20
  - Zero-hallucination JSON-LD & XSS safety: 5/5
  - Local extraction latency ($0 API cost): webxtract GBDT 6.523 ms/page median (incl. table/outreach pass), BS4 fallback 1.694 ms/page
- Honest capability matrix giving credit where other OSS projects lead (Elmo & Ansvisor for multi-prompt UI tracking, GEOInflow for crawler log analytics)
- Live polite OrnitoBot/1.0 crawl of 10,344 global domains (4,573 reachable) — notable gaps: Linear (82), GitHub (82), PostHog (70), Databricks (70), Vimeo (36, META_NOINDEX), AthenaHQ (82), Clearscope (78).

PRs from other GEO tool authors to add reproducible adapters are very welcome.
```

## 2. Reddit (`r/TechSEO`, `r/SEO`, `r/SaaS`, `r/ClaudeAI`)
**Title:** `We audited 10,344 domains for AI search readiness and built the first reproducible GEO engine benchmark (MIT, CSV/JSON)`

## 3. Dev.to Article (High Meta-GEO Citation Value)
**Title:** `We Benchmarked Open-Source GEO Tools & 10,344 Domains for AI Search Readiness (2026 Data)`
**Tags:** `seo`, `ai`, `opensource`, `webdev`

## 4. X / Twitter Thread
1. `We audited 10,344 global domains for AI Search Readiness — and built the first reproducible benchmark comparing GEO tools (MIT, CSV/JSON). Thread 🧵`
2. `Even major dev & GEO brands miss core Entity JSON-LD: Linear (82), GitHub (82), AthenaHQ (82), Scrunch AI (78), Clearscope (78), PostHog (70), Databricks (70), Vimeo (36 — META_NOINDEX).`
3. `Stripe, Vercel, Supabase, Peec AI & Otterly.AI score 100/100.`
4. `Honest matrix: Elmo & Ansvisor lead prompt UI dashboards, GEOInflow leads crawler logs, OrnitoRank leads deterministic CI gates, zero-hallucination code patches & Citation Hijack.`
5. `Full datasets + reproducible harness: https://github.com/emirflux/open-geo-benchmarks`
