#!/usr/bin/env bash
# Run from this directory. Each replay uses a fresh scratch directory.
set -euo pipefail
src="$(pwd -P)"
b="$(mktemp -d /tmp/static26-replay-XXXXXXXX)"
echo "Replay directory $b"
test -f "$src/guide.tex"
mode=${1:-check}
if [ "$mode" = check ]; then
    python3 -B review.py > "$b/review.jsonl"
    cmp review.jsonl "$b/review.jsonl"
    python3 -B sample.py summary sample.jsonl > "$b/sampled.jsonl"
    cmp sampled.jsonl "$b/sampled.jsonl"
    python3 -B compare.py 3 4 > "$b/comparison.jsonl"
    cmp comparison.jsonl "$b/comparison.jsonl"
    python3 -B comparison_layers.py > "$b/layer_bounds.jsonl"
    cmp layer_bounds.jsonl "$b/layer_bounds.jsonl"
    cat "$b/review.jsonl" "$b/layer_bounds.jsonl"
    exit
fi
if [ "$mode" = pdf ]; then
    for doc in *.tex; do
        if [ "$doc" != preamble.tex ]; then
            latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$b" "$doc" > "$b/$doc.build"
        fi
    done
    exit
fi
case "$mode" in
    all|graphs|short|checks|layers|sample) ;;
    *) echo "Use check, pdf, all, graphs, short, checks, layers or sample" >&2; exit 2 ;;
esac
cp *.py *.cpp *.hpp "$b/"
cd "$b"
build() {
    local out=$1 file=$2
    shift 2
    nice -n 16 g++ -std=c++20 -Wall -Wextra -O3 "$@" "$file.cpp" -o "$b/$out"
}
if [ "$mode" = all ] || [ "$mode" = graphs ] || [ "$mode" = short ]; then
    for f in patterns deletion truth cores hubs linear; do build "$f" "$f"; done
    nice -n 16 "$b/patterns" 5 15 5 > patterns.csv
    nice -n 16 "$b/deletion" > deletion.csv
    nice -n 16 "$b/truth" > truth.csv 2> deletion_truth.csv
    cut -d, -f1-5 patterns.csv | cmp - truth.csv
    cut -d, -f1-4 deletion.csv | cmp - deletion_truth.csv
    python3 -B verify_patterns.py > verification.jsonl
    nice -n 16 "$b/cores" > cores.csv
    nice -n 16 "$b/hubs" > hubs.csv
    nice -n 16 "$b/linear" > linear.jsonl
    build ideals ideals -mpopcnt
    nice -n 16 "$b/ideals" 9 > ideals.jsonl
    for f in patterns.csv deletion.csv truth.csv deletion_truth.csv verification.jsonl cores.csv hubs.csv linear.jsonl ideals.jsonl; do
        cmp "$f" "$src/$f"
    done
fi
if [ "$mode" = all ] || [ "$mode" = graphs ]; then
    build two two
    build cert two -DCERTIFICATE -mpopcnt
    build full two -DFULL_BENCH -mpopcnt
    build aug two -DCERTIFICATE -DAUGMENT -mpopcnt
    for n in 3 4; do
        nice -n 16 "$b/two" "$n" generate "$b/orbits$n"
        nice -n 16 "$b/two" "$n" read "$b/orbits$n" > "graph$n.jsonl"
        nice -n 16 "$b/full" "$n" read "$b/orbits$n" > "full$n.jsonl" 2> "$b/full$n.log"
    done
    nice -n 16 "$b/cert" 3 read "$b/orbits3" > spectrum3.jsonl
    nice -n 16 env TO=4095 "$b/cert" 4 read "$b/orbits4" > spectrum4s.jsonl 2> "$b/small.log"
    nice -n 16 env FROM=4096 "$b/cert" 4 read "$b/orbits4" > spectrum4l.jsonl 2> "$b/large.log"
    nice -n 16 env KEEP=16 "$b/aug" 3 read "$b/orbits3" > augmented3.jsonl
    nice -n 16 env KEEP=16 TO=4095 "$b/aug" 4 read "$b/orbits4" > augmented4s.jsonl 2> "$b/a4s.log"
    nice -n 16 env KEEP=16 FROM=4096 "$b/aug" 4 read "$b/orbits4" > augmented4l.jsonl 2> "$b/a4l.log"
    build overlap overlap -mpopcnt
    nice -n 16 "$b/overlap" 3 cert 0 > overlap3.jsonl
    for x in 3334930014790 3463796001040; do
        nice -n 16 "$b/overlap" 4 info "$x"
    done > overlap4.jsonl
    build ground ground -mpopcnt
    nice -n 16 "$b/ground" 3 0 300 > ground3.jsonl 2> "$b/g3.log"
    for x in 3334930014790 3463796001040; do
        nice -n 16 "$b/ground" 4 "$x" 16000 > "ground$x.jsonl" 2> "$b/g$x.log"
    done
    nice -n 16 python3 -B replay.py > results.jsonl
fi
if [ "$mode" = all ] || [ "$mode" = checks ]; then
    for pair in sharp:sharp seed_check:seeds local_checks:local guard:guard compatibility:compatibility rotate:rotate lift:lift variation:variation lists:lists; do
        nice -n 16 python3 -B "${pair%:*}.py" > "${pair#*:}.jsonl"
        cmp "${pair#*:}.jsonl" "$src/${pair#*:}.jsonl"
    done
fi
if [ "$mode" = all ] || [ "$mode" = layers ]; then
    if [ "$mode" = layers ]; then
        build overlap overlap -mpopcnt
        nice -n 16 "$b/overlap" 3 cert 0 > overlap3.jsonl
    fi
    nice -n 16 "$b/overlap" 4 info 8976537839380 > overlap128.jsonl
    build observation ground -mpopcnt -DOBSERVATION
    build layers ground -mpopcnt -DOBSERVATION -DCOARSE
    build quot ground -mpopcnt -DOBSERVATION -DCOARSE -DQUOTIENT
    for stage in observation layers quot; do
        prefix=$stage
        if [ "$stage" = observation ]; then prefix=observed; fi
        nice -n 16 "$b/$stage" 3 306 300 > "${prefix}3.jsonl" 2> "$b/${prefix}3.log"
        nice -n 16 "$b/$stage" 4 8976537839380 1600 > "${prefix}4.jsonl" 2> "$b/${prefix}4.log"
    done
    cp "$src/sample.jsonl" .
    python3 -B compare.py 3 4 > comparison.jsonl
    python3 -B comparison_layers.py > layer_bounds.jsonl
fi
if [ "$mode" = all ] || [ "$mode" = sample ]; then
    build sample ground -mpopcnt -DSAMPLED
    # The prefix length depends on machine speed. The archived run reached 268.
    nice -n 16 python3 -B sample.py run "$b/sample" > sample.jsonl 2> "$b/sample.log"
    python3 -B sample.py summary sample.jsonl > sampled.jsonl
fi
echo "Replay results are in $b"
