#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/boolean-exposed-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native boolean.cpp -o "$tmp/boolean"
pids=()
for seed in 34101 34102 34103 34104;do
    "$tmp/boolean" "$seed" 22 128 > "$tmp/$seed.jsonl" &
    pids+=("$!")
done
for pid in "${pids[@]}";do wait "$pid";done
cat "$tmp"/3410{1,2,3,4}.jsonl > boolean.jsonl
python3 -B boolean.py "$tmp/boolean" > boolean_checks.jsonl
