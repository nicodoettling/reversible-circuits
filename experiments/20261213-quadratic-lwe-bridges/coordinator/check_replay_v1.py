"""C1R finite checks. Run under the current coordinator reservation only."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product, accumulate
from math import comb, prod
from pathlib import Path
from random import Random
import json
import sys

import c1_replay_v1 as rr
from c1_law_v1 import Model, clock_ok, endpoint


def write_report(data):
    out = Path(__file__).with_name(sys.argv[1])
    if not __debug__ or out.exists() or out.suffix != ".json":
        raise ValueError("use a fresh bare JSON filename with assertions enabled")
    tmp = out.with_suffix(".json.tmp")
    with tmp.open("x") as f:
        json.dump({"python": sys.version, "results": data}, f, sort_keys=True, indent=2)
        f.write("\n")
    tmp.rename(out)
    print(out.name, sha256(out.read_bytes()).hexdigest())


def count_errors():
    result = []
    for m, h, widths in [(1,1,[1,2,4]),(2,2,[3,6,8]),(4,1,[7,9]),(3,3,[4,10])]:
        counts = tuple(comb(2*h, j) for j in range(2*h+1))
        mass = {e: F(prod(counts[j+h] for j in e), 1 << (2*h*m))
                for e in product(range(-h,h+1), repeat=m)}
        for D in widths:
            seen = Counter()
            cdf = iter(accumulate(mass.values()))
            top, keys = next(cdf), iter(mass)
            entry = next(keys)
            for z in range(1 << D):
                while F(z, 1 << D) >= top:
                    top, entry = next(cdf), next(keys)
                v = tuple(rr.ranked_error(m,h,z,D,counts))
                assert v == entry
                seen[v] += 1
            tv = sum(abs(p-F(seen[e],1 << D)) for e,p in mass.items())/2
            assert tv <= F(len(mass), 1 << D)
            result.append([m,h,D,len(seen),str(tv)])
    return result


def oracle(m,r,take):
    """Materialize the stream, then solve by full-array equations."""
    L = m.p*r
    if not L:
        return ()
    b = (m.p-1).bit_length()+m.k+L.bit_length()+8
    J = take(b) % m.p
    raw = [(take(b)%m.p,take(m.w)) for _ in range(L)]
    idx = [x for x,c in raw]
    for j in range(m.p):
        a = idx[j::m.p]
        idx[j::m.p] = [(y-x)%m.p for x,y in zip([0]+a[:-1],a[:-1]+[J+j*r])]
    assert clock_ok(m,idx)
    vals = [c for x,c in raw]
    if m.p-1 not in idx:
        return tuple((i,0) for i in idx)
    for h in range(m.M-1):
        plus = h if h < m.a*m.k else h + m.a*m.k
        neg = plus + (m.a*m.k if h < m.a*m.k else 2*m.a)
        pos = [t for t,i in enumerate(idx) if i in (plus,neg)]
        if pos:
            delta = sum(vals[t] if idx[t]==plus else -vals[t] for t in pos[1:])
            vals[pos[0]] = (-delta if idx[pos[0]]==plus else delta) % m.q
    pivot = idx.index(m.p-1)
    vals[pivot] = 0
    z,v = [0]*m.a,0
    for i,c in zip(reversed(idx),reversed(vals)):
        if i < 2*m.a*m.k:
            continue
        d,j = divmod(i-2*m.a*m.k,m.a)
        if d in (0,2):
            v += (1-d)*c*z[j]
        elif d in (1,3):
            z[j] += (2-d)*c
        else:
            v -= c
    vals[pivot] = v % m.q
    return tuple(zip(idx,vals))


def source(seed):
    if seed == "zeros":
        return lambda w: 0
    if seed == "max":
        return lambda w: (1 << w)-1
    return Random(seed).getrandbits


def production(k,seed,length=None):
    m = Model.at(k)
    take = source(seed)
    spent = []
    def logging(width):
        spent.append(width)
        return take(width)
    words = tuple(rr.sample(k,logging,length=length))
    L = length if length is not None else (m.p*(m.p-1).bit_length())**2
    assert len(words)==L and endpoint(m,words)==endpoint(m,())
    w,h,rows,D,ell = rr.widths(k)
    assert spent == [w]*(rows*k)+[ell]
    s = rr.new_seed(k,source(seed))
    expected = oracle(m,L//m.p,rr.bits(s))
    assert words == expected
    return dict(k=k,n=m.n,L=L,seed=seed,tape=sum(spent),
                distinct=len(set(words)),hash=sha256(repr(words).encode()).hexdigest(),
                ys=sum(i==m.p-1 for i,c in words),nonzero=sum(c!=0 for i,c in words))


def batches():
    rows = []
    for k,a,q in [(1,1,2),(2,1,4),(3,2,8),(9,1,4)]:
        m = Model(k,a,q)
        for r in (0,1,2,3,m.p,2*m.p):
            for seed in ("zeros","max",33333,139):
                expect = oracle(m,r,source(seed))
                for b in (None,1,3):
                    word = tuple(rr._decode(m,r,lambda:source(seed),b))
                    assert word==expect and endpoint(m,word)==endpoint(m,())
                rows.append((k,a,q,r,seed,any(i==m.p-1 for i,c in expect)))
    assert any(not present and r>0 for k,a,q,r,seed,present in rows)
    m = Model.at(2)
    s = rr.new_seed(2,source(139))
    word = tuple(rr._decode(m,3,lambda: rr.bits(s),2))
    assert word == oracle(m,3,rr.bits(s))
    return dict(models=len(rows),with_y=sum(x[-1] for x in rows),batch_sizes=["default",1,3],
                seeds=["zeros","max",33333,139],cursor_hash=sha256(repr(word).encode()).hexdigest())


def digital():
    checks = 0
    for p in (3,7,9,15,19):
        for b in range(1,11):
            hist = Counter(i%p for i in range(2**b))
            tv = sum(abs(F(hist[i],2**b)-F(1,p)) for i in range(p))/2
            assert tv <= F(p,2**b)
            checks += 1
    for k in range(1,1025):
        w,h,m,D,ell = rr.widths(k)
        assert m*w-ell >= k*(w-1) > 0
    for L in (-1,1,2,8):
        try:
            rr.sample(1,source(1),length=L)
        except ValueError:
            continue
        raise AssertionError("impossible length accepted")
    return dict(digits=checks,stretch=1024,impossible=[-1,1,2,8])


if __name__ == "__main__":
    data = dict(digital=digital(), ranks=count_errors(),batches=batches())
    data["production"] = [production(1,s,L) for s in ("zeros","max",33333,139)
                          for L in (None,Model.at(1).L)]
    data["production"] += [production(2,139,3*Model.at(2).p),
                           production(2,33333,Model.at(2).L)]
    write_report(data)
