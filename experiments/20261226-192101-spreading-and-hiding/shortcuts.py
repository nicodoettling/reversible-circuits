"""Report optional compressed candidates. Never used by the proof verifier."""
import json
from pathlib import Path
import sys

data = Path(sys.argv[1])
peaks = {}
for line in (data / "assembled19").read_text().splitlines():
    i, j, width, *words = map(int, line.split())
    peaks[i, j] = max((x.bit_length()+7)//8 for x in words)
for label, slots, cap, limit in [("macro5",7,15,500000), ("macro5b",9,13,200000)]:
    first, *rows = (data / (label+".log")).read_text().splitlines()
    rules, count = map(int, first.split()[1::2])
    raw = (data / (label+".paths")).read_text().splitlines()
    assert len(raw) == len(rows) == count
    for a, b in zip(rows, raw):
        i, j, candidates, expanded = map(int, a.split()[1::2])
        u, v, *words = map(int, b.split())
        assert (u,v,len(words)) == (i,j,candidates)
        assert peaks[i,j] > cap
        assert all((x.bit_length()+7)//8 <= slots for x in words)
        print(json.dumps(dict(width=5,slots=slots,cap=cap,limit=limit,rules=rules,
                              case=i,cut=j,previous=peaks[i,j],expanded=expanded,
                              unchecked_candidate=words)))

