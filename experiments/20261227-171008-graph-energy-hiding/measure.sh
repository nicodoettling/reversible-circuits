#!/bin/bash
set -euo pipefail
out=/tmp/srday
mkdir -p "$out"
if [ "$1" = "base" ]; then
    python3 -B chamber.py >chamber.jsonl
    g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 chamber.cpp -o "$out/chamber"
    for i in 0 1 4; do "$out/chamber" 96 16 2 <"$out/chamber-$i.dat"; done > chamber_pilot.jsonl
    "$out/chamber" 64 12 1 <"$out/chamber-0.dat" >heatpilot_mode.jsonl
    python3 -B heatcolumn.py 0 64 12 272 -1 >heatpilot.jsonl
    python3 -B measure.py heatpilot.jsonl heatpilot_mode.jsonl >measurepilot.jsonl
elif [ "$1" = "expanded" ]; then
    python3 -B chamber.py extended >chamber_large.jsonl
    for i in {0..9}; do
        for n in 112 128 144 168 196 232 272 312; do
            "$out/chamber" "$n" 26 2 <"$out/chamber-$i.dat"
        done
    done >modes.jsonl
    python3 -B extrapolate.py modes.jsonl >extrapolated.jsonl
elif [ "$1" = "heat" ]; then
    i="$2"
    for n in 112 128 144 168 196 232 272 312; do
        python3 -B heatcolumn.py "$i" "$n" 26 272 -1
    done >"heat$i.jsonl"
    python3 -B measure.py "heat$i.jsonl" modes.jsonl >"measured$i.jsonl"
fi
