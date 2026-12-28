"""Cross-index coverage of all unordered pairs in the eight-slot search."""
from criterion import groups
from sparse import emit
from itertools import combinations
import json
z=list(map(json.loads,open('eightridge.jsonl')))
for a in (1,2,3):
    allpairs={(i,x,y) for i,(g,_) in enumerate(groups(),1) if i>=3
              for x,y in combinations(range(len(g)),2)}
    v=[s for s in z if s['level']==a]
    assert all(s['exhausted'] and not s['reached'] for s in v)
    trials=[(s['row'],s['root'],k) for s in v for k in s["remaining"]]
    assert len(trials)==len(allpairs) and set(trials)==allpairs
    emit(floor=a,products=len(set(s['row'] for s in v)),pairs=len(allpairs),searches=len(v),
         total_orbits=sum(s["orbits"] for s in v),maximum=max(s['orbits'] for s in v),
         total_exteriors=sum(s['exteriors'] for s in v),trials=sum(s["trials"] for s in v))
