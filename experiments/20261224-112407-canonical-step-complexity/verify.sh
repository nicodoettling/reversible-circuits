#!/usr/bin/env bash
# Recompute the deterministic checks and build fresh copies outside the tree.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d /tmp/toffoli-dec24.XXXXXXXX)"
printf 'Validation outputs in %s\n' "$out"

compare_check() {
    local output_name="$1"
    shift
    python3 -B "$@" > "$out/$output_name"
    cmp "$out/$output_name" "$output_name"
    printf 'Verified %-24s %s rows\n' "$output_name" "$(wc -l < "$output_name")"
}

compare_check results.jsonl check_step.py
compare_check posterior.jsonl check_posterior.py
compare_check precision.jsonl check_precision.py
compare_check average.jsonl check_average.py
compare_check choice.jsonl check_choice.py
compare_check majority.jsonl check_majority.py
compare_check single.jsonl check_single.py
compare_check transfer.jsonl check_transfer.py
compare_check short.jsonl check_short.py
compare_check queries.jsonl check_queries.py
compare_check release.jsonl check_release.py
compare_check seam.jsonl check_seam.py
compare_check score.jsonl check_score.py
compare_check ordinary.jsonl check_ordinary.py
compare_check last.jsonl check_last.py
compare_check common.jsonl check_common.py
compare_check subset.jsonl check_subset.py
compare_check records.jsonl check_records.py
compare_check flow.jsonl check_flow.py
compare_check ranking.jsonl check_ranking.py
compare_check cuttime.jsonl check_cuttime.py
compare_check proofsearch.jsonl check_proofsearch.py
compare_check smallblocks.jsonl check_smallblocks.py
compare_check dense.jsonl check_dense.py
compare_check native.jsonl check_native.py
compare_check orders.jsonl check_orders.py
compare_check second.jsonl check_second.py
compare_check moments.jsonl check_moments.py
compare_check roots.jsonl check_roots.py
compare_check companion.jsonl check_companion.py
compare_check limits.jsonl check_limits.py
compare_check certainty.jsonl check_certainty.py
compare_check anchored.jsonl check_anchored.py
compare_check slot.jsonl check_slot.py
compare_check matched.jsonl check_matched.py
compare_check balanced.jsonl check_balanced.py
compare_check cover.jsonl check_cover.py
compare_check difference.jsonl check_difference.py
compare_check tapes.jsonl check_tapes.py
compare_check interleavings.jsonl check_interleavings.py
compare_check recordtapes.jsonl check_recordtapes.py
compare_check encoding.jsonl check_encoding.py
compare_check signed.jsonl check_signed.py
compare_check selector.jsonl check_selector.py
compare_check replies.jsonl check_replies.py
compare_check twocalls.jsonl check_twocalls.py
compare_check fixedrecords.jsonl check_fixedrecords.py
compare_check references.jsonl check_references.py
compare_check oracle.jsonl check_oracle.py
compare_check third.jsonl check_third.py
compare_check sre.jsonl check_sre.py
compare_check planted.jsonl check_planted.py
compare_check converse.jsonl check_converse.py
compare_check entropy.jsonl check_entropy.py
compare_check pair.jsonl check_pair.py
compare_check symmetry.jsonl check_symmetry.py
compare_check spacing.jsonl check_spacing.py
compare_check three.jsonl check_three.py
compare_check compiler.jsonl check_compiler.py
compare_check trajectory.jsonl check_trajectory.py
compare_check ties.jsonl check_ties.py
compare_check separation.jsonl check_separation.py
compare_check public.jsonl check_public.py
compare_check depth.jsonl check_depth.py
compare_check interpolation.jsonl check_interpolation.py
compare_check retraction.jsonl check_retraction.py
compare_check robust.jsonl check_robust.py
compare_check boolean.jsonl check_boolean.py

for doc in overview step posterior precision average choice majority single transfer short queries release seam score ordinary last common subset records flow ranking cuttime proofsearch smallblocks dense native orders second moments roots companion limits certainty anchored slot matched balanced cover difference tapes interleavings recordtapes encoding signed selector replies twocalls fixedrecords references oracle third sre planted converse entropy pair symmetry spacing three compiler trajectory ties separation public depth interpolation retraction robust guide boolean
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
