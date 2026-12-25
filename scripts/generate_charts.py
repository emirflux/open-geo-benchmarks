"""Generate publication-grade dark & light SVG charts for open-geo-benchmarks (Global).

Writes 4 self-contained XML-valid SVG files to assets/:
  - assets/geo-engines-benchmark-light.svg
  - assets/geo-engines-benchmark-dark.svg
  - assets/global-brands-spectrum-light.svg
  - assets/global-brands-spectrum-dark.svg
"""
from __future__ import annotations

import json
import xml.sax.saxutils as saxutils
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ASSETS_DIR = ROOT / "assets"

THEMES: dict[str, dict[str, str]] = {
    "light": {
        "bg": "#ffffff",
        "card": "#f8fafc",
        "border": "#e2e8f0",
        "title": "#0f172a",
        "text": "#334155",
        "muted": "#64748b",
        "accent": "#6d38f5",
        "green": "#059669",
        "amber": "#d97706",
        "red": "#dc2626",
        "bar_bg": "#e2e8f0",
    },
    "dark": {
        "bg": "#0b1120",
        "card": "#111827",
        "border": "#1e293b",
        "title": "#f8fafc",
        "text": "#cbd5e1",
        "muted": "#94a3b8",
        "accent": "#a78bfa",
        "green": "#34d399",
        "amber": "#fbbf24",
        "red": "#f87171",
        "bar_bg": "#1e293b",
    },
}


def _esc(val: Any) -> str:
    return saxutils.escape(str(val))


def _svg_wrap(width: int, height: int, body: str, theme: dict[str, str]) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">\n'
        f'  <rect width="{width}" height="{height}" rx="14" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="1"/>\n'
        f'  <g font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Inter, Roboto, sans-serif">\n'
        f'{body}\n'
        f'  </g>\n'
        f'</svg>\n'
    )


def render_geo_engines_chart(matrix: list[dict[str, Any]], bench: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    w = 960
    cols = [
        ("Prompt UI", "multi_prompt_ui_dashboard"),
        ("Crawler Logs", "self_hosted_crawler_analytics"),
        ("Bot Split", "bot_separation_oai_vs_gptbot"),
        ("0-Halluc JSON-LD", "zero_hallucination_jsonld_compiler"),
        ("CI Gate", "ci_cd_github_action_gate"),
        ("Citation Hijack", "citation_hijack_evidence"),
    ]
    rows_h = 38
    start_y = 128
    h = start_y + len(matrix) * rows_h + 95

    parts = [
        f'    <text x="32" y="42" font-size="22" font-weight="700" fill="{t["title"]}">Open GEO Engine Capability Matrix (2026)</text>',
        f'    <text x="32" y="66" font-size="13" fill="{t["muted"]}">Honest multi-category comparison — reproducible benchmark: python bench/run_geo_engine_bench.py</text>',
    ]
    parts.append(f'    <rect x="28" y="84" width="{w - 56}" height="34" rx="6" fill="{t["card"]}" stroke="{t["border"]}"/>')
    parts.append(f'    <text x="44" y="106" font-size="12" font-weight="700" fill="{t["text"]}">Tool</text>')
    parts.append(f'    <text x="175" y="106" font-size="12" font-weight="700" fill="{t["text"]}">Type</text>')
    col_x0 = 320
    col_step = 102
    for i, (label, _) in enumerate(cols):
        cx = col_x0 + i * col_step + 40
        parts.append(f'    <text x="{cx}" y="106" font-size="11" font-weight="700" text-anchor="middle" fill="{t["text"]}">{_esc(label)}</text>')

    for idx, item in enumerate(matrix):
        y = start_y + idx * rows_h
        if idx % 2 == 0:
            parts.append(f'    <rect x="28" y="{y}" width="{w - 56}" height="{rows_h}" fill="{t["card"]}" opacity="0.45"/>')
        tool_color = t["accent"] if item["tool"] == "OrnitoRank" else t["title"]
        parts.append(f'    <text x="44" y="{y + 24}" font-size="13" font-weight="700" fill="{tool_color}">{_esc(item["tool"])}</text>')
        parts.append(f'    <text x="175" y="{y + 24}" font-size="11.5" fill="{t["muted"]}">{_esc(item["type"])}</text>')
        for i, (_, key) in enumerate(cols):
            cx = col_x0 + i * col_step + 40
            val = bool(item.get(key))
            pill_bg = t["green"] if val else t["bar_bg"]
            pill_fg = "#ffffff" if val else t["muted"]
            mark = "YES" if val else "—"
            parts.append(f'    <rect x="{cx - 24}" y="{y + 9}" width="48" height="20" rx="10" fill="{pill_bg}" opacity="{0.92 if val else 0.7}"/>')
            parts.append(f'    <text x="{cx}" y="{y + 23}" font-size="10.5" font-weight="700" text-anchor="middle" fill="{pill_fg}">{mark}</text>')

    t3 = bench.get("tests", {}).get("test_3_latency", {}).get("backends", {})
    wx = t3.get("webxtract") or t3.get("bs4_fallback") or {}
    bs = t3.get("bs4_fallback") or {}
    foot_y = start_y + len(matrix) * rows_h + 24
    parts.append(f'    <rect x="28" y="{foot_y - 10}" width="{w - 56}" height="46" rx="8" fill="{t["card"]}" stroke="{t["border"]}"/>')
    wx_lbl = f'webxtract median {wx.get("median_ms_per_page", 0)} ms/page' if "webxtract" in t3 else f'median {wx.get("median_ms_per_page", 0)} ms/page'
    parts.append(
        f'    <text x="44" y="{foot_y + 10}" font-size="12" font-weight="600" fill="{t["text"]}">'
        f'Measured Local Extraction ($0 API cost): {_esc(wx_lbl)} · BS4 fallback {bs.get("median_ms_per_page", 0)} ms/page</text>'
    )
    parts.append(
        f'    <text x="44" y="{foot_y + 28}" font-size="11" fill="{t["muted"]}">'
        f'Source: github.com/emirflux/ornitorank · ornitorank.me · PRs welcome to add/update any GEO engine</text>'
    )
    return _svg_wrap(w, h, "\n".join(parts), t)


def render_global_brands_chart(global_data: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    brands = [b for b in global_data.get("brands", []) if b.get("overall_score") is not None]
    want = [
        "stripe.com", "vercel.com", "supabase.com", "peec.ai", "otterly.ai",
        "tryprofound.com", "semrush.com", "ahrefs.com", "brightedge.com",
        "linear.app", "github.com", "miro.com", "framer.com", "airtable.com",
        "clickup.com", "athenahq.ai", "seranking.com", "scrunchai.com",
        "clearscope.io", "posthog.com", "databricks.com", "vimeo.com",
    ]
    by_dom = {b["domain"].lower(): b for b in brands}
    picked = [by_dom[d] for d in want if d in by_dom]
    picked.sort(key=lambda x: (x["overall_score"], x["name"]))

    w = 960
    row_h = 28
    top_y = 104
    h = top_y + len(picked) * row_h + 62
    bar_x = 260
    bar_max_w = 500

    parts = [
        f'    <text x="32" y="42" font-size="22" font-weight="700" fill="{t["title"]}">Global SaaS, AI &amp; GEO Brands — AI Readiness Scores (Dec 2026)</text>',
        f'    <text x="32" y="66" font-size="13" fill="{t["muted"]}">Live ethical OrnitoBot/1.0 crawl (n=10,344 audited · 4,573 HTTP 200 reachable). Showing notable gaps vs. leaders.</text>',
    ]
    for i, b in enumerate(picked):
        y = top_y + i * row_h
        score = int(b["overall_score"])
        bw = int((score / 100.0) * bar_max_w)
        color = t["green"] if score >= 95 else (t["amber"] if score >= 75 else t["red"])
        label = f'{b["name"]} ({b["domain"]})'
        parts.append(f'    <text x="{bar_x - 14}" y="{y + 16}" font-size="12" text-anchor="end" fill="{t["text"]}">{_esc(label)}</text>')
        parts.append(f'    <rect x="{bar_x}" y="{y + 4}" width="{bar_max_w}" height="16" rx="4" fill="{t["bar_bg"]}"/>')
        parts.append(f'    <rect x="{bar_x}" y="{y + 4}" width="{bw}" height="16" rx="4" fill="{color}"/>')
        flags = []
        if not b["has_entity_schema"]:
            flags.append("No JSON-LD")
        if not b["has_llms_txt"]:
            flags.append("No llms.txt")
        flag_str = " · ".join(flags) if flags else "Schema + llms.txt"
        parts.append(f'    <text x="{bar_x + bar_max_w + 12}" y="{y + 16}" font-size="11.5" font-weight="700" fill="{color}">{score}</text>')
        parts.append(f'    <text x="{bar_x + bar_max_w + 46}" y="{y + 16}" font-size="10.5" fill="{t["muted"]}">{_esc(flag_str)}</text>')

    parts.append(
        f'    <text x="32" y="{h - 22}" font-size="11" fill="{t["muted"]}">'
        f'Full CSV/JSON: data/global-top-100.csv · Powered by OrnitoRank (ornitorank.me)</text>'
    )
    return _svg_wrap(w, h, "\n".join(parts), t)


def main() -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    matrix = json.loads((DATA_DIR / "geo-engines-matrix.json").read_text(encoding="utf-8"))
    bench = json.loads((DATA_DIR / "engine-bench-results.json").read_text(encoding="utf-8"))
    global_data = json.loads((DATA_DIR / "global-top-100.json").read_text(encoding="utf-8"))

    for theme in ("light", "dark"):
        (ASSETS_DIR / f"geo-engines-benchmark-{theme}.svg").write_text(
            render_geo_engines_chart(matrix, bench, theme), encoding="utf-8"
        )
        (ASSETS_DIR / f"global-brands-spectrum-{theme}.svg").write_text(
            render_global_brands_chart(global_data, theme), encoding="utf-8"
        )

    print(f"Generated 4 Global SVG charts in {ASSETS_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
