import itertools
from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import platform
import random
import sys

import clock_fiber_v1 as clock

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "research-campaigns/k144-hardness-linear-20261129/intake/positive/campaign/intake/previous/experiment/r1-model"))
import k144_v1 as native


def eval_half(s, word, probe):
    return native.eval_word(s, [native.SYMBOLS[a] for a in word], probe)


def exact_small():
    s, r = 15, 1
    path = clock.clock_path(r,0)
    probe = (1, 1 << s, 1,1,1,1)
    entries = []
    for c, free in itertools.product(range(4), repeat=2):
        w = clock.half(path,c,free)
        assert clock.decode_half(w) == (path,c,free)
        entries.append((c, eval_half(s,w,probe)))
    for (c,x),(d,y) in itertools.product(entries,repeat=2):
        assert (x == y) == (c == d)
    counts = Counter(x for _,x in entries)
    return {"s":s,"target_m":36*s,"r":r,"distinct_actual_probe_images":len(counts),
            "half_encodings":len(entries),"pair_tests":len(entries)**2,
            "framed_collision_pairs":sum(v*v for v in counts.values())}


def all_paths():
    rows = []
    for r in range(1,6):
        paths = {clock.clock_path(r,i) for i in range(3**(r-1))}
        assert len(paths) == 3**(r-1)
        for p in paths:
            assert len(p) == 4*r
            slots = clock.slots(p)
            assert [len(s) for s in slots] == [2] + [4]*(r-1) + [2]
        rows.append([r,len(paths)])
    return rows


def ordinary():
    rows = []
    for s in (15,47,120):
        r,k,n = clock.sizes(s)
        ell = 248*r
        for seed in (7319,50568,302017):
            rng = random.Random(seed)
            H = tuple(rng.getrandbits(n) for _ in range(k))
            y = rng.getrandbits(k)
            w = clock.from_challenge(s,H,y,rng.getrandbits)
            _, end0, free = clock.decode_half(w[:ell])
            _, end1, _ = clock.decode_half(w[ell:2*ell][::-1])
            assert end0 == end1 and (end0 & ((1<<k)-1)) == y
            assert H == tuple((free >> (i*n)) & ((1<<n)-1) for i in range(k))
            for planted in (True,False):
                v = clock.sample(s,rng.getrandbits,planted)
                assert len(v) == 36*s and all(count%2==0 for count in Counter(v).values())
                point = tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
                assert eval_half(s,v,point) == point
            rows.append([s,r,k,seed,end0.bit_count()])
    forced = []
    def maxbits(b):
        forced.append(b)
        return (1<<b)-1
    assert clock.weighted_rank(3,270,maxbits) == 0 and forced == [2]*270
    return rows


def histograms():
    # Observable depends on position. Modes 0/1 expose the binary type in this
    # finite test. The reduction identity, not mode security, is being tested.
    rows = []
    theta = Fraction(11412,52740)
    for q in range(1,7):
        D = lambda x: int(x[0] == 1 and sum(x)%3 != 2)
        base = D([0]*q)
        delta, hops, totals = [], [], []
        for j in range(q+1):
            values = [list(w) for w in itertools.product((0,1),repeat=q) if sum(w)==j]
            diff = Fraction(sum(D(w)-base for w in values),len(values))
            telescoped = sum(D(w[:i+1]+[0]*(q-i-1))-D(w[:i]+[0]*(q-i))
                             for w in values for i in range(q))
            assert telescoped == len(values)*diff
            delta.append(diff)
            hops.append(diff*Fraction(telescoped, len(values)*q))
            totals.append(comb(q,j)*theta**j*(1-theta)**(q-j))
        full = sum(w*d for w,d in zip(totals,delta))
        reduced = sum(hops)/len(hops)
        assert reduced == sum(d*d for d in delta)/(q*(q+1))
        assert reduced >= full**2/(q*(q+1))
        rows.append([q,str(full),str(reduced)])
    return rows


if __name__ == "__main__":
    print(json.dumps({"python":platform.python_version(),"model":"M1, actual framed linear schedule",
                      "paths":all_paths(),"complete_framed_s15":exact_small(),
                      "ordinary":ordinary(),"exact_histogram_checks":histograms()},
                     indent=2,sort_keys=True))
