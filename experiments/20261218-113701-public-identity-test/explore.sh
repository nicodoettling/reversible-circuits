#!/bin/bash
set -eu
g++ -std=c++20 -O3 -march=native edges.cpp -o /tmp/fouredges1218
i=0
for mode in relay braid relaycycle braidcycle direct directcycle; do
  /tmp/fouredges1218 26 26 256 "$((7401+i))" "$mode" > "/tmp/fouredge1218-$i.jsonl" &
  i=$((i+1))
done
wait
cat /tmp/fouredge1218-{0,1,2,3,4,5}.jsonl > selected.jsonl
test "$(wc -l < selected.jsonl)" -eq 6
