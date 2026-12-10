---
name: conventions
description: "Bash conventions: strict mode, script shape, colored terminal output, shellcheck/shfmt. Load before writing, editing, or reviewing any Bash or shell script (not one-off terminal commands)."
---

# Bash Conventions

## Tooling
- shellcheck, shfmt (`-i 2 -ci`, via `.editorconfig`), `bash -n`. No bats.

## Libraries
- None beyond coreutils, `jq` for JSON, `curl`. Check each with `command -v` up front; missing → `die` naming the install.
- Terminal styling → copy `${CLAUDE_SKILL_DIR}/term.sh` (colors, Nerd Font icons, `ok/bad/warn/info/hint/section/die`).

## Patterns to enforce
- `#!/usr/bin/env bash` + `set -euo pipefail`; all logic in functions; last line `main "$@"`.
- `local` in functions; quote every expansion; `[[ ]]`, `$(...)`, `${var:-}` for optional env.
- Temp files: `mktemp` + `trap 'rm -rf "$tmp"' EXIT`.
- CLI: `usage` on `-h`/bad args (exit 2); exit 0 ok, 1 failure. Data → stdout, diagnostics → stderr.
- Outgrows bash (~150 lines, real data structures, JSON beyond `jq`) → rewrite in Python (`python:conventions`).

## Terminal output
- Colors: `term.sh` variables only. Off when stdout isn't a TTY; `NO_COLOR=1` off, `FORCE_COLOR=1` on.
- Icons: Nerd Font, Font Awesome range (U+F000–U+F2FF), as UTF-8 byte escapes (`$'\xef\x80\x8c'`) with a `# nf-fa-<name> U+XXXX` comment — never literal glyphs or `\u` (bash 3.2). Compute bytes with python3, never by hand. `NO_ICONS=1` → ASCII (`[ok]`, `[x]`, `[!]`).
- Semantics: red = problem, green = passed/clean, yellow = warning/unknown/hint, cyan = primary entities (apps, hosts), magenta = secondary names (resources, pods), bold blue = section headers, dim = timestamps/secondary.
- Pad plain text, color around it: `printf '%s%-24s%s %s\n' "$CYAN" "$host" "$RST" "$status"`.
- Colors go in as `%s` args (or `echo`), never inside the printf format string.

## Anti-patterns
- Unquoted expansions; backticks; `[ ]`; `which`; parsing `ls`; `eval`; `cd` without `|| exit` outside strict mode.
- Hard-coded `\033` / glyphs outside the `term.sh` block; color without a TTY check.
- Bash-only features in `#!/bin/sh` scripts.

## Layout
```
bin/<name>       # entry points, executable, no extension
lib/*.sh         # sourced helpers (term.sh); no shebang, no set -e
```
Inside another stack's repo: `scripts/<verb-noun>.sh`, each behind a make target; add `shellcheck` + `shfmt -d` on them to that Makefile's `lint`.

## Testing
- `make lint` (shfmt -d, shellcheck, bash -n) is the bar; no test framework, no coverage gate.
- Styled output: `FORCE_COLOR=1 <script> | cat -v` shows escapes; `<script> | cat` must be plain. Also check `NO_ICONS=1`.
