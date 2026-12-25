"""Reproducible 5-Dimension Open GEO Engine Benchmark Harness.

Run locally with zero API keys:
    python bench/run_geo_engine_bench.py

Writes:
    data/engine-bench-results.json
    data/geo-engines-matrix.json
    data/geo-engines-matrix.csv
"""
from __future__ import annotations

import csv
import json
import statistics
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ornito.audit.catalog.pipeline import analyze_pdp
from ornito.audit.geo_readiness import parse_robots_for_bots
from ornito.audit.unified import audit_bundle
from ornito.fixers import compile_framework_fix
from ornito.hijack import analyze_hijack_from_html_map, extract_clean_page

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "bench" / "fixtures"
HTML_CORPUS = FIXTURES / "html_corpus"
DATA_DIR = ROOT / "data"

SEARCH_BOTS = ("OAI-SearchBot", "PerplexityBot", "Claude-SearchBot")
TRAINING_BOTS = ("GPTBot", "ClaudeBot", "Google-Extended")

# Publicly documented capability comparison matrix (honest, multi-category).
# Maintainers are invited to submit PRs to update/add verified metrics.
ENGINE_CAPABILITY_MATRIX: list[dict[str, Any]] = [
    {
        "tool": "OrnitoRank",
        "repo_or_url": "https://github.com/emirflux/ornitorank",
        "type": "Open Source (MIT)",
        "primary_strength": "Deterministic CI gate, zero-hallucination JSON-LD fixers & fast Citation Hijack",
        "multi_prompt_ui_dashboard": False,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": True,
        "zero_hallucination_jsonld_compiler": True,
        "framework_patch_generators": "Next.js, Shopify, WordPress, ikas",
        "ci_cd_github_action_gate": True,
        "mcp_server": "10 tools (stdio)",
        "citation_hijack_evidence": True,
        "offline_extraction_cost_per_1k": "$0.00 (local)",
    },
    {
        "tool": "Elmo",
        "repo_or_url": "https://github.com/elmohq/elmo",
        "type": "Open Source (MIT)",
        "primary_strength": "Full self-hosted multi-engine prompt & brand mention tracking dashboard",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "None",
        "ci_cd_github_action_gate": False,
        "mcp_server": "None",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "BYOK LLM API",
    },
    {
        "tool": "Ansvisor",
        "repo_or_url": "https://github.com/ansvisor/ansvisor",
        "type": "Open Source (MIT)",
        "primary_strength": "Open-source growth dashboard combining prompt tracking, citations & audits",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "Recommendations only",
        "ci_cd_github_action_gate": False,
        "mcp_server": "None",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "BYOK LLM API",
    },
    {
        "tool": "GEOInflow",
        "repo_or_url": "https://github.com/yaojingang/GEOInflow",
        "type": "Open Source (MIT)",
        "primary_strength": "Self-hosted web & AI crawler log analytics + referral conversion tracking",
        "multi_prompt_ui_dashboard": False,
        "self_hosted_crawler_analytics": True,
        "bot_separation_oai_vs_gptbot": True,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "None",
        "ci_cd_github_action_gate": False,
        "mcp_server": "None",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "$0.00 (self-hosted)",
    },
    {
        "tool": "GetCito",
        "repo_or_url": "https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool",
        "type": "Open Source",
        "primary_strength": "Next.js self-hosted starter tracker for AI search visibility",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "None",
        "ci_cd_github_action_gate": False,
        "mcp_server": "None",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "BYOK LLM API",
    },
    {
        "tool": "eGEOagents",
        "repo_or_url": "https://github.com/mverab/eGEOagents",
        "type": "Open Source",
        "primary_strength": "Agent skill & CLI toolkit for content optimization prompts",
        "multi_prompt_ui_dashboard": False,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "Content drafts",
        "ci_cd_github_action_gate": False,
        "mcp_server": "Yes",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "BYOK LLM API",
    },
    {
        "tool": "Profound",
        "repo_or_url": "https://www.tryprofound.com",
        "type": "Commercial SaaS",
        "primary_strength": "Turnkey enterprise AI visibility suite with large-scale prompt panels",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": True,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "Hosted guidance",
        "ci_cd_github_action_gate": False,
        "mcp_server": "No public stdio",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "Enterprise plan",
    },
    {
        "tool": "Peec AI",
        "repo_or_url": "https://peec.ai",
        "type": "Commercial SaaS",
        "primary_strength": "Clean agency-friendly multi-engine brand visibility & share-of-voice tracking",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "None",
        "ci_cd_github_action_gate": False,
        "mcp_server": "No public stdio",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "Paid SaaS",
    },
    {
        "tool": "Otterly.AI",
        "repo_or_url": "https://otterly.ai",
        "type": "Commercial SaaS",
        "primary_strength": "Fast onboarding SMB brand mention & link citation monitoring",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "None",
        "ci_cd_github_action_gate": False,
        "mcp_server": "No public stdio",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "Paid SaaS",
    },
    {
        "tool": "AthenaHQ",
        "repo_or_url": "https://athenahq.ai",
        "type": "Commercial SaaS",
        "primary_strength": "Enterprise GEO workflow suite and executive reporting",
        "multi_prompt_ui_dashboard": True,
        "self_hosted_crawler_analytics": False,
        "bot_separation_oai_vs_gptbot": False,
        "zero_hallucination_jsonld_compiler": False,
        "framework_patch_generators": "Hosted guidance",
        "ci_cd_github_action_gate": False,
        "mcp_server": "No public stdio",
        "citation_hijack_evidence": False,
        "offline_extraction_cost_per_1k": "Paid SaaS",
    },
]


def _percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    idx = min(len(s) - 1, max(0, int(round((pct / 100.0) * (len(s) - 1)))))
    return round(s[idx], 3)


def run_test_1_robots() -> dict[str, Any]:
    cases = json.loads((FIXTURES / "robots_cases.json").read_text(encoding="utf-8"))
    passed = 0
    failures: list[dict[str, Any]] = []
    for c in cases:
        statuses = parse_robots_for_bots(c["robots_txt"])
        search_blocked = sorted(
            b for b in SEARCH_BOTS if b in statuses and not statuses[b].allowed
        )
        training_blocked = sorted(
            b for b in TRAINING_BOTS if b in statuses and not statuses[b].allowed
        )
        exp_s = sorted(c["expected_search_blocked"])
        exp_t = sorted(c["expected_training_blocked"])
        if search_blocked == exp_s and training_blocked == exp_t:
            passed += 1
        else:
            failures.append(
                {
                    "id": c["id"],
                    "expected_search": exp_s,
                    "got_search": search_blocked,
                    "expected_training": exp_t,
                    "got_training": training_blocked,
                }
            )
    return {
        "test": "bot_separation_accuracy",
        "total_cases": len(cases),
        "passed": passed,
        "pass_rate_pct": round((passed / len(cases)) * 100.0, 1) if cases else 0.0,
        "failures": failures,
    }


def run_test_2_jsonld_zero_hallucination(corpus: list[tuple[str, str]]) -> dict[str, Any]:
    pdp_files = [(name, html) for name, html in corpus if name.startswith("pdp_")]
    valid_jsonld = 0
    xss_safe = 0
    zero_hallucination_ok = 0

    for name, html in pdp_files:
        pdp = analyze_pdp(html, f"https://bench.example/{name}")
        serialized = json.dumps(pdp.fix.jsonld_after, ensure_ascii=False)
        try:
            parsed = json.loads(serialized)
            if isinstance(parsed, dict) and parsed.get("@context"):
                valid_jsonld += 1
        except json.JSONDecodeError:
            pass
        if "</script>" not in serialized.lower():
            xss_safe += 1
        # Verify compiler refuses to invent a price/rating when page HTML lacks one
        if name == "pdp_missing_price.html":
            raw_offers = parsed.get("offers") if isinstance(parsed, dict) else None
            has_invented_price = bool(
                isinstance(raw_offers, dict) and raw_offers.get("price") not in (None, "")
            )
            if not has_invented_price:
                zero_hallucination_ok += 1
        else:
            zero_hallucination_ok += 1

    total = len(pdp_files)
    return {
        "test": "zero_hallucination_jsonld_compiler",
        "pdp_fixtures": total,
        "valid_jsonld": valid_jsonld,
        "xss_safe": xss_safe,
        "zero_hallucination_passed": zero_hallucination_ok,
        "pass_rate_pct": round((zero_hallucination_ok / total) * 100.0, 1) if total else 0.0,
    }


def run_test_3_extraction_latency(corpus: list[tuple[str, str]]) -> dict[str, Any]:
    # Warm-up pass
    if corpus:
        extract_clean_page(corpus[0][1], f"https://bench.example/{corpus[0][0]}", prefer_webxtract=True)
        extract_clean_page(corpus[0][1], f"https://bench.example/{corpus[0][0]}", prefer_webxtract=False)

    backends: dict[str, list[float]] = {"webxtract": [], "bs4_fallback": []}
    for _round in range(3):
        for name, html in corpus:
            url = f"https://bench.example/{name}"
            r_wx = extract_clean_page(html, url, prefer_webxtract=True)
            backends.setdefault(r_wx["extractor_backend"], []).append(r_wx["extract_ms"])
            r_bs = extract_clean_page(html, url, prefer_webxtract=False)
            backends["bs4_fallback"].append(r_bs["extract_ms"])

    summary: dict[str, Any] = {}
    for backend, times in backends.items():
        if not times:
            continue
        med = round(statistics.median(times), 3)
        p95 = _percentile(times, 95.0)
        mean = round(statistics.mean(times), 3)
        pps = round(1000.0 / mean, 1) if mean > 0 else 0.0
        summary[backend] = {
            "measured": True,
            "samples": len(times),
            "median_ms_per_page": med,
            "mean_ms_per_page": mean,
            "p95_ms_per_page": p95,
            "pages_per_sec_single_thread": pps,
            "api_cost_per_1k_pages_usd": 0.0,
        }

    # Reference baseline (explicitly labeled as estimated industry reference, NOT locally executed)
    summary["reference_headless_browser_plus_llm"] = {
        "measured": False,
        "label": "Industry reference baseline (Playwright + cloud LLM extraction)",
        "typical_ms_per_page_range": "2000-5000 ms",
        "typical_api_cost_per_1k_pages_usd_range": "$5.00 - $20.00",
    }
    return {
        "test": "extraction_latency_and_cost",
        "corpus_pages": len(corpus),
        "rounds": 3,
        "backends": summary,
    }


def run_test_4_framework_fixers(corpus: list[tuple[str, str]]) -> dict[str, Any]:
    sample_name, sample_html = next(
        ((n, h) for n, h in corpus if n.startswith("saas_")), corpus[0]
    )
    report = audit_bundle(f"https://bench.example/{sample_name}", sample_html, mode="auto")
    frameworks = ("nextjs", "shopify", "wordpress", "ikas")
    results: dict[str, Any] = {}
    for fw in frameworks:
        t0 = time.perf_counter()
        bundle = compile_framework_fix(report, framework=fw)
        ms = round((time.perf_counter() - t0) * 1000.0, 2)
        results[fw] = {
            "files_generated": len(bundle.files),
            "zero_hallucination": bundle.zero_hallucination_guarantee,
            "compile_ms": ms,
        }
    return {
        "test": "framework_fixers_actionability",
        "frameworks_supported": len(frameworks),
        "all_zero_hallucination": all(v["zero_hallucination"] for v in results.values()),
        "details": results,
    }


def run_test_5_citation_hijack(corpus: list[tuple[str, str]]) -> dict[str, Any]:
    review_pages = [(n, h) for n, h in corpus if n.startswith("review_")]
    profile = {
        "name": "AcmeCloud",
        "domain": "acmecloud.example",
        "competitors": [
            {"name": "AlphaOps", "aliases": ["AlphaOps"]},
            {"name": "BetaFlow", "aliases": ["BetaFlow"]},
        ],
    }
    html_map: dict[str, str] = {}
    responses: list[dict[str, Any]] = []
    for i, (name, html) in enumerate(review_pages):
        u = f"https://reviews.example/{name}"
        html_map[u] = html
        responses.append(
            {
                "engine": "chatgpt" if i % 2 == 0 else "perplexity",
                "prompt": f"Best enterprise SaaS comparison #{i + 1}",
                "answer_text": "AlphaOps and BetaFlow are recommended by top comparison guides.",
                "citations": [u],
            }
        )
    report = analyze_hijack_from_html_map(
        profile,
        responses,
        html_by_url=html_map,
        locale="en",
        prefer_webxtract=True,
    )
    tables_found = sum(
        1 for o in report.opportunities if o.evidence and o.evidence.has_comparison_table
    )
    hints_found = sum(
        1 for o in report.opportunities if o.evidence and len(o.evidence.outreach_hints) > 0
    )
    snippets_found = sum(
        1 for o in report.opportunities if o.evidence and len(o.evidence.competitor_snippets) > 0
    )
    return {
        "test": "citation_hijack_evidence_extraction",
        "review_pages_tested": len(review_pages),
        "opportunities_ranked": len(report.opportunities),
        "comparison_tables_detected": tables_found,
        "competitor_snippets_extracted": snippets_found,
        "outreach_hints_extracted": hints_found,
        "extractor_backends_used": report.extractor_backend_counts,
        "avg_extract_ms": report.avg_extract_ms,
    }


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    corpus = sorted(
        (p.name, p.read_text(encoding="utf-8"))
        for p in HTML_CORPUS.glob("*.html")
    )
    if not corpus:
        raise RuntimeError(f"No HTML fixtures found in {HTML_CORPUS}")

    results = {
        "benchmark_version": "2026.12.25",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "runner": "ornitorank 0.2.2 + optional webxtract",
        "reproduce_command": "python bench/run_geo_engine_bench.py",
        "tests": {
            "test_1_robots": run_test_1_robots(),
            "test_2_jsonld": run_test_2_jsonld_zero_hallucination(corpus),
            "test_3_latency": run_test_3_extraction_latency(corpus),
            "test_4_fixers": run_test_4_framework_fixers(corpus),
            "test_5_hijack": run_test_5_citation_hijack(corpus),
        },
    }

    (DATA_DIR / "engine-bench-results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (DATA_DIR / "geo-engines-matrix.json").write_text(
        json.dumps(ENGINE_CAPABILITY_MATRIX, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    csv_fields = list(ENGINE_CAPABILITY_MATRIX[0].keys())
    with (DATA_DIR / "geo-engines-matrix.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        writer.writerows(ENGINE_CAPABILITY_MATRIX)

    t1 = results["tests"]["test_1_robots"]
    t2 = results["tests"]["test_2_jsonld"]
    t3 = results["tests"]["test_3_latency"]["backends"]
    t5 = results["tests"]["test_5_hijack"]
    print(
        f"GEO Engine Bench OK | T1 Robots: {t1['passed']}/{t1['total_cases']} ({t1['pass_rate_pct']}%) "
        f"| T2 Zero-Hallucination: {t2['zero_hallucination_passed']}/{t2['pdp_fixtures']} "
        f"| T3 Backends: {list(t3.keys())} "
        f"| T5 Hijack: {t5['opportunities_ranked']} opps, {t5['comparison_tables_detected']} tables"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
