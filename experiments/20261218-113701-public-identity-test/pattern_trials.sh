#!/bin/bash
set -eu
bin=/tmp/fourpattern1218
g++ -std=c++20 -O3 -march=native -DLARGE test.cpp -o "$bin"
for s in 7351 7352 7353 7354; do
  (
    "$bin" 26 "$s" 26 1024 cycle 1
    "$bin" 12 "1$s" 26 512 middle 1
  ) > "/tmp/fourpat1218-$s.jsonl" &
done
wait
cat /tmp/fourpat1218-735{1,2,3,4}.jsonl > pattern.jsonl
test "$(wc -l < pattern.jsonl)" -eq 8
