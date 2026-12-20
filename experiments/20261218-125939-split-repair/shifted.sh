#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/strat-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native shifted.cpp -o "$tmp/stratum"
pids=()
for seed in 8401 8402 8403 8404; do
  (
    "$tmp/stratum" "$seed" 26 192
  ) > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/840{1,2,3,4}.jsonl > shifted.jsonl
