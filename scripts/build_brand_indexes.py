"""Build Global Top 100 Brand AI Readiness Index & Category Summary.

Extracted strictly from the real audited dataset:
    c:/codes/ornitorank-oss/benchmarks/state-of-ai-search-2026/dataset.csv
Zero fabricated scores.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
GLOBAL_DATASET_CSV = Path(r"c:\codes\ornitorank-oss\benchmarks\state-of-ai-search-2026\dataset.csv")


def _to_int_or_none(val: Any) -> int | None:
    s = str(val or "").strip()
    if not s:
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def _to_bool(val: Any) -> bool:
    return str(val or "").strip().lower() in ("true", "1", "yes")


def build_category_summary(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        grouped[r["cohort"]].append(r)

    summary: list[dict[str, Any]] = []
    for cohort, items in sorted(grouped.items()):
        ok_items = [x for x in items if x["status"] == "ok" and _to_int_or_none(x["overall_score"]) is not None]
        n_ok = len(ok_items)
        mean_score = (
            round(sum(_to_int_or_none(x["overall_score"]) or 0 for x in ok_items) / n_ok, 1)
            if n_ok
            else 0.0
        )
        entity_pct = (
            round(sum(1 for x in ok_items if _to_bool(x["has_entity_schema"])) / n_ok * 100.0, 1)
            if n_ok
            else 0.0
        )
        llms_pct = (
            round(sum(1 for x in ok_items if _to_bool(x["has_llms_txt"])) / n_ok * 100.0, 1)
            if n_ok
            else 0.0
        )
        search_blk_pct = (
            round(sum(1 for x in ok_items if str(x.get("search_bots_blocked") or "").strip()) / n_ok * 100.0, 1)
            if n_ok
            else 0.0
        )
        summary.append(
            {
                "cohort": cohort,
                "total_audited": len(items),
                "reachable_http_200": n_ok,
                "mean_score": mean_score,
                "entity_schema_pct": entity_pct,
                "llms_txt_pct": llms_pct,
                "search_bots_blocked_pct": search_blk_pct,
            }
        )
    return summary


def build_global_top_100(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    competitors = [r for r in rows if r["cohort"] == "competitors"]
    non_global_ok = [
        r for r in rows if r["cohort"] in ("saas", "ai", "ecommerce") and r["status"] == "ok"
    ]
    famous_priority = [
        "stripe.com", "linear.app", "vercel.com", "supabase.com", "github.com",
        "posthog.com", "databricks.com", "miro.com", "framer.com", "airtable.com",
        "clickup.com", "coda.io", "elastic.co", "dbt.com", "fivetran.com", "vimeo.com",
        "openai.com", "anthropic.com", "perplexity.ai", "cursor.com", "huggingface.co",
        "cloudflare.com", "figma.com", "notion.so", "shopify.com", "webflow.com",
        "hubspot.com", "salesforce.com", "asana.com", "slack.com", "zoom.us",
        "datadoghq.com", "sentry.io", "resend.com", "clerk.com", "neon.tech",
        "planetscale.com", "railway.app", "render.com", "fly.io", "netlify.com",
        "intercom.com", "zendesk.com", "mailchimp.com", "klaviyo.com", "twilio.com",
        "algolia.com", "auth0.com", "okta.com", "mongodb.com", "redis.io",
        "betterstack.com", "slite.com", "loom.com", "cal.com", "dub.co",
        "plausible.io", "fathom.com", "raycast.com", "warp.dev", "replit.com",
    ]
    by_domain = {r["domain"].lower(): r for r in rows}

    selected: list[dict[str, Any]] = []
    seen: set[str] = set()

    def _add(r: dict[str, Any]) -> None:
        d = r["domain"].lower()
        if d in seen:
            return
        seen.add(d)
        selected.append(
            {
                "domain": r["domain"],
                "name": r["name"],
                "cohort": r["cohort"],
                "status": r["status"],
                "http_status": _to_int_or_none(r.get("http_status")),
                "overall_score": _to_int_or_none(r.get("overall_score")),
                "grade": r.get("grade") or "",
                "has_entity_schema": _to_bool(r.get("has_entity_schema")),
                "has_llms_txt": _to_bool(r.get("has_llms_txt")),
                "search_bots_blocked": r.get("search_bots_blocked") or "",
                "training_bots_blocked": r.get("training_bots_blocked") or "",
                "top_finding_codes": r.get("top_finding_codes") or "",
                "audited_at": r.get("audited_at") or "",
            }
        )

    for r in competitors:
        _add(r)
    for d in famous_priority:
        if d in by_domain:
            _add(by_domain[d])
            if len(selected) >= 100:
                break

    gaps = [r for r in non_global_ok if (_to_int_or_none(r.get("overall_score")) or 100) < 90]
    leaders = [r for r in non_global_ok if (_to_int_or_none(r.get("overall_score")) or 0) >= 90]
    for r in gaps:
        if len(selected) >= 100:
            break
        _add(r)
    for r in leaders:
        if len(selected) >= 100:
            break
        _add(r)
    return selected[:100]


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with GLOBAL_DATASET_CSV.open("r", encoding="utf-8") as f:
        global_rows = list(csv.DictReader(f))

    cat_summary = build_category_summary(global_rows)
    global_100 = build_global_top_100(global_rows)

    _write_csv(DATA_DIR / "category-summary.csv", cat_summary)
    _write_csv(DATA_DIR / "global-top-100.csv", global_100)
    (DATA_DIR / "global-top-100.json").write_text(
        json.dumps(
            {
                "source": "emirflux/ornitorank State of AI Search 2026 (n=10,344 audited, 4,573 reachable)",
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "count": len(global_100),
                "brands": global_100,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(f"Global Brand Indexes OK | Global: {len(global_100)} | Categories: {len(cat_summary)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
