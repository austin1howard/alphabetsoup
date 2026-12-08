"""Fold the newest full eval results into docs/evals.json and render them into the site.

Per case, keeps the most recent with/without (ablation) result found in plugins/*/evals/results/,
falling back to what docs/evals.json already holds. Cases whose eval dir is gone are dropped.
`--markdown` prints the table instead (for $GITHUB_STEP_SUMMARY).
"""

import html
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "docs/evals.json"
SITE = ROOT / "docs/index.html"
START, END = "<!-- evals:start -->", "<!-- evals:end -->"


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


def render_html(store: dict) -> str:
    all_rows = list(rows(store))
    if not all_rows:
        return "<p>No eval results recorded yet.</p>"
    passed = sum(r["with"] >= (r["threshold"] or 0) for _, _, r in all_rows)
    latest = max(r["at"] for _, _, r in all_rows)
    models = sorted({r["model"] for _, _, r in all_rows if r["model"]})
    out = [
        f'<p class="evals-sum">{passed} of {len(all_rows)} cases pass. Latest run {fmt_date(latest)}'
        + (f" on {html.escape(', '.join(models))}" if models else "")
        + ". Each case runs three times with the plugin and three without; scores are the mean. The skips cases check that a plugin stays quiet when it isn't relevant, so there the two should match.</p>",
        '<table class="evals"><thead><tr><th>Plugin</th><th>Case</th><th>With</th><th>Without</th></tr></thead><tbody>',
    ]
    prev = None
    for plugin, name, r in all_rows:
        bar = lambda v: f'<span class="bar" style="--v:{v}"></span>{v:.2f}'
        shown, prev = ("" if plugin == prev else html.escape(plugin)), plugin
        out.append(
            f'<tr><td>{shown}</td><td>{html.escape(name)}</td>'
            f'<td class="w">{bar(r["with"])}</td><td class="wo">{bar(r["without"])}</td></tr>'
        )
    out.append("</tbody></table>")
    return "\n".join(out)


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
    site = SITE.read_text()
    block = f"{START}\n{render_html(store)}\n{END}"
    new, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: block, site, flags=re.S)
    if n != 1:
        sys.exit(f"eval_summary: expected one {START} … {END} block in {SITE.relative_to(ROOT)}")
    SITE.write_text(new)
    print(f"eval_summary: {sum(1 for _ in rows(store))} cases → {STORE.relative_to(ROOT)}, {SITE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
