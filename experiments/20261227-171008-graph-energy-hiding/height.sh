#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
g++ -D_GLIBCXX_ASSERTIONS -std=c++20 -O3 height.cpp -o "$out/height"
for cut in 1 0; do
    "$out/height" "$cut" "$out/component$cut.bin" >"height$cut.jsonl"
done
