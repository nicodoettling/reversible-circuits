#!/bin/bash
set -euo pipefail
outdir=$(mktemp -d /tmp/rev-split-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native split.cpp -o "$outdir/split"
pids=()
for seed in 8201 8202 8203 8204; do
  "$outdir/split" "$seed" > "$outdir/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$outdir"/820{1,2,3,4}.jsonl > trials.jsonl
test "$(wc -l < trials.jsonl)" -eq 4
