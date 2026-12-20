#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/strat-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native stratum.cpp -o "$tmp/stratum"
pids=()
for seed in 8311 8312 8313 8314; do
  (
    "$tmp/stratum" "$seed" 26 256
    "$tmp/stratum" "1$seed" 40 64
  ) > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/831{1,2,3,4}.jsonl > conditional.jsonl
