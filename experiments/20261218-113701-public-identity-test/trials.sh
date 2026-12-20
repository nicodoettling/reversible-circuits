#!/bin/bash
set -eu
bin=/tmp/fourtest1218
g++ -std=c++20 -O3 -march=native test.cpp -o "$bin"
for s in 7201 7202 7203 7204; do
  (
    "$bin" 4 "$s" 256 48 cycle 1
    "$bin" 3 "1$s" 82 128 cycle 1
    "$bin" 4 "2$s" 32 4096 cycle 1
    "$bin" 5 "3$s" 24 2048 middle 1
  ) > "/tmp/fourwalk1218-$s.jsonl" &
done
wait
cat /tmp/fourwalk1218-720{1,2,3,4}.jsonl > dense.jsonl
test "$(wc -l < dense.jsonl)" -eq 16
