#!/bin/bash
# Run in a disposable copy with its sibling 26 December experiment.
# Existing local data files with the same names are replaced inside this directory.
# No random draws. Python bytecode disabled. Only one large process at a time.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p /tmp/srday
run_check() {
  local name=$1
  shift
  python3 -B "$name.py" "$@" >"$name.jsonl"
}
case "$1" in
fast)
  # display.py also reads extras.jsonl (sparse) and eleven.jsonl (ranktwo).
  for name in check switch_check thermal partner front_check loss_check display tracedges rankthree tiny pairs native orient count slow robust potential fabric offers renaming balance shells; do
    run_check "$name"
  done
  ;;
heights)
  bash prepare.sh
  bash verify.sh
  bash height.sh
  bash rigid.sh
  ;;
barriers)
  bash pilot.sh
  for p in "7 4 100" "5 1 1" "8 7 1"; do
    read -r m k step <<<"$p"
    /tmp/srday/peaks "$m" "$k" "$step" 0 100000 1 >"peak-$m-$k-$step.jsonl"
  done
  bash build_fast.sh
  for p in "5 1 1" "6 4 1" "7 4 100" "8 7 100" "9 7 10000" "7 4 1" "9 7 1"; do
    read -r m k step <<<"$p"
    /tmp/srday/fast "$m" "$k" "$step" 0 100000 1 >"fast-$m-$k-$step.jsonl"
  done
  python3 -B reduce.py peak-5-1-1.jsonl fast-6-4-1.jsonl fast-7-4-1.jsonl peak-8-7-1.jsonl fast-9-7-1.jsonl >reduced.jsonl
  bash second.sh
  bash control_all.sh >coverage.jsonl
  for m in 5 6; do
    /tmp/srday/fast "$m" 3 1 0 100000 1 >"fast-$m-3-1.jsonl"
    /tmp/srday/control "$m" 3 1 0 100000 >"control-$m-3-1.jsonl"
    python3 -B compare.py "fast-$m-3-1.jsonl" "control-$m-3-1.jsonl"
  done >small.jsonl
  run_check six
  run_check sharp
  ;;
sparse)
  run_check sparse
  run_check five_loss
  g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -O3 unicycle.cpp -o /tmp/srday/unicycle
  /tmp/srday/unicycle 6 6 >unicycle.jsonl
  run_check motifs unicycle.jsonl
  /tmp/srday/unicycle 7 7 >u7.jsonl
  python3 -B motifs.py u7.jsonl >m7.jsonl
  for name in extras sealed signs; do run_check "$name"; done
  run_check ridge 300000
  ;;
ranktwo)
  python3 -B eleven.py 7 0 >seven_check.jsonl
  python3 -B eleven.py 9 0 >nine_check.jsonl
  python3 -B eleven.py 11 1000000 >eleven_pilot.jsonl
  run_check eleven 11 0
  python3 -B replay.py 7 0 >seven_replay.jsonl
  python3 -B replay.py 11 250000 >eleven_start.jsonl
  python3 -B replay.py 11 0 >eleven_replay.jsonl
  python3 -B match.py >matched.jsonl
  run_check criterion
  run_check walls_check
  run_check eightridge 300000 0
  python3 -B collect_heights.py >allheights.jsonl
  ;;
rankthree)
  python3 -B evenrank.py 4 2 0 >even4.jsonl
  python3 -B evenrank.py 6 2 0 >even6.jsonl
  python3 -B evenrank.py 10 16 500000 >evenpilot.jsonl
  for n in 8 10; do
    k=8
    if [ "$n" = 10 ]; then k=64; fi
    python3 -B evenrank.py "$n" "$k" 0 >"even$n.jsonl"
    python3 -B conjugate.py "$n" even >"join$n.jsonl"
    python3 -B opposite.py "$n" "$k" 0 >"opposite$n.jsonl"
    python3 -B conjugate.py "$n" opposite >"checked$n.jsonl"
  done
  run_check increment
  ;;
modes)
  bash measure.sh base
  bash measure.sh expanded
  ;;
heat)
  # Run after modes for the same component inputs.
  g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 fixed.cpp -o /tmp/srday/fixed
  run_check accelerated
  for c in 0 1 3; do bash measure.sh heat "$c"; done
  ;;
work)
  # Run after modes for the components and heat for posterior data.
  g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 fixed.cpp -o /tmp/srday/fixed
  python3 -B thermometer.py 0 112 >thermal_pilot.jsonl
  python3 -B readwork.py thermal_pilot.jsonl >thermal_read_pilot.jsonl
  bash thermal_series.sh 0 1 2 3 4
  bash tiles.sh
  python3 -B direct.py >direct.jsonl
  python3 -B direct.py 16 >direct16.jsonl
  python3 -B thermometer.py 5 112 128 144 168 196 232 >level5.jsonl
  cp /tmp/srday/tiled /tmp/srday/fixed
  python3 -B thermometer.py 5 272 312 >>level5.jsonl
  python3 -B readwork.py level5.jsonl >readout5.jsonl
  python3 -B three.py level0.jsonl level1.jsonl >three_pilot.jsonl
  python3 -B three.py level{0..5}.jsonl >three.jsonl
  python3 -B coin.py heat0.jsonl heat1.jsonl heat3.jsonl >coin.jsonl
  bash proxy.sh
  python3 -B proxy.py --stress >stress.jsonl
  ;;
summary)
  python3 -B summarize.py >results.jsonl
  ;;
pdf)
  for doc in *.tex; do
    if grep -Fq '\begin{document}' "$doc"; then
      latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/srday "$doc"
      cp "/tmp/srday/$(basename "$doc" .tex).pdf" .
    fi
  done
  ;;
all)
  for task in heights barriers sparse ranktwo rankthree fast modes heat work summary pdf; do
    bash reproduce.sh "$task"
  done
  ;;
*) echo "Select fast, heights, barriers, sparse, ranktwo, rankthree, modes, heat, work, summary, pdf or all" >&2
   exit 2 ;;
esac
