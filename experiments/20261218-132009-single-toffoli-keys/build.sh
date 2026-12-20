#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/single-keys-1218.XXXXXX)
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$tmp" proof.tex > "$tmp/build.log" || { tail -30 "$tmp/build.log"; exit 1; }
done
grep -E 'Overfull|Warning|Output written' "$tmp/proof.log" || true
cp "$tmp/proof.pdf" proof.pdf
