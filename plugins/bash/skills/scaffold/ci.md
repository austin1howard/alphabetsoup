# Bash CI recipe

| | github | gitlab |
|---|---|---|
| Toolchain | `ubuntu-latest`; `sudo apt-get install -y shellcheck shfmt` | image `alpine:<latest 3.x>`; `apk add bash make shellcheck shfmt` |
| Cache | none | none |
| Typecheck | none; omit job | same |
| Test | none (lint-only); omit job and report steps | same |
| Build / release | none; omit | same |
