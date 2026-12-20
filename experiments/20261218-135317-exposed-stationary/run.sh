#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/rev-exposed-1218.XXXXXX)
g++ -std=c++20 -O3 -march=native exposure.cpp -o "$tmp/exposure"
pids=()
for seed in 14101 14102 14103 14104 24101 24102 24103 24104; do
    if ((seed<20000));then L=12; N=128; else L=22; N=64; fi
    "$tmp/exposure" "$seed" "$L" "$N" > "$tmp/$seed.jsonl" &
    pids+=("$!")
done
for pid in "${pids[@]}";do wait "$pid";done
cat "$tmp"/{1,2}410{1,2,3,4}.jsonl > trials.jsonl
python3 -B stats.py > results.jsonl
