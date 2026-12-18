# CLAUDE.md — docs/ landing page

The public GitHub Pages site. Keep it in sync when plugins are added, renamed, or removed.

## Publishing

- Served from `master:/docs`. Every push republishes — no build step, no Action.
- Live URL: `https://austin1howard.github.io/alphabetsoup/`.
- `.nojekyll` disables Jekyll. Leave it.

## Files

- `index.html` — the entire site. Self-contained: all CSS/JS inline. External loads: Google Fonts (`<link>` in `<head>`) and `evals.json` from raw.githubusercontent.com (master).
- `.nojekyll` — empty marker.

## Content rules

- **Personal, first person.** It's my page, linked from a resume — not a product. No selling, no CTAs, no marketing register.
- **Opinions as sentences**, not tag chips. Use the genuinely opinionated picks from each `conventions` skill (specific libraries, "no ORM"), never generic advice.
- **No filesystem paths or file names** outside `#install` or a `.chip`. Lowercase `a/b` text also trips the lint. `make check` enforces this.
- **Terse.**

## Design

Enamelware soup bowl on a dark slate table. Tokens in `:root`: `--table` page, `--rim` cobalt, `--link`, `--ink`/`--soft` text, `--broth`, `--pasta`, `--crust`. No language hues; color lives in the bowl.

- **Type**: Comfortaa 700 (wordmark, plugin names; pasta letters get a `-webkit-text-stroke` to read as noodles), Atkinson Hyperlegible (body/headings), Spline Sans Mono (code only).
- **The bowl** is the one bold element: sticky left column on desktop. Under 1000px it sits above the text, then slices to a band through its middle and pins to the top once the header scrolls past, so words still form while reading (script sets the cut). Every `[data-word]` element is a scroll target; when it crosses the middle of the viewport, pasta letters swim to spell its word (hovering a plugin row or command does the same). The letter pool is computed from all `data-word` values, so new words just work. Reduced motion: no drift, letters jump.
- Nothing else animates. No cards, no eyebrows, no all-caps labels.

## Structure

Header (intro + 1.0→2.0 history) · `#plugins` (`ul.plugs`, one `li.plug.t-<lang>` per plugin; lint requires the `t-<lang>` class) · `#commands` (`dl`, one `dt`/`dd` per user-invoked core skill) · `#testing` (results table rendered client-side from `evals.json` fetched off GitHub master; refresh with `make eval-summary`) · `#install` · footer.

## Adding / removing a language

Add or remove its `li.plug.t-<lang> data-word="<lang>"` row in `#plugins`, keeping backend → frontend → native order. Rename: `grep -n '<old>' index.html`.

## Before committing

Preview with `open docs/index.html`; scroll through and watch the bowl. Headless check: Chrome `--headless=new --force-prefers-reduced-motion --screenshot` (reduced motion makes letters settle instantly).
