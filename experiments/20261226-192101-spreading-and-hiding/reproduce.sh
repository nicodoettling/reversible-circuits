#!/usr/bin/env bash
# Run from this directory. The optional second argument is a private scratch path.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
mode="${1:-checks}"
if [[ $# -ge 2 ]]; then
    mkdir -p -- "$2"
    root="$(cd "$2" && pwd)"
else
    root="$(mktemp -d)"
fi
test "$root" != "$src"
mkdir -p "$root/data" "$root/replay"
echo "Mode $mode, scratch $root"
cd "$root/replay"
cp "$src"/*.cpp "$src"/*.py "$src"/*.in "$src"/*.tex "$src/targeted.paths" .
d="$root/data"
compile_piece() {
    local unit="$1"
    shift
    local flags=(-O3 -march=native)
    if [[ "$mode" == assertions ]]; then
        flags=(-O2 -D_GLIBCXX_ASSERTIONS -fsanitize=undefined -fno-sanitize-recover=all)
    fi
    g++ -std=c++20 "${flags[@]}" -Wall -Wextra "$@" "$unit.cpp" -o "$d/$unit"
}
run_check() {
    local unit="$1"
    shift
    nice -n 19 python3 -B -u "$unit.py" "$@" > "$unit.jsonl"
}
check_model() {
    if ! test -s rigid.jsonl; then cp "$src/rigid.jsonl" .; fi
    for name in clocks erasure records center pad extract colors inversions triples bias location locrecords connector trace residue histogram rounding benchmark boundary critical frozen rigid_cycle identity_core; do
        run_check "$name"
    done
}
early_checks() {
    # Two searches with restricted rules and the blocked seven-generator prefix.
    test -s "$d/relators.jsonl"
    compile_piece local
    compile_piece cosets
    compile_piece closure
    local name goal nodes
    for goal in comm nat prefix; do
        case "$goal" in
            comm) name=reach5; nodes=1000000 ;;
            nat) name=nat; nodes=2200000 ;;
            prefix) name=prefix7 ;;
        esac
        local rc=0
        if [[ "$goal" == prefix ]]; then
             nice -n 19 "$d/cosets" 0134672589ab 7 7 6 1 2000000 > "$d/$name.out" 2>"$d/$name.log" || rc=$?
        else
             nice -n 19 "$d/local" "$goal" 0 "$nodes" 1 > "$d/$name.out" 2>"$d/$name.log" || rc=$?
        fi
        test "$rc" = 3
        python3 -c 'import json,sys; print(json.dumps(dict(search=sys.argv[1],code=int(sys.argv[2]),last=open(sys.argv[3]).read().splitlines()[-1])))' "$goal" "$rc" "$d/$name.log" >"$name.jsonl"
    done
    nice -n 19 "$d/closure" "$d/relators.jsonl" 16 9 12000000 0 >closure9.jsonl 2>"$d/closure9.log"
}
algebra_checks() {
    run_check balls four five
    run_check faceproof
    run_check support_checks
    sed -e 's/constexpr int mx=8/constexpr int mx=6/' wide.cpp > widesix.cpp
    compile_piece widesix
    nice -n 19 "$d/widesix" 3 1 1 > sixwords.jsonl
    compile_piece cosets
    compile_piece face
    compile_piece wide
    local order=0134672589ab
    nice -n 19 "$d/cosets" "$order" 6 6 0 1 2000000 > cosets.jsonl
    nice -n 19 "$d/cosets" "$order" 9 9 6 1 800000 > fix.jsonl
    nice -n 19 "$d/cosets" "$order" 12 12 9 1 800000 > last.jsonl
    nice -n 19 "$d/cosets" "$order" 12 12 6 1 4000000 > full.jsonl
    nice -n 19 "$d/face" aUdXVbSY 0 1 1 1500000 > face.jsonl
    nice -n 19 "$d/face" aUdXVbSY 0 0 1 800000 > plain.jsonl
    nice -n 19 "$d/wide" 7 1 1 > wide.jsonl
    nice -n 19 "$d/wide" 7 0 0 > fullwide.jsonl
}
relator_tables() {
    compile_piece five
    compile_piece reverse
    nice -n 16 "$d/five" 3 1 0 997 10 > pilot.jsonl 2>"$d/pilot.log"
    nice -n 16 "$d/five" 3 1 1 1 4 > "$d/relators.jsonl" 2>"$d/relators.log"
    grep -v '"kind":"remaining"' "$d/relators.jsonl" > totals.jsonl
    if [[ "$mode" == single ]]; then
        test -s "$d/reverse.jsonl"
    else
        nice -n 16 "$d/reverse" 4 10 1 2 >"$d/reverse.jsonl" 2>"$d/reverse.log"
    fi
    run_check orbits "$d/relators.jsonl" "$d/reverse.jsonl"
    run_check rigid "$d/relators.jsonl"
}
separation() {
    test -s "$d/relators.jsonl"
    compile_piece literal
    compile_piece closure
    compile_piece inventory
    run_check island 500000
    for n in 5 6 7 8; do nice -n 19 "$d/literal" "$n" 7 50000; done >literal.jsonl
    nice -n 19 "$d/literal" 5 9 1700000 >literal9.jsonl 2>"$d/literal9.log"
    for w in 5 6 7 8 13; do nice -n 19 "$d/closure" "$d/relators.jsonl" "$w" 7 6000 0; done >closure7.jsonl
    nice -n 19 "$d/closure" "$d/relators.jsonl" 5 9 400000 0 >closure5.jsonl
    nice -n 19 "$d/closure" "$d/relators.jsonl" 6 9 5000000 0 >closure6.jsonl 2>"$d/closure6.log"
    nice -n 19 "$d/closure" "$d/relators.jsonl" 16 9 12000000 0 1 "$d/island.bin" >cut1.jsonl 2>"$d/cut1.log"
    sha256sum "$d/island.bin"
    nice -n 19 "$d/inventory" "$d/island.bin" "$d/forms" >"$d/inventory.jsonl"
    run_check fill_count "$d/forms" "$d/counts"
    nice -n 19 "$d/inventory" "$d/island.bin" "$d/forms" "$d/counts" >inventory.jsonl
}
base_paths() {
    test -s "$d/relators.jsonl"
    compile_piece paths
    compile_piece retry
    nice -n 19 "$d/paths" "$d/relators.jsonl" 1 8000 79 250000 2 4 > "$d/ppilot2" 2>"$d/ppilot2.log"
    nice -n 19 python3 -B proof_paths.py "$d/relators.jsonl" "$d/ppilot2" 1 79 8000 > checks_pilot.jsonl
    nice -n 16 "$d/paths" "$d/relators.jsonl" 1 99999999 1 250000 2 4 > "$d/physical.paths" 2>"$d/paths.log"
    run_check classify "$d/relators.jsonl" "$d/physical.paths" "$d/reps"
    nice -n 16 "$d/retry" "$d/relators.jsonl" 250000 6 9 1 <"$d/reps" >"$d/second.paths" 2>"$d/secondpaths.log"
    nice -n 16 python3 -B assemble.py "$d/relators.jsonl" "$d/physical.paths" "$d/combined" "$d/remaining" "$d/second.paths" >"$d/phaseB.jsonl"
}
search_targets() {
    # Optional. Eight verified witnesses are distributed in targeted.paths.
    # Recreate the unresolved set even after replay of earlier certificates.
    nice -n 16 python3 -B assemble.py "$d/relators.jsonl" "$d/physical.paths" "$d/combined" "$d/remaining" "$d/second.paths" >"$d/phaseB.jsonl"
    test -s "$d/remaining"
    compile_piece packed5
    python3 -B alphabets.py "$d"
    nice -n 19 "$d/packed5" "$d/relators.jsonl" 1800000 11 2 <"$d/remaining" >"$d/packed2.paths" 2>"$d/packed2.log"
    run_check varied "$d" "$d/packed2.paths" "$d/remaining"
    awk 'NF>3' "$d"/{packed2,cross4,cross3}.paths >"$d/found"
    cmp targeted.paths "$d/found"
}
compose_paths() {
    compile_piece shuttle
    nice -n 19 "$d/shuttle" "$d/relators.jsonl" 650000 6 <macros.in >"$d/macros.paths" 2>"$d/macros.log"
    nice -n 19 "$d/shuttle" "$d/relators.jsonl" 300000 6 <nested.in >"$d/nested.paths" 2>"$d/nested.log"
    run_check compose "$d" "$d/joined.paths"
    run_check shorten "$d" "$d/shortened.paths"
    run_check rotate "$d" "$d/rotate.paths"
}
check_paths() {
    test -s "$d/physical.paths"
    local tag="$1"
    shift
    local opts=()
    if [[ -z "$tag" ]]; then opts=(--last-witness); fi
    nice -n 19 python3 -B assemble.py "${opts[@]}" "$d/relators.jsonl" "$d/physical.paths" "$d/assembled$tag" "$d/remaining-proof$tag" "$d/second.paths" targeted.paths "$@" >"assembled$tag.jsonl"
    test ! -s "$d/remaining-proof$tag"
    nice -n 19 python3 -B proof_paths.py "$d/relators.jsonl" "$d/physical.paths" 1 1 99999999 "$d/assembled$tag" >"proof_paths$tag.jsonl" 2>"$d/verify$tag.log"
}
earlier_checks() {
    check_paths "" "$d/joined.paths"
    check_paths 23 "$d/shortened.paths"
}
path_checks() {
    compose_paths
    check_paths 19 "$d/shortened.paths" "$d/rotate.paths"
}
secondary_checks() {
    # Additional discovery runs. Requires the search_targets stage.
    nice -n 19 "$d/retry" "$d/relators.jsonl" 500000 5 9 -1 <"$d/remaining" >"$d/retry5.paths" 2>"$d/retry5.log"
    for a in shut parts contexts; do
        case "$a" in shut) limit=900000 ;; parts) limit=650000 ;; contexts) limit=250000 ;; esac
        nice -n 19 "$d/shuttle" "$d/relators.jsonl" "$limit" 6 <"$a.in" >"$d/$a.paths" 2>"$d/$a.log"
    done
    for names in 6 9; do
        nice -n 19 "$d/shuttle" "$d/relators.jsonl" 250000 "$names" <seven.in >"$d/seven$names.paths" 2>"$d/seven$names.log"
    done
    g++ -std=c++20 -O3 -march=native -Wall -Wextra -DLONGPATH packed5.cpp -o "$d/long5"
    run_check grids "$d" small
    mv grids.jsonl small.jsonl
    run_check grids "$d" helper
    mv grids.jsonl helper.jsonl
    nice -n 19 "$d/five" 3 1 1 1 5 >"$d/odd.jsonl"
    grep -v '"kind":"remaining"' "$d/odd.jsonl" > odd.jsonl
    cat "$d/odd.jsonl" "$d/relators.jsonl" > "$d/all.jsonl"
    g++ -std=c++20 -O3 -march=native -Wall -Wextra -DNORMALIZED packed5.cpp -o "$d/norm5"
    nice -n 19 "$d/norm5" "$d/all.jsonl" 2500000 9 2 "$d/old.letters" < "$d/still" >"$d/norm9.paths" 2>"$d/norm9.log"
    nice -n 19 "$d/norm5" "$d/all.jsonl" 6500000 11 2 "$d/old.letters" < "$d/still" >"$d/norm11.paths" 2>"$d/norm11.log"
    g++ -std=c++20 -O3 -march=native -Wall -Wextra -DNORMALIZED -DLONGPATH packed5.cpp -o "$d/longnorm"
    for a in narrow new special; do
        nice -n 19 python3 -B focus.py "$d" "$a" > "$a.jsonl"
    done
}
short_reserve() {
    test -s "$d/relators.jsonl"
    compile_piece shuttle
    compile_piece extra
    nice -n 19 python3 -B centralizer.py >centralizer.jsonl
    cmp custody.in "$src/custody.in"
    local a n limit
    for a in tight toggle swaps conjugate reuse bunts pairs custody; do
        case "$a" in
            tight|toggle) limit=750000 ;;
            swaps) limit=510000 ;;
            conjugate) limit=400000 ;;
            reuse) limit=600000 ;;
            bunts|pairs) limit=1000000 ;;
            custody) limit=260000 ;;
        esac
        nice -n 19 "$d/shuttle" "$d/relators.jsonl" "$limit" 6 <"$a.in" >"$d/$a.paths" 2>"$d/$a.log"
    done
    for n in 5 6; do
        nice -n 19 "$d/extra" "$n" 900000 <extra.in >"$d/extra$n.paths" 2>"$d/extra$n.log"
    done
    nice -n 19 "$d/extra" 6 900000 <group.in >"$d/group.paths" 2>"$d/group.log"
    run_check reserves "$d"
}
derived_search() {
    test -s "$d/assembled19"
    compile_piece shortcuts
    nice -n 19 "$d/shortcuts" "$d/relators.jsonl" "$d/assembled19" 5 7 15 500000 >"$d/macro5.paths" 2>"$d/macro5.log"
    nice -n 19 "$d/shortcuts" "$d/relators.jsonl" "$d/assembled19" 5 9 13 200000 >"$d/macro5b.paths" 2>"$d/macro5b.log"
    run_check shortcuts "$d"
}
final_certificates() {
    test -s "$d/assembled19"
    # This separate verifier only uses the other verifier to expand paths.
    run_check scalar "$d"
}
assertion_checks() {
    test -s "$d/counts"
    algebra_checks
    compile_piece inventory
    compile_piece closure
    nice -n 19 "$d/inventory" "$d/island.bin" "$d/forms" "$d/counts" >inventory.jsonl
    nice -n 19 "$d/closure" "$d/relators.jsonl" 16 9 12000000 0 1 "$d/recheck.bin" >cut1.jsonl 2>"$d/assertion-closure.log"
    cmp "$d/island.bin" "$d/recheck.bin"
}
compile_notes() {
    for a in rotation dense presentation fixed workspace uniform seven colors inversions triples guide; do
        latexmk -pdf -interaction=nonstopmode -halt-on-error "$a.tex" > "$d/$a-build.log"
    done
}
case "$mode" in
    checks) check_model ;;
    algebra) algebra_checks ;;
    pilots) early_checks ;;
    tables|single) relator_tables ;;
    reverse)
        test -s "$d/relators.jsonl"
        compile_piece reverse
        nice -n 19 "$d/reverse" 4 10 1 2 >"$d/reverse.jsonl" 2>"$d/reverse.log"
        run_check orbits "$d/relators.jsonl" "$d/reverse.jsonl"
        ;;
    lower) separation ;;
    upper) base_paths; path_checks ;;
    replay) path_checks ;;
    history) earlier_checks ;;
    targets) search_targets ;;
    optional) secondary_checks ;;
    reserves) short_reserve ;;
    shortcuts) derived_search ;;
    scalar) final_certificates ;;
    assertions) assertion_checks ;;
    main) check_model; algebra_checks; relator_tables; separation; base_paths; path_checks; final_certificates ;;
    pdf) compile_notes ;;
    *) echo "Use checks, algebra, pilots, tables, single, reverse, lower, upper, replay, history, targets, optional, reserves, shortcuts, scalar, assertions, main or pdf" >&2; exit 2 ;;
esac
for x in *.jsonl; do
    if test -f "$src/$x"; then cmp "$src/$x" "$x"; fi
done
echo "Replay finished in $root"
