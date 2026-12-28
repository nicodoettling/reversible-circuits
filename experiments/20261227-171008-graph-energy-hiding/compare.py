"""Compare the two enumeration outputs up to wire names and reversal."""
import json,sys,hashlib
from reduce import essential,classify
from collections import Counter

def name(word):
    cols={}
    for i,gate in enumerate(word):
        for j,x in enumerate(gate):
            cols[x]=cols.get(x,0) | (1+(j==0))<<(2*i)
    return tuple(sorted(cols.values()))

def collect(file):
    rows={}
    count=0
    for line in open(file):
        q=json.loads(line)
        if 'g' not in q:
            assert q['stride']==1 and q['offset']==0 and q['survivors']==count
            return rows
        w=tuple(tuple(g) for g in q['g'])
        e=essential(w)
        assert q['essential_mask']==sum(1<<j for j in e)
        z=min(name(w),name(w[::-1]))
        assert q['free']==len(z)-len(e)
        rows[z]=(q['free'],len(e))
        count+=1
    raise AssertionError("incomplete")
for i in range(1,len(sys.argv),2):
    a=collect(sys.argv[i]);b=collect(sys.argv[i+1])
    assert a==b,(len(a),len(b),list(set(a)^set(b))[:2])
    s=json.dumps(sorted(a.items()),separators=(',',':'))
    print(json.dumps(dict(sources=sys.argv[i:i+2],representatives=len(a),
        sha256=hashlib.sha256(s.encode('utf-8')).hexdigest(),
        counts=[[*k,v] for k,v in sorted(Counter(a.values()).items())])),flush=True)
