#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/share-exposed-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native share.cpp -o "$tmp/share"
pids=()
for seed in 74101 74102 74103 74104;do
    "$tmp/share" "$seed" > "$tmp/$seed.jsonl" &
    pids+=("$!")
done
for pid in "${pids[@]}";do wait "$pid";done
cat "$tmp"/7410{1,2,3,4}.jsonl > share.jsonl
python3 -B share.py > share_checks.jsonl
