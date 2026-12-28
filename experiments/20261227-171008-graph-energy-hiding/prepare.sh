#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
base=../20261226-192101-spreading-and-hiding
mkdir -p "$out"
sed 's/start<9)?7:mx/start<9)?7:8/' "$base/five.cpp" >"$out/short.cpp"
sed 's/if(k==finishWord)/if(false)/' "$base/closure.cpp" >"$out/whole.cpp"
flags=(-std=c++20 -O3 -D_GLIBCXX_ASSERTIONS -I"$base")
g++ "${flags[@]}" "$out/short.cpp" -o "$out/short"
g++ "${flags[@]}" "$out/whole.cpp" -o "$out/whole"
"$out/short" 3 1 1 1 4 > "$out/relations.jsonl"
for cut in 1 0; do
  "$out/whole" "$out/relations.jsonl" 16 9 18000000 0 "$cut" "$out/component$cut.bin" | sed 's/"reached":false/"early_stop":false/' > "whole$cut.jsonl"
  sha256sum "$out/component$cut.bin"
done
