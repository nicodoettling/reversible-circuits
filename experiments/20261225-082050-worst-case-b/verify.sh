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

compare_check agreement.jsonl check_agreement.py
compare_check boundary.jsonl check_boundary.py
compare_check buffer.jsonl check_buffer.py
compare_check classification.jsonl check_classification.py
compare_check results.jsonl check_endpoint.py
compare_check evaluation.jsonl check_evaluation.py
compare_check explicit.jsonl check_explicit.py
compare_check interspersed.jsonl check_interspersed.py
compare_check lossy.jsonl check_lossy.py
compare_check minimization.jsonl check_minimization.py
compare_check oracle.jsonl check_oracle.py
compare_check panels.jsonl check_panels.py
compare_check permutation.jsonl check_permutation.py
compare_check projections.jsonl check_projections.py
compare_check query.jsonl check_query.py
compare_check relativization.jsonl check_relativization.py
compare_check tables.jsonl check_tables.py
compare_check transfer.jsonl check_transfer.py
compare_check witness.jsonl check_witness.py

for doc in agreement boundary buffer classification consequences cuts endpoint evaluation explicit exposure guide holds interspersed lossy minimization names oracle panels permutation projections query raw relativization support tables transfer witness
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
python3 -B - <<'PY'
from pathlib import Path
import subprocess as sp, re, json
R=Path("report.md").read_text()
docs={s.name for s in Path(".").iterdir() if s.suffix in {".md",".sh",".tex",".pdf",".py",".jsonl"}}
items=set(re.findall(r'\]\(([^)]+)\)',R[R.index("## File inventory"):]))
print(len(docs),len(items),docs-items,items-docs)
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
    c+=count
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
