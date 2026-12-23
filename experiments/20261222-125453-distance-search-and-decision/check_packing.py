"""Exact small cases for time-disjoint packing and fixed-length trace paths."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from check import emit, gate, apply
from check_transfer import add, avg, identity, projection, psd, quad
from local_patterns import normal, reduce_word, commute


def subsets(v,k):
    return [frozenset(c) for size in range(k+1) for c in combinations(v,size)]


def pack():
    d=3
    I=identity(d)
    P=projection([(0,1),(2,)])
    R=projection([(0,),(1,2)])
    for layers in ((P,R),(P,R,P)):
        r=len(layers)
        K=avg([I,avg([P,R])])
        allroots=frozenset(range(d))
        histories=[h for h in product(range(d),repeat=r+1)
                   if all(J[h[t]][h[t+1]] for t,J in enumerate(layers))]
        # Hardness on each subset of at least two roots after excluding
        # at most half the number of roots across all following slices.
        slots=list(product(range(1,r+1),range(d)))
        restrictions=[]
        bit=lambda h: 1 << (d*h[0]+h[-1])
        for roots in subsets(range(d),d):
            if len(roots)<2:
                continue
            for forbidden in subsets(slots,len(roots)//2):
                allowed=[h for h in histories if h[0] in roots and
                         all((j,h[j]) not in forbidden for j in range(1,r+1))]
                count=0
                for h in allowed:
                    count |= bit(h)
                restrictions.append(count)
        stats=Counter()
        for failed in range(1<<(d*d)):
            robust=all(failed&b for b in restrictions)
            passes=[]
            unused=allroots
            for _ in range(d):
                if len(unused)<2:
                    break
                chosen=[]
                for h in histories:
                    if h[0] not in unused or not failed&bit(h):
                        continue
                    if all(all(a!=b for a,b in zip(h,g)) for g in chosen):
                        chosen.append(h)
                # Maximality, including the time-zero coordinates.
                unhit=[h for h in histories if h[0] in unused and failed&bit(h)
                       and all(all(a!=b for a,b in zip(h,g)) for g in chosen)]
                assert not unhit
                unused=unused.difference(h[0] for h in chosen)
                if robust and len(unused)>=2:
                    assert 2*r*len(chosen)>len(unused)
                if not chosen:
                    break
                passes.append(chosen)
                L=[row[:] for row in I]
                for h in chosen:
                    L[h[0]]=I[h[-1]]
                psd(add(quad(K),quad(L),4*r*r*2,-1))
                stats["packing_passes"]+=1
            L=[row[:] for row in I]
            for batch in passes:
                for h in batch:
                    L[h[0]]=I[h[-1]]
            psd(add(quad(K),quad(L),4*r*r*2*len(passes),-1))
            if robust:
                assert len(unused)<2
                stats["satisfies_robust_condition"]+=1
        emit("packing", layers=r, histories=len(histories),
             failure_sets=1<<(d*d), restrictions=len(restrictions), **stats)


@lru_cache(maxsize=None)
def local_product(w):
    return tuple(apply(w,i) for i in range(1<<5))


def make_path(w,filler):
    a=list(w)
    length=len(a)
    moves=0
    def move(i,sub):
        nonlocal moves
        old=tuple(a[i:i+len(sub)])
        assert len(old)==len(sub)<=4 and local_product(old)==local_product(tuple(sub))
        a[i:i+len(sub)] = sub
        assert len(a)==length
        moves+=1
    reserve=0
    while True:
        pair=None
        for i in range(reserve,length):
            for j in range(i+1,length):
                if a[i]==a[j]:
                    pair=(i,j)
                    break
                if not commute(a[i],a[j]):
                    break
            if pair:
                break
        if not pair:
            break
        i,j=pair
        for t in range(j-1,i,-1):
            move(t,(a[t+1],a[t]))
        assert a[i]==a[i+1]
        for t in range(i-1,reserve-1,-1):
            move(t,(a[t+1],a[t+2],a[t]))
        move(reserve,(filler,filler))
        reserve+=2
    for i in range(reserve,length):
        g,j=min((a[j],j) for j in range(i,length)
                if all(commute(a[t],a[j]) for t in range(i,j)))
        for t in range(j-1,i-1,-1):
            move(t,(a[t+1],a[t]))
    assert tuple(a[reserve:])==normal(reduce_word(w))
    assert tuple(a[:reserve])==(filler,)*reserve
    assert moves<=3*length**2
    return tuple(a),moves


def paths():
    alphabet=(gate(0,1,2),gate(0,2,3),gate(0,2,4),gate(1,3,2))
    for m in (4,5,6,7):
        total=0
        count=0
        mx=0
        outputs=set()
        for w in product(alphabet,repeat=m):
            z,steps=make_path(w,alphabet[0])
            assert all(apply(w,i)==apply(z,i) for i in range(1<<5))
            outputs.add(z)
            total+=steps
            count+=1
            mx=max(mx,steps)
        emit("fixed-length traces", words=count, finals=len(outputs), length=m,
             local_edits=total, peak_edits=mx)


if __name__=="__main__":
    pack()
    paths()
