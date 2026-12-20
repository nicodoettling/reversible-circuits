#!/bin/bash
set -eu
g++ -std=c++20 -O3 -march=native prefix.cpp -o /tmp/fourprefix1218
for s in 7501 7502 7503 7504; do
  (
    /tmp/fourprefix1218 1024 "$s" 1
    /tmp/fourprefix1218 1024 "1$s" 8
  ) > "/tmp/fourprefix1218-$s.jsonl" &
done
wait
cat /tmp/fourprefix1218-750{1,2,3,4}.jsonl > prefix.jsonl
test "$(wc -l < prefix.jsonl)" -eq 8
