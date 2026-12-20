"""Both directions of the recycled interval code, independently evaluated."""
from collections import Counter
import json
from random import Random
from codebook import Codebook
from check_sampler import literal,diagnostics,evaluate,profile,SEEDS


def tiny(n,m):
    ref=literal(n,m,False)
    book=Codebook(n,m)
    assert len(ref)==book.total
    exhaustive=book.space<=200000
    seen=set()
    counts=Counter()
    for w in ref:
        marks=range(book.reserve) if exhaustive else sorted({0,1,book.reserve-1,book.reserve//2})
        for a in marks:
            r=book.encode(w,a)
            assert 0<=r<book.space and r not in seen
            got,b=book.decode(r,False,True)
            assert (got,b)==(w,a)
            counts[got]+=1
            seen.add(r)
    assert counts==Counter({w:len(marks) for w in ref})
    assert not exhaustive or len(seen)==book.space
    hist=Counter(z for w in ref for z in diagnostics(n,w))
    check=Counter()
    for w,count in counts.items():
        for z in diagnostics(n,w):
            check[z]+=count
    assert check==Counter({x:y*len(marks) for x,y in hist.items()})
    print(json.dumps(dict(n=n,m=m,words=len(ref),reserve=book.reserve,all_marks=exhaustive,
                          ranks=len(seen),observables=len(hist),passed=True),sort_keys=True),flush=True)


def large(n,m,seed):
    rng=Random(seed)
    book=Codebook(n,m)
    ranks=[0,book.space-1]+[rng.randrange(book.space) for _ in range(10)]
    kinds=set()
    for r in ranks:
        w,a=book.decode(r,True,True)
        assert book.encode(w,a)==r
        labels=sorted({x for t in w for x in t})
        assert all(0<=x<n for x in labels)
        small=[tuple(labels.index(x) for x in t) for t in w]
        v=len(labels)
        assert evaluate(v,small)==tuple(range(v))
        kinds.add(tuple(sorted((len(g),k) for g,k in profile(v,small))))
    print(json.dumps(dict(n_bits=n.bit_length(),m=m,seed=seed,ranks=len(ranks),
                          bits=book.bits,old_bits=book.old_bits,profiles=len(kinds),passed=True),
                     sort_keys=True),flush=True)


if __name__=='__main__':
    for n in range(2,5):
        for m in range(7):
            if m%2:
                try:
                    Codebook(n,m)
                except ValueError:
                    continue
                raise AssertionError('odd word admitted')
            tiny(n,m)
    for n,m in [(6,14),(12,22),(30,28),(2**256,18),(2**1024,6)]:
        for seed in SEEDS:
            large(n,m,seed)
