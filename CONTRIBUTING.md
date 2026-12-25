# Contributing to Open GEO Benchmarks

Thank you for helping make AI Search (GEO) tooling and brand readiness measurable and transparent.

## Adding or Updating a GEO Tool in the Benchmark

We welcome pull requests from **any** open-source or commercial GEO tool maintainer.

1. Edit `data/geo-engines-matrix.json` with verifiable, publicly documented capabilities (include direct repository/docs links).
2. If your tool exposes a CLI or Python/Node package that runs offline on `bench/fixtures/`, add an adapter inside `bench/run_geo_engine_bench.py` so anyone can reproduce your exact pass rate, latency, and cost metrics.
3. Re-run:
   ```bash
   python bench/run_geo_engine_bench.py
   python scripts/generate_charts.py
   ```
4. Open a PR with the command output pasted in the description.

## Correcting Brand Scores or Requesting a Re-Audit

All brand scores in `data/global-top-100.*` and `data/turkey-top-50.*` are generated strictly from polite, `robots.txt`-compliant HTTP probes (`OrnitoBot/1.0`) with zero fabricated values.

If your brand recently deployed Entity JSON-LD, unblocked `OAI-SearchBot`/`PerplexityBot`, or published `/llms.txt`, open an Issue with your domain and we will re-run the live audit on the next release cycle.
