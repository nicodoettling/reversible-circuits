#!/bin/bash
set -eu
g++ -std=c++20 -O3 -march=native edges.cpp -o /tmp/fourrep1218
for s in 7601 7602 7603 7604; do
  (
    /tmp/fourrep1218 26 26 512 "$s" relaycycle
    /tmp/fourrep1218 26 40 64 "1$s" relaycycle
  ) > "/tmp/fourrep1218-$s.jsonl" &
done
wait
cat /tmp/fourrep1218-760{1,2,3,4}.jsonl > repeat.jsonl
test "$(wc -l < repeat.jsonl)" -eq 8
