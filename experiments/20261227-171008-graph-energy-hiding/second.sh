#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -O3 control.cpp -o "$out/control"
for spec in "5 4 1" "6 4 1" "7 7 1" "8 7 250" "9 7 10000" "7 4 80"; do
  read -r m k s <<<"$spec"
  /usr/bin/time -p stdbuf -oL "$out/control" "$m" "$k" "$s" 0 100000 >"control-$m-$k-$s.jsonl"
done
