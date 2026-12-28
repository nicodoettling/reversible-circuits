#!/bin/bash
set -euo pipefail
out=${1:-/tmp/srday}
base=../20261226-192101-spreading-and-hiding
flags=(-std=c++20 -D_GLIBCXX_ASSERTIONS -O3 -I"$base")
sed -e 's/if(k==finishWord)/if(false)/;s/^int letter(/uint16_t letter(/' \
   -e '/^    if(source)swap/i\    u={letter(0,1,3),letter(1,3,4),letter(0,1,2),letter(2,3,4),letter(0,2,3),a,a}; v={u[1],u[4],u[2],u[0],u[3],a,a};' \
   "$base/closure.cpp" >"$out/rigid.cpp"
g++ "${flags[@]}" "$out/rigid.cpp" -o "$out/rigid"
"$out/rigid" "$out/relations.jsonl" 16 7 12000000 0 0 "$out/rigid.bin" | sed 's/"reached":false/"early_stop":false/' >rigid.jsonl
sed -e 's/<Gate,9>/<Gate,7>/g;s/<Gate,5>/<Gate,3>/g' \
   -e 's/^constexpr Gate .*/constexpr Gate a={0,1,3},b={1,3,4},c={0,1,2},d={2,3,4},e={0,2,3},p={5,6,7};/' \
   -e 's/^    auto src=.*/    auto src=label(Word{a,b,c,d,e,p,p});/' \
   -e 's/^    auto dst=.*/    auto dst=label(Word{b,e,c,a,d,p,p});/' \
   -e 's/H==6/H==3/;s/levels\[lo\]==6/levels[lo]==3/' \
   -e 's/array<int,6>/array<int,4>/;s/pos<6/pos<4/;s/j<9/j<7/' height.cpp >"$out/hrig.cpp"
g++ "${flags[@]}" "$out/hrig.cpp" -o "$out/hrig"
"$out/hrig" 0 "$out/rigid.bin" >hrig.jsonl
sed -e 's/27-byte/21-byte/g;s/)\*9/)*7/g' \
    -e 's/<Letter,9>/<Letter,7>/g' \
    -e 's/^constexpr Word I=.*/constexpr Word I={{{0,1,3},{1,3,4},{0,1,2},{2,3,4},{0,2,3},{0,2,3},{0,2,3}}};/' \
    -e 's/^constexpr Word J=.*/constexpr Word J={{{1,3,4},{0,2,3},{0,1,2},{0,1,3},{2,3,4},{0,2,3},{0,2,3}}};/' \
    -e 's/==27/==21/;s/),27/),21/;s/,9,first/,7,first/g' \
    -e 's/ensure(!binary_search/ensure(binary_search/;s/target\\":false/target\\":true/' \
    -e 's/separating set/component/;s/pos<6/pos<4/' \
    -e 's/Letter outside\[5\]/Letter outside[3]/;s/l<9/l<7/;s/outside,5,first/outside,3,first/' \
    "$base/inventory.cpp" >"$out/arig.cpp"
g++ -D_GLIBCXX_ASSERTIONS -std=c++20 -O3 "$out/arig.cpp" -o "$out/arig"
"$out/arig" "$out/rigid.bin" "$out/rigid.forms" >"$out/rigid.log"
python3 -B "$base/fill_count.py" "$out/rigid.forms" "$out/rigid.counts" >classrig.jsonl
"$out/arig" "$out/rigid.bin" "$out/rigid.forms" "$out/rigid.counts" >arig.jsonl
