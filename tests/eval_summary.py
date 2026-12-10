"""Fold the newest full eval results into docs/evals.json (the site fetches it from GitHub and renders the table).

Per case, keeps the most recent with/without (ablation) result found in plugins/*/evals/results/,
falling back to what docs/evals.json already holds. Cases whose eval dir is gone are dropped.
`--markdown` prints the table instead (for $GITHUB_STEP_SUMMARY).
"""

import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "docs/evals.json"


def collect() -> dict:
    store = json.loads(STORE.read_text()) if STORE.exists() else {}
    for plugin_dir in sorted((ROOT / "plugins").iterdir()):
        plugin, cases = plugin_dir.name, store.setdefault(plugin_dir.name, {})
        for f in sorted(plugin_dir.glob("evals/results/*/aggregate-result.json")):
            run = json.loads(f.read_text())
            if run["suite"].get("ablation") != "with-without" or run.get("partial"):
                continue
            for c in run["cases"]:
                a = c.get("aggregates") or {}
                if "scoreWithout" not in a or cases.get(c["name"], {}).get("at", "") >= run["startedAt"]:
                    continue
                cases[c["name"]] = {
                    "at": run["startedAt"],
                    "model": run["suite"].get("modelOverride", ""),
                    "runs": c["runsPerCase"],
                    "with": round(a["score"], 2),
                    "without": round(a["scoreWithout"], 2),
                    "passRate": round(a["passRate"], 2),
                    "threshold": run["suite"].get("threshold"),
                }
        live = {p.parent.name for p in plugin_dir.glob("evals/*/*") if p.name in ("prompt.md", "case.yaml")}
        for gone in set(cases) - live:
            del cases[gone]
        if not cases:
            del store[plugin]
    return store


def rows(store: dict):
    for plugin, cases in store.items():
        for name, r in sorted(cases.items()):
            yield plugin, name, r


def fmt_date(iso: str) -> str:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).strftime("%b %-d, %Y")


def render_md(store: dict) -> str:
    lines = ["| Plugin | Case | With | Without | Δ | Run |", "|---|---|---|---|---|---|"]
    for plugin, name, r in rows(store):
        lines.append(f"| {plugin} | {name} | {r['with']:.2f} | {r['without']:.2f} | {r['with'] - r['without']:+.2f} | {fmt_date(r['at'])} |")
    return "\n".join(lines)


def main() -> int:
    store = collect()
    if "--markdown" in sys.argv:
        print(render_md(store))
        return 0
    STORE.write_text(json.dumps(store, indent=2, sort_keys=True) + "\n")
    print(f"eval_summary: {sum(1 for _ in rows(store))} cases → {STORE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
