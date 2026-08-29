#!/usr/bin/env bash
# Build a LaTeX paper with whatever engine is installed, then check the log for
# defects that matter. Usage: build.sh <main.tex> [--strict] [--arxiv]
set -uo pipefail

MAIN="${1:?usage: build.sh <main.tex> [--strict] [--arxiv]}"
shift
STRICT=0; ARXIV=0
for a in "$@"; do
  [ "$a" = "--strict" ] && STRICT=1
  [ "$a" = "--arxiv" ] && ARXIV=1
done

DIR="$(cd "$(dirname "$MAIN")" && pwd)"
BASE="$(basename "$MAIN" .tex)"
cd "$DIR"

if command -v tectonic >/dev/null 2>&1; then
  ENGINE=tectonic
  tectonic --keep-logs --keep-intermediates "$BASE.tex"
elif command -v latexmk >/dev/null 2>&1; then
  ENGINE=latexmk
  latexmk -pdf -interaction=nonstopmode -halt-on-error "$BASE.tex"
elif command -v pdflatex >/dev/null 2>&1; then
  ENGINE=pdflatex
  pdflatex -interaction=nonstopmode -halt-on-error "$BASE.tex" >/dev/null
  command -v bibtex >/dev/null 2>&1 && bibtex "$BASE" >/dev/null
  pdflatex -interaction=nonstopmode -halt-on-error "$BASE.tex" >/dev/null
  pdflatex -interaction=nonstopmode -halt-on-error "$BASE.tex" >/dev/null
else
  echo "FAIL: no LaTeX engine found. Install tectonic (single binary) from" >&2
  echo "      https://github.com/tectonic-typesetting/tectonic/releases" >&2
  exit 2
fi
RC=$?

LOG="$BASE.log"
[ -f "$BASE.pdf" ] || { echo "FAIL: no PDF produced by $ENGINE (rc=$RC)"; tail -40 "$LOG" 2>/dev/null; exit 1; }

fail=0
report() { echo "$1: $2"; [ "$1" = "FAIL" ] && fail=1; return 0; }

grep -q "undefined references" "$LOG" 2>/dev/null &&
  report FAIL "undefined references$(grep -c 'LaTeX Warning: Reference' "$LOG" | sed 's/^/ (count /;s/$/)/')"
grep -q "Citation.*undefined" "$LOG" 2>/dev/null &&
  report FAIL "undefined citations: $(grep -o "Citation \`[^']*'" "$LOG" | sort -u | tr '\n' ' ')"
grep -q "multiply defined" "$LOG" 2>/dev/null &&
  report FAIL "multiply-defined labels: $(grep -o "Label \`[^']*'" "$LOG" | sort -u | tr '\n' ' ')"

BIG=$(grep -o 'Overfull \\hbox ([0-9.]*pt' "$LOG" 2>/dev/null | grep -o '[0-9.]*' | awk '$1>5' | wc -l | tr -d ' ')
[ "${BIG:-0}" -gt 0 ] && report "$([ $STRICT -eq 1 ] && echo FAIL || echo WARN)" "$BIG overfull hbox over 5pt"

PAGES=$(grep -o 'Output written.*(\([0-9]*\) page' "$LOG" 2>/dev/null | grep -o '[0-9]*' | tail -1)
echo "INFO: engine=$ENGINE pages=${PAGES:-unknown} pdf=$DIR/$BASE.pdf"

if [ $ARXIV -eq 1 ]; then
  grep -rn '\\todo\|SetWatermark\|^[^%]*\\listoftodos' *.tex sections/*.tex 2>/dev/null &&
    report FAIL "draft artifacts present in submission build"
  [ -f "$BASE.bbl" ] || report WARN "no .bbl; arXiv will have to run bibtex itself"
  OUT="$DIR/arxiv-$BASE.tar.gz"
  tar czf "$OUT" --exclude='*.aux' --exclude='*.log' --exclude='*.out' \
      --exclude='.git*' --exclude='arxiv-*.tar.gz' \
      *.tex *.bbl *.bib figures sections 2>/dev/null
  TMP=$(mktemp -d); tar xzf "$OUT" -C "$TMP"
  ( cd "$TMP" && ${ENGINE/latexmk/latexmk -pdf} "$BASE.tex" >/dev/null 2>&1 ) \
    && echo "INFO: arXiv package clean-builds: $OUT" \
    || report FAIL "arXiv package does not build from a clean directory"
  rm -rf "$TMP"
fi

[ $fail -eq 0 ] && echo "PASS" || echo "BUILD HAS DEFECTS"
exit $fail
