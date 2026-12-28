#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
g++ -D_GLIBCXX_ASSERTIONS -std=c++20 -O3 peaks.cpp -o "$out/peaks"
for spec in "5 4 1" "6 4 1" "7 7 1" "8 7 100" "9 7 10000"; do
  read -r m k step <<<"$spec"
  /usr/bin/time -p "$out/peaks" "$m" "$k" "$step" 0 100 1 >"peaks$m-pilot.jsonl"
done
