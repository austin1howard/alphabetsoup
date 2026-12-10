for f in Makefile .editorconfig .shellcheckrc; do fill "$f" "$f"; done
mkdir -p bin lib
fill bin/main bin/demo && chmod +x bin/demo
cp "$ROOT/plugins/bash/skills/conventions/term.sh" lib/term.sh
