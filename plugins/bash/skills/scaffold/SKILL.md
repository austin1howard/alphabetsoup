---
name: scaffold
description: "Scaffold a Bash-only repo at the root: bin/ + lib/term.sh, shellcheck/shfmt config, Makefile. Used by alphabetsoup:bootstrap or when starting a Bash tool repo."
---

# Bash scaffold

Repo root only: Bash as one stack among others isn't a domain — those scripts go in `scripts/` (`bash:conventions` Layout). `<name>` = command name. Templates in `${CLAUDE_SKILL_DIR}/templates/`; replace `{{name}}`.

1. Tools: `brew install shellcheck shfmt` (Linux: `apt-get install shellcheck shfmt`).
2. Copy `Makefile`, `.editorconfig`, `.shellcheckrc`, and `bin/main` → `bin/<name>` (`chmod +x`).
3. `lib/term.sh` ← `${CLAUDE_PLUGIN_ROOT}/skills/conventions/term.sh`.
4. Run `make fmt && make check`.

No Dockerfile, release job, or `.gitignore` lines. CI toolchain recipe: `${CLAUDE_SKILL_DIR}/ci.md`.
