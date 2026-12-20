#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/twin-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native twin.cpp -o "$tmp/twin"
pids=()
for seed in 9301 9302 9303 9304; do
  (
    "$tmp/twin" "$seed" 12 128
    "$tmp/twin" "1$seed" 22 128
  ) > "$tmp/$seed.jsonl" &
  pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid"; done
cat "$tmp"/930{1,2,3,4}.jsonl > trials.jsonl
python3 -B summarize.py > summary.json
