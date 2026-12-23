#!/usr/bin/env bash
# Recompute the deterministic checks and build fresh copies outside the tree.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d /tmp/toffoli-dec22.XXXXXXXX)"
printf 'Validation outputs in %s\n' "$out"

compare_check() {
    local output_name="$1"
    shift
    python3 -B "$@" > "$out/$output_name"
    cmp "$out/$output_name" "$output_name"
    printf 'Verified %-24s %s rows\n' "$output_name" "$(wc -l < "$output_name")"
}

compare_check results.jsonl check.py
compare_check more.jsonl check_more.py
compare_check transfer.jsonl check_transfer.py
compare_check packing.jsonl check_packing.py
compare_check patterns.jsonl local_patterns.py 7
compare_check orientation.jsonl check_orientation.py
compare_check arithmetic.jsonl check_arithmetic.py
compare_check local.jsonl check_local.py
compare_check amplification.jsonl check_amplification.py
compare_check blocks.jsonl check_blocks.py
compare_check flags.jsonl check_flags.py
compare_check equivalence.jsonl check_equivalence.py

for doc in guide equivalence blocks local transfer proof orientation boundary encryption consequences decisions
do
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$out" "$doc.tex" > "$out/$doc.build" 2>&1
    if grep -nE 'Warning|Overfull|Underfull|Error|undefined' "$out/$doc.log"
    then
        printf 'Check warnings for %s\n' "$doc" >&2
        exit 1
    fi
    pdftotext -layout "$out/$doc.pdf" "$out/$doc.txt"
    pdftotext -layout "$doc.pdf" "$out/$doc.current.txt"
    cmp "$out/$doc.txt" "$out/$doc.current.txt"
    printf 'Verified %s and matching text in %s.pdf\n' "$doc.tex" "$doc"
done
