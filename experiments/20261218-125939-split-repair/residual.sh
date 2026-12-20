#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/residual-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native residual.cpp -o "$tmp/residual"
python3 -B residual.py > "$tmp/inputs"
pids=()
for seed in 8701 8702 8703 8704; do
  "$tmp/residual" "$seed" < "$tmp/inputs" > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/870{1,2,3,4}.jsonl > residual.jsonl
