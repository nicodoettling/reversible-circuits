#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/presence-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native presence.cpp -o "$tmp/presence"
python3 -B residual.py > "$tmp/inputs"
pids=()
for seed in 8801 8802 8803 8804; do
  "$tmp/presence" "$seed" < "$tmp/inputs" > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/880{1,2,3,4}.jsonl > presence.jsonl
