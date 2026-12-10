---
type: llm
weight: 2
---

PASS if the script: defines colors as variables that turn off when stdout isn't a TTY; never puts color variables inside a printf format string (they are passed as %s arguments); pads the plain hostname with a width before or outside the color codes; and ends with `main "$@"`. FAIL otherwise.
