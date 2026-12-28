"""Audit all 19-slot certificates with scalar actions and another window choice.

Only lift() is shared with the bit-plane verifier. It supplies untrusted lists
of literal words. The padded endpoints and the transitions are checked here.
"""
import json
import sys
import functools
from collections import Counter
from itertools import combinations
from pathlib import Path
import proof_paths as emitter

# Generate the same numeric alphabet by sorting each role in a wire triple.
gates = sorted((t, *[x for x in s if x != t])
               for s in combinations(range(9), 3) for t in s)
codes = {(a,b,t):i for i,(t,a,b) in enumerate(gates, 1)}
action = [None]
for target,left,right in gates:
    mask = (1 << left) | (1 << right)
    action.append(tuple((v ^ (1 << target)) if v & mask == mask else v
                        for v in range(512)))

@functools.lru_cache(maxsize=16384)
def signature(window):
    # Iterate through the outputs of the last letter, in input order.
    a,b,c,d = [action[t] for t in window]
    return tuple(a[b[c[x]]] for x in d)

def decode(x):
    assert x>0
    letters=[]
    while x:
        x,r=divmod(x,256)
        letters.append(r)
    return tuple(letters)

def run(root):
    ref = json.loads(Path("proof_paths19.jsonl").read_text())
    alternates = {}
    for row in (root/"assembled19").read_text().splitlines():
        a,b,w,*steps=map(int,row.split())
        assert (a,b) not in alternates and steps
        alternates[a,b]=(w,steps)
    cuts=edges=words=0
    peaks=Counter()
    with (root/"physical.paths").open() as stream:
        for record in map(json.loads,(root/"relators.jsonl").open()):
            if record["kind"]!="remaining" or record["m"]!=10:
                continue
            words+=1
            g=[codes[tuple(t)] for t in record["gates"]]
            width=record["wires"]
            legal={i for i,letter in enumerate(gates,1) if max(letter)<max(6,width)}
            for cut in range(5):
                i,j,w,*data=map(int,next(stream).split())
                assert (i,j,w)==(words,cut,width)
                if not data:
                    other,data=alternates.pop((i,j))
                    assert other==width
                steps=list(map(decode,data))
                peak=max(map(len,steps))
                assert peak in range(5,20,2)
                assert all(len(u)%2 for u in steps)
                peaks[peak]+=1
                emitter.slots=peak
                cycle=g[cut:]+g[:cut]
                bank=(1,)*(peak-5)
                current=tuple(cycle[:5])+bank
                assert legal.issuperset(current)
                for u,v in zip(steps,steps[1:]):
                    chain=emitter.lift(u,v)
                    assert chain[0]==current
                    for y in chain[1:]:
                        assert len(y)==peak and legal.issuperset(y)
                        if current==y:
                            continue
                        # Leftmost possible length-four window covering the last change.
                        end=peak
                        while current[end-1]==y[end-1]:
                            end-=1
                        l=max(0,end-4)
                        assert current[:l]==y[:l] and current[l+4:]==y[l+4:]
                        assert signature(current[l:l+4])==signature(y[l:l+4])
                        edges+=1
                        current=y
                assert current==tuple(reversed(cycle[5:]))+bank
                cuts+=1
            if words%5000==0:
                print(words,cuts,edges,file=sys.stderr,flush=True)
        assert not stream.read().strip()
    assert not alternates
    assert (words,cuts,edges)==(ref['relators'],ref['pairs'],ref['moves'])
    assert peaks=={int(k[5:]):v for k,v in ref.items() if k.startswith('peak_')}
    print(json.dumps(dict(check="scalar replay",states=512,relators=words,
                          cuts=cuts,edges=edges,peaks=dict(sorted(peaks.items())))))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run(Path(sys.argv[1]))
