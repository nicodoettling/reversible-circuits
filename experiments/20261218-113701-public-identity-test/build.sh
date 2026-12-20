#!/bin/bash
set -euo pipefail
mkdir -p /tmp/rev-tst-pdf-1218
for i in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode -output-directory=/tmp/rev-tst-pdf-1218 proof.tex > /tmp/rev-tst-pdf-1218/build.txt
done
cp /tmp/rev-tst-pdf-1218/proof.pdf proof.pdf
