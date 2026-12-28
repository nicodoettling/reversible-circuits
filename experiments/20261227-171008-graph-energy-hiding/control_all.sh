#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -O3 control.cpp -o "$out/control"
for spec in "5 1 peak-5-1-1" "5 4 peaks5-pilot" "6 4 fast-6-4-1" "7 7 peaks7-pilot" "7 4 fast-7-4-1" "8 7 peak-8-7-1" "9 7 fast-9-7-1"; do
  read -r m k compare <<<"$spec"
  file="control-$m-$k-1.jsonl"
  date -u >&2
  /usr/bin/time -p stdbuf -oL "$out/control" "$m" "$k" 1 0 100000 >"$file"
  python3 -B compare.py "$compare.jsonl" "$file"
done
