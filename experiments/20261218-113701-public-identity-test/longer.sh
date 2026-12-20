#!/bin/bash
set -eu
g++ -std=c++20 -O3 -march=native edges.cpp -o /tmp/fourlong1218
for s in 7701 7702 7703 7704; do
  /tmp/fourlong1218 26 52 128 "$s" relaycycle > "/tmp/fourlong1218-$s.jsonl" &
done
wait
cat /tmp/fourlong1218-770{1,2,3,4}.jsonl > longer.jsonl
test "$(wc -l < longer.jsonl)" -eq 4
