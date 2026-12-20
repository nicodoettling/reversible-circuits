#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/overlap-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native overlap.cpp -o "$tmp/overlap"
python3 -B inputs.py > "$tmp/inputs"
pids=()
for seed in 8501 8502 8503 8504; do
  "$tmp/overlap" "$seed" < "$tmp/inputs" > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/850{1,2,3,4}.jsonl > overlap.jsonl
