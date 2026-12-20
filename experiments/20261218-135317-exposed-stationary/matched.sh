#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/paired-exposed-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native matched.cpp -o "$tmp/matched"
pids=()
for seed in 54101 54102 54103 54104 64101 64102 64103 64104;do
    "$tmp/matched" "$((seed>60000))" "$seed" > "$tmp/$seed.jsonl" &
    pids+=("$!")
done
for pid in "${pids[@]}";do wait "$pid";done
cat "$tmp"/{5,6}410{1,2,3,4}.jsonl > matched.jsonl
python3 -B matched.py > matched_checks.jsonl
