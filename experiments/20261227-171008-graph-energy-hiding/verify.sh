#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
base=../20261226-192101-spreading-and-hiding
for cut in 0 1; do
  if [ "$cut" = 0 ]; then
    sed -e 's/^constexpr Word I=.*/constexpr Word I={{{0,2,3},{0,1,4},{1,0,4},{0,2,3},{0,1,4},{0,2,3},{0,2,3},{0,2,3},{0,2,3}}};/' \
        -e 's/^constexpr Word J=.*/constexpr Word J={{{1,2,3},{0,1,4},{1,0,4},{0,1,4},{1,2,3},{0,2,3},{0,2,3},{0,2,3},{0,2,3}}};/' \
        -e 's/ensure(!binary_search/ensure(binary_search/' -e 's/target\\":false/target\\":true/' \
        -e 's/separating set/component/' "$base/inventory.cpp" >"$out/verify$cut.cpp"
  else
    cp "$base/inventory.cpp" "$out/verify$cut.cpp"
  fi
  g++ -D_GLIBCXX_ASSERTIONS -std=c++20 -O3 "$out/verify$cut.cpp" -o "$out/verify$cut"
  "$out/verify$cut" "$out/component$cut.bin" "$out/forms$cut" > "$out/v$cut.log"
done
sort -u "$out/forms0" "$out/forms1" >"$out/forms"
python3 -B "$base/fill_count.py" "$out/forms" "$out/counts" > classes.jsonl
for cut in 0 1; do
  grep -Fwf "$out/forms$cut" "$out/counts" >"$out/c$cut"
  "$out/verify$cut" "$out/component$cut.bin" "$out/forms$cut" "$out/c$cut" >"audit$cut.jsonl"
done
