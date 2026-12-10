# shellcheck shell=bash disable=SC2034
# Terminal styling: colors + Nerd Font icons. Copy into the script, or source from lib/.
# Color: on for a TTY; NO_COLOR=1 off, FORCE_COLOR=1 on. Icons: NO_ICONS=1 for ASCII.
# New glyph: Font Awesome range (U+F000-U+F2FF); bytes from
#   python3 -c 'print("".join(f"\\x{b:02x}" for b in chr(0xF00C).encode()))'
if [[ -n ${FORCE_COLOR:-} ]] || [[ -z ${NO_COLOR:-} && -t 1 && ${TERM:-} != dumb ]]; then
  RST=$'\033[0m' BOLD=$'\033[1m' DIM=$'\033[2m'
  RED=$'\033[31m' GREEN=$'\033[32m' YELLOW=$'\033[33m'
  BLUE=$'\033[34m' MAGENTA=$'\033[35m' CYAN=$'\033[36m'
else
  RST='' BOLD='' DIM='' RED='' GREEN='' YELLOW='' BLUE='' MAGENTA='' CYAN=''
fi
if [[ -n ${NO_ICONS:-} ]]; then
  I_OK='[ok]' I_FAIL='[x]' I_WARN='[!]' I_INFO='[i]' I_ASK='[?]'
  I_ARROW='->' I_HINT='[hint]' I_APP='[app]' I_PULL='[pull]'
else
  I_OK=$'\xef\x80\x8c'    # nf-fa-check U+F00C
  I_FAIL=$'\xef\x80\x8d'  # nf-fa-times U+F00D
  I_WARN=$'\xef\x81\xb1'  # nf-fa-warning U+F071
  I_INFO=$'\xef\x81\x9a'  # nf-fa-info_circle U+F05A
  I_ASK=$'\xef\x81\x99'   # nf-fa-question_circle U+F059
  I_ARROW=$'\xef\x81\x94' # nf-fa-chevron_right U+F054
  I_HINT=$'\xef\x83\xab'  # nf-fa-lightbulb_o U+F0EB
  I_APP=$'\xef\x86\xb2'   # nf-fa-cube U+F1B2
  I_PULL=$'\xef\x80\x99'  # nf-fa-download U+F019
fi

# Report lines -> stdout; diagnostics -> stderr.
section() { printf '\n%s%s %s%s\n' "$BOLD$BLUE" "$I_ARROW" "$*" "$RST"; }
ok() { printf '%s%s%s %s\n' "$GREEN" "$I_OK" "$RST" "$*"; }
bad() { printf '%s%s%s %s\n' "$RED" "$I_FAIL" "$RST" "$*"; }
info() { printf '%s%s%s %s\n' "$DIM" "$I_INFO" "$RST" "$*"; }
hint() { printf '%s%s %s%s\n' "$YELLOW" "$I_HINT" "$*" "$RST"; }
warn() { printf '%s%s%s %s\n' "$YELLOW" "$I_WARN" "$RST" "$*" >&2; }
die() {
  printf '%s%s%s %s\n' "$RED" "$I_FAIL" "$RST" "$*" >&2
  exit 1
}
