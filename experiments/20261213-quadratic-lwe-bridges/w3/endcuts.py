"""Deterministic informed exact tests for the two arbitrary-order supplements."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product, combinations
from math import comb
from pathlib import Path
import json
import os
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
PINS={
    'w2/stream_f2q_v1.py':'dd7aaa1a03a3f89f04056a03103adfd5c76c6e214406a7ba0de8b3a685ec3f21',
    'w2/stream_f2q_order_v1.py':'5d5b99ba346aa9a911688319ae93b2b43ac9c49f3c1667ca74f74520e68acbe1',
}
for path,digest in PINS.items():
    if sha256((ROOT/path).read_bytes()).hexdigest()!=digest:
        raise ValueError(f'incorrect source {path}')
sys.path.insert(0,str(ROOT/'w2'))
from stream_f2q_order_v1 import _columns
for path in PINS:
    assert Path(sys.modules[Path(path).stem].__file__).resolve()==(ROOT/path).resolve()


def support(d,r,w):
    """Certify the complete literal support by injection and cardinality."""
    L=d*r
    q=1<<w
    length=L-1+(r-1)*d*w
    result=set()
    for initial in range(1<<length):
        bits=initial
        count=0
        def take(amount):
            nonlocal bits,count
            low=bits % (1<<amount)
            bits>>=amount
            count+=amount
            return low
        word=[None]*L
        for position,letter in _columns(d,w,r,take):
            assert 0<=position<L and word[position] is None
            word[position]=letter
        assert bits==0 and count==length
        sign=1
        x=[0]*d
        code=0
        for u,b in reversed(word):
            assert 0<=u<q and b in (0,1)
            code=(code<<(w+1))+(u<<1)+b
            x=x[-1:]+x[:-1]
            if b:
                x=[-i for i in x]
                sign=-sign
            x[0]+=u
        assert sign==1 and all(i%q==0 for i in x)
        assert code not in result
        result.add(code)
    assert len(result)==(1<<(L-1))*q**((r-1)*d)
    return result


def signed(d,r,w):
    S=support(d,r,w)
    L=d*r
    q=1<<w
    full=(1<<((w+1)*L))-1
    # Compare zero replacement and two nonzero choices by literal membership,
    # without using projection multiplicities or sums of sign weights.
    trials=[0,full,sum(((q+1) if i%2 else q)<<(i*(w+1)) for i in range(L))]
    def bound(u):
        return (Fraction(2,q)**u*(1-Fraction(1,1<<(r-1)))+Fraction(1,1<<(r-1)))/2
    peak=bound(d-1)
    maxima=Counter()
    sharp=one=peak_sharp=ties=0
    count=0
    for A in range(1,(1<<L)-1):
        m=sum(((2*q-1)<<(i*(w+1))) for i in range(L) if (A>>i)&1)
        hits=[]
        for z in trials:
            v=z&(full^m)
            hits.append(sum(((code&m)|v) in S for code in S))
        assert hits[0]==max(hits)
        ties+=sum(h==hits[0] for h in hits[1:])
        t=A.bit_count()
        maxprob=Fraction(hits[0],len(S))
        u=(min(t,L-t)+r-1)//r
        assert maxprob<=bound(u)
        sharp+=int(maxprob==bound(u))
        maxima[t]=max(maxima[t],maxprob)
        g=sum(all((A>>(j+a*d))&1==0 for a in range(r)) for j in range(d))
        if g==1:
            one+=1
            assert maxprob<=peak
            peak_sharp+=int(maxprob==peak)
        count+=1
    assert count==(1<<L)-2
    assert peak_sharp>=d
    return dict(d=d,r=r,q=q,support=len(S),subsets=count,all_memberships=len(S)*count*len(trials),
                sharp=sharp,nonzero_ties=ties,one_untouched=one,peak_sharp=peak_sharp,
                peak_cap=str(peak),max_by_cut={i:str(v) for i,v in maxima.items()})


def colex():
    count=0
    for n in range(1,17):
        for j in range(n+1):
            ranks=set()
            for subset in combinations(range(n),j):
                rank=sum(comb(z,i) for i,z in enumerate(subset,1))
                x=rank
                inv=[]
                for i in range(j,0,-1):
                    z=max(v for v in range(n) if comb(v,i)<=x)
                    x-=comb(z,i)
                    inv.append(z)
                assert x==0 and tuple(reversed(inv))==subset
                ranks.add(rank)
                count+=1
            assert ranks==set(range(comb(n,j)))
    return count


def c1_blocks():
    # Isolate two disjoint 2x2 candidate blocks of free tags in p=9.
    # A=2, a=1, active A=2. Ordinary selection comprises two marks.
    p=9
    marked=range(4)
    draws=tuple(product(range(p),repeat=4))
    anchors=Counter()
    first=Counter()
    late=defaultdict(set)
    forced=insufficient=boundary=0
    for indices in draws:
        hits=[next((i for i,z in enumerate(indices) if z in (c,c+2)),None) for c in range(2)]
        if None not in hits:
            assert hits[0]!=hits[1]
            anchors[tuple(indices[i] for i in hits)]+=1
        marks=tuple(i for i,z in enumerate(indices) if z in marked)
        if len(marks)<2:
            insufficient+=1
        if len(marks)==2:
            boundary+=1
        chosen=[]
        for i,z in enumerate(indices):
            if 4-i==2-len(chosen):
                assert len(marks)<=2
                forced+=1
                break
            if z in marked:
                chosen.append(i)
                if len(chosen)==2:
                    first[tuple(chosen),tuple(indices[a] for a in chosen)]+=1
                    break
        if len(marks)>=2:
            slots=marks[:2]
            residual=tuple(sum(indices[i] for i in slots if i%2==c)%p for c in range(2))
            outside=tuple(v for i,v in enumerate(indices) if i not in slots)
            late[slots,residual,outside].add(tuple(indices[i] for i in slots))
    assert forced+sum(first.values())==len(draws)
    assert insufficient<=forced<=insufficient+boundary
    for (slots,tag),mult in first.items():
        assert mult==(p-len(marked))**(slots[-1]-1)*p**(3-slots[-1])
    assert len(anchors)==4 and len(set(anchors.values()))==1
    hist=Counter()
    for (slots,residual,outside),tuples in late.items():
        sizes=[sum(i%2==c for i in slots) for c in range(2)]
        ways=1
        for c,n in enumerate(sizes):
            row=[1]+[0]*(p-1)
            for _ in range(n):
                row=[sum(row[(v-a)%p] for a in marked) for v in range(p)]
            ways*=row[residual[c]]
        direct={pair for pair in product(marked,repeat=2)
                if tuple(sum(v for i,v in zip(slots,pair,strict=True) if i%2==c)%p
                         for c in range(2))==residual}
        assert ways==len(tuples) and tuples==direct
        hist[ways]+=1
    assert sum(k*v for k,v in hist.items())==len(draws)-insufficient
    # Hold the outside displacement fixed. The two anchor tags have known sign.
    # Every ordinary tuple admits the same number of coefficient completions.
    q=4
    pair_cases=0
    for anchor in anchors:
        for regular in product(marked,repeat=2):
            labels=regular+anchor
            by_outside=defaultdict(set)
            for coefficients in product(range(q),repeat=4):
                signed=[0,0]
                for i,v in zip(labels,coefficients,strict=True):
                    signed[i%2]+=v if i<2 else -v
                past=tuple((-v)%q for v in signed)
                assert coefficients[:2] not in by_outside[past]
                by_outside[past].add(coefficients[:2])
            assert len(by_outside)==q*q and all(len(a)==q*q for a in by_outside.values())
            pair_cases+=len(by_outside)
    # Exact fixed-subset atom from class occupancy. Use a hypothetical covered
    # complement, independent of the four observed free indices.
    atom=sum(Fraction(1,q**len({z%2 for z in indices if z in marked})) for indices in draws)/len(draws)
    bound=sum(Fraction(comb(2,j)*(2*j+5)**4,p**4*q**j) for j in range(3))
    assert atom<=bound
    return dict(p=p,q=q,block_shape=[2,2],tag_draws_per_block=len(draws),
                anchor_success=sum(anchors.values()),anchor_tag_patterns=len(anchors),
                hit_underflow=insufficient,equal_hits=boundary,online_forced=forced,
                normal_early_keys=len(first),late_conditional_sizes=dict(hist),
                late_coeff_cases=pair_cases,small_side_atom=str(atom),occupancy_bound=str(bound))


if __name__=='__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit("endcuts.py FRESH.json with assertions")
    dst=Path(sys.argv[1])
    if dst.name!=sys.argv[1] or dst.suffix!='.json':
        raise ValueError('fresh bare .json name required')
    dst=Path(__file__).resolve().with_name(dst.name)
    if dst.exists():
        raise FileExistsError(dst)
    result=dict(python=sys.version,command='endcuts.py FRESH.json',pins=PINS,
                rng=None,colex=colex(),c1=c1_blocks(),
                signed=[signed(*z) for z in [(2,3,3),(4,2,2)]])
    with tempfile.NamedTemporaryFile(mode='w', dir=dst.parent, delete=False) as out:
        json.dump(result,out,indent=2)
        out.write('\n')
    os.rename(out.name,dst)
    print('ok',dst.name)
