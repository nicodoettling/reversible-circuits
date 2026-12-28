#!/usr/bin/env bash
# Recompute the deterministic checks and build fresh copies outside the tree.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d /tmp/toffoli-dec25.XXXXXXXX)"
printf 'Validation outputs in %s\n' "$out"

compare_check() {
    local output_name="$1"
    shift
    python3 -B "$@" > "$out/$output_name"
    cmp "$out/$output_name" "$output_name"
    printf 'Verified %-24s %s rows\n' "$output_name" "$(wc -l < "$output_name")"
}

compare_check bits.jsonl check_bits.py
compare_check results.jsonl check_classes.py
compare_check components.jsonl check_components.py
compare_check cosets.jsonl check_cosets.py
compare_check directions.jsonl check_directions.py
compare_check images.jsonl check_images.py
compare_check join.jsonl check_join.py
compare_check last.jsonl check_last.py
compare_check layers.jsonl check_layers.py
compare_check matching.jsonl check_matching.py
compare_check order.jsonl check_order.py
compare_check packing.jsonl check_packing.py
compare_check paths.jsonl check_paths.py
compare_check public.jsonl check_public.py
compare_check range.jsonl check_range.py
compare_check recognition.jsonl check_recognition.py
compare_check residual.jsonl check_residual.py
compare_check routing.jsonl check_routing.py
compare_check sparse.jsonl check_sparse.py
compare_check toffoli.jsonl check_toffoli.py
compare_check transport.jsonl check_transport.py

for doc in *.tex
do
    doc="${doc%.tex}"
    if test "$doc" = preamble; then continue; fi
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
python3 -B - <<'PY'
from pathlib import Path
import subprocess as sp, re, json
R=Path("report.md").read_text()
docs={s.name for s in Path(".").iterdir() if s.suffix in {".md",".sh",".tex",".pdf",".py",".jsonl"}}
items=set(re.findall(r'\]\(([^)]+)\)',R[R.index("## File inventory"):]))
print("Inventory",len(docs),len(items),docs-items,items-docs)
assert docs==items
pages={}
def npages(f):
    if f not in pages:
        pages[f]=int(re.search(r'^Pages:\s*(\d+)',sp.check_output(["pdfinfo",f],text=True),re.M).group(1))
    return pages[f]
def valid(f,i):
    assert Path(f).is_file(),f
    if f.endswith(".pdf"):
        assert 1<=i<=npages(f),(f,i)
c=0
for name in sorted(Path().glob("*.pdf")):
    txt=sp.check_output(["mutool","show",str(name),"grep"]).decode("latin1")
    count=0
    for m in re.finditer(r'/F\(([^)]+)\)/S/GoToR/D\[(\d+)',txt):
        f,pg=m.groups()
        valid(f,int(pg)+1)
        count+=1
    print(name,npages(str(name)),count,"targeted remote refs, total",txt.count("/GoToR"))
    assert count==txt.count("/GoToR"),name
    c+=count
    for f in re.findall(r'/URI\(([^)]*)\)',txt):
        if not f.startswith(('http://','https://','mailto:')): valid(f,1)
for l in re.findall(r'\]\(([^)]+)\)',R):
    if l.startswith("http"):continue
    if l.startswith('#'):
        assert ('## '+l[1:].replace('-',' ').capitalize()) in R,l
        continue
    f,_,p=l.partition("#page=")
    valid(f,int(p or "1"))
for m in re.finditer(r'\[([\w.]+\.jsonl)\]\(.+\) \| (\d+) \|',R):
    f,n=m.groups()
    raw=[json.loads(line) for line in Path(f).read_text().splitlines()]
    assert len(raw)==int(n),f
print("PDF refs",c,"pages this run",sum(npages(str(s)) for s in Path().glob("*.pdf")))
PY
