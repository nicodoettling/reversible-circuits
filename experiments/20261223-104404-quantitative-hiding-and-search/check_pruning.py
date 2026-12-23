"""Exact tests of product records and uniform exterior conditioning."""
from collections import Counter
from itertools import product
from math import factorial
from check_prefix import emit
from check_global import alphabet
from check_trees import truth


def disjoint():
    # Eight disjoint gates on 24 wires, product represented by a parity mask.
    gates=[1<<i for i in range(8)]
    def raw(w):
        out=0
        for g in w:
            out^=g
        return out
    def cell(w):
        return Counter(raw(v) for v in product(gates,repeat=w))
    D=cell(4)
    T=cell(3)

    def root(a,b):
        # On this alphabet (S) means that no gate repeats.
        p=a^b
        return (p,) if p.bit_count()==8 else (a,b)
    total=Counter()
    for a,b in product(D,repeat=2):
        total[root(a,b)]+=D[a]*D[b]
    assert sum(total.values())==8**8
    for key,n in total.items():
        assert n==(factorial(8) if len(key)==1 else D[key[0]]*D[key[1]])
    assert any(len(k)==1 for k in total) and any(len(k)==2 for k in total)
    emit("eight disjoint gates, all 8-letter words",wires=24,
         records=len(total),words=sum(total.values()),passed=total[(255,)])
    # Touched positions at an internal cut. The filled subdivision does
    # not depend on the bit here. The terminal reference law can differ.
    same=split=changed=0
    for x,y in product(T,repeat=2):
        r=root(x^1,y^2)
        s=root(x^2,y^1)
        assert len(r)==len(s)
        cnt=T[x]*T[y]
        if len(r)==1:
            same+=cnt
            assert r==s
        else:
            split+=cnt
            if r!=s:
                changed+=cnt
    assert same+split==8**6 and same>0 and changed==split
    emit("cut within a root",exteriors=same+split,merged=same,
         split=split,changed_records=changed)
    # A cut between distinct roots. Track the number of retained
    # fields on each of its sides, under both bits.
    side=Counter()
    for x,y in product(D,T):
        side[len(root(x,y^1)),len(root(x,y^2))]+=D[x]*T[y]
    both=Counter()
    for (a,b),c in side.items():
        for (d,e),f in side.items():
            both[a+e,b+d]+=c*f
    assert sum(side.values())==8**7 and sum(both.values())==8**14
    assert both[2,4]==both[4,2]>0
    emit("cut between two roots",exteriors=sum(both.values()),
         joint_fields=[(a,b,c) for (a,b),c in sorted(both.items())])


def noncommuting():
    # Native four-wire positive Toffolis. All length-eight roots fail.
    n=4
    identity=bytes(range(16))
    def compose(a,b):
        return b.translate(a+bytes(256-len(a)))
    G=[truth(n,g) for g in alphabet(n)]
    def law(length):
        counts=Counter({identity:1})
        for i in range(length):
            nxt=Counter()
            for a,w in counts.items():
                for b in G:
                    nxt[compose(a,b)]+=w
            counts=nxt
        return counts
    D,T=law(4),law(3)
    for g in G:
        left=Counter()
        right=Counter()
        for p,w in T.items():
            left[compose(g,p)]+=w
            right[compose(p,g)]+=w
        assert left<=D and right<=D
    for a in D:
        inv=bytes(a.index(x) for x in range(16))
        assert D[inv]==D[a] and compose(inv,a)==identity
    count=sum(x*x for x in D.values())
    # Independent split at lengths three and five to check the identity.
    bigger=law(5)
    assert count==sum(u*bigger[bytes(a.index(x) for x in range(16))] for a,u in T.items())
    emit("full-alphabet record counts, failed root, rightmost gate first",
         n=n,triples=len(T),cells=len(D),root_identities=count,
         records=len(D)**2,words=sum(D.values())**2)

if __name__=="__main__":
    disjoint()
    noncommuting()
