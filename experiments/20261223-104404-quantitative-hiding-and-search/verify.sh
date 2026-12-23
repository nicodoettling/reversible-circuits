#!/usr/bin/env bash
# Recompute the deterministic checks and build fresh copies outside the tree.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d /tmp/toffoli-dec23.XXXXXXXX)"
printf 'Validation outputs in %s\n' "$out"

compare_check() {
    local output_name="$1"
    shift
    python3 -B "$@" > "$out/$output_name"
    cmp "$out/$output_name" "$output_name"
    printf 'Verified %-24s %s rows\n' "$output_name" "$(wc -l < "$output_name")"
}

compare_check results.jsonl check_quantum.py
compare_check erasure.jsonl check_erasure.py
compare_check entropy.jsonl check_entropy.py
compare_check locality.jsonl check_locality.py
compare_check masked.jsonl check_masked.py
compare_check links.jsonl check_links.py
compare_check calibration.jsonl check_calibration.py
compare_check prefix.jsonl check_prefix.py
compare_check sparse.jsonl check_sparse.py
compare_check reuse.jsonl check_reuse.py
compare_check limited.jsonl check_limited.py
compare_check worstcase.jsonl check_worstcase.py
compare_check expansion.jsonl check_expansion.py
compare_check threshold.jsonl check_threshold.py
compare_check linear.jsonl check_linear.py
compare_check margin.jsonl check_margin.py
compare_check direction.jsonl check_direction.py
compare_check onebit.jsonl check_onebit.py
compare_check tilt.jsonl check_tilt.py
compare_check stationarity.jsonl check_stationarity.py
compare_check four.jsonl check_four.py
compare_check packets.jsonl check_packets.py
compare_check replay.jsonl check_replay.py
compare_check products.jsonl check_products.py
compare_check pairs.jsonl check_pairs.py
compare_check squares.jsonl check_squares.py
compare_check cut.jsonl check_cut.py
compare_check hardcore.jsonl check_hardcore.py
compare_check rate.jsonl check_rate.py
compare_check samples.jsonl check_samples.py
compare_check time.jsonl check_time.py
compare_check geometry.jsonl check_geometry.py
compare_check hitting.jsonl check_hitting.py
compare_check scales.jsonl check_scales.py
compare_check overlap.jsonl check_overlap.py
compare_check selective.jsonl check_selective.py
compare_check position.jsonl check_position.py
compare_check swap.jsonl check_swap.py
compare_check trace.jsonl check_trace.py
compare_check orders.jsonl check_orders.py
compare_check persistent.jsonl check_persistent.py
compare_check interval.jsonl check_interval.py
compare_check analytic.jsonl check_analytic.py
compare_check records.jsonl check_records.py
compare_check seam.jsonl check_seam.py
compare_check light.jsonl check_light.py
compare_check rigidity.jsonl check_rigidity.py
compare_check global.jsonl check_global.py
compare_check trees.jsonl check_trees.py
compare_check pruning.jsonl check_pruning.py
compare_check histories.jsonl check_histories.py
compare_check free.jsonl check_free.py
compare_check point.jsonl check_point.py
compare_check verifiers.jsonl check_verifiers.py
compare_check inverse.jsonl check_inverse.py
compare_check bridge.jsonl check_bridge.py
compare_check doubling.jsonl check_doubling.py
compare_check alphabet.jsonl check_alphabet.py
compare_check confidence.jsonl check_confidence.py
compare_check answer.jsonl check_answer.py
compare_check colors.jsonl check_colors.py
compare_check repeats.jsonl check_repeats.py
compare_check positive.jsonl check_positive.py
compare_check action.jsonl check_action.py
compare_check small.jsonl check_small.py
compare_check optimal.jsonl check_optimal.py
compare_check forecast.jsonl check_forecast.py
compare_check longforecast.jsonl check_longforecast.py
compare_check guess.jsonl check_guess.py
compare_check reach.jsonl check_reach.py
compare_check contacts.jsonl check_contacts.py
compare_check curvature.jsonl check_curvature.py
compare_check whole.jsonl check_whole.py

for doc in guide sparse reuse limited worstcase classifications expansion prefix residual locality quantum public masked witness links calibration permutable erasure layers entropy tails threshold linear margin direction onebit tilt stationarity four packets replay products pairs squares cut hardcore rate samples time geometry hitting scales overlap selective position swap trace orders persistent interval analytic records seam light rigidity global trees pruning histories free point verifiers inverse bridge doubling alphabet confidence answer colors repeats positive action small optimal forecast longforecast guess reach contacts curvature whole
do
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$out" "$doc.tex" > "$out/$doc.build" 2>&1
    if grep -nE 'Warning|Overfull|Underfull|Error|undefined' "$out/$doc.log"
    then
        printf 'Check warnings for %s\n' "$doc" >&2
        exit 1
    fi
    pdftotext -layout "$out/$doc.pdf" "$out/$doc.txt"
    pdftotext -layout "$doc.pdf" "$out/$doc.current.txt"
    cmp "$out/$doc.txt" "$out/$doc.current.txt"
    printf 'Verified %s and matching text in %s.pdf\n' "$doc.tex" "$doc"
done
