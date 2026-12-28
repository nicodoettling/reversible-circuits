"""Independent finite tests for common projection and the subgroup shuffle coupling."""
from collections import Counter
import itertools
from fractions import Fraction as Q
import json


def all_partitions(n):
    def visit(a):
        if len(a)==n:
            yield a
        else:
            for j in range(max(a)+2):
                yield from visit(a+(j,))
    yield from visit((0,))


def comp(a,b):
    return tuple(a[j] for j in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def parts(m):
    perms=list(itertools.permutations(range(m)))
    return {p:[u for u in perms if tuple(p[x] for x in u)==p] for p in all_partitions(m)}


def test(m):
    tables=parts(m)
    perm=tuple(range(m))
    count=trials=joint=0
    # In y=x a b, the preimages a^-1 x^-1 v0 and b y^-1 v0
    # are identical. Uniform outer permutations produce the prescribed
    # conditional law even if the remaining fields are fixed.
    for A,ha in tables.items():
        for B,hb in tables.items():
            count+=1
            g={perm}
            while True:
                add={comp(x,h) for x in g for h in ha+hb}
                if add.issubset(g):
                    break
                g.update(add)
            # Check all reference labels after pulling back by x.
            for c in range(m):
                for a in hb:
                    for b in ha:
                        v=a.index(c)
                        z0=b.index(v)
                        assert b[z0]==v
                        # First pair keeps z=xab fixed, second keeps x fixed.
                        first=Counter(w[z0] for w in ha)
                        second=Counter(w.index(c) for w in hb)
                        for law,classes in [(first,A),(second,B)]:
                            assert set(law)=={j for j in range(m) if classes[j]==classes[v]}
                            assert len(set(law.values()))==1
                        trials+=1
            # Verify the conjugation meeting law under an actual shuffle.
            for PP,h in ((A,ha),(B,hb)):
                for i,j in itertools.combinations(range(m),2):
                    t=list(range(m))
                    t[i],t[j]=t[j],t[i]
                    if PP[i]==PP[j]:
                        assert {comp(t,u) for u in h}==set(h)
                    else:
                        law=Counter((u.index(i),u.index(j)) for u in h)
                        assert len(set(law.values()))==1
                        assert set(law)=={(s,r) for s,r in itertools.product(range(m),repeat=2)
                                          if PP[s]==PP[i] and PP[r]==PP[j]}
                    joint+=1
            # The generated permutations are exactly the components' groups.
            orbit=[{p[i] for p in g} for i in range(m)]
            assert set(g)=={p for p in itertools.permutations(range(m))
                            if all(p[i] in orbit[i] for i in range(m))}
    print(json.dumps(dict(test="partition_lift",points=m,partition_pairs=count,
                         exact_conditional_trials=trials,transposition_couplings=joint)))


def physical():
    # The 25-word fence. No factorial enumeration of its class group.
    words=[p for p in itertools.permutations(range(5)) if p.index(0)<p.index(1)>p.index(2)<p.index(3)]
    def avg(part):
        return [[Q(p[part]==q[part],sum(r[part]==p[part] for r in words))
                 for q in words] for p in words]
    def mat(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    A=avg(-1);B=avg(0)
    # Independent first-card transitions B,A, then A,B, collapsing A twice.
    BA=mat(B,A)
    assert mat(BA,mat(A,B))==mat(BA,B)
    # The possible classes in each end partition overlap. The boundary
    # event cannot be simulated by an invariant choice of each segment.
    m0=mat(BA,B)
    pmin=min(sum(x*y for x,y in zip(u,v)) for u,v in itertools.product(m0,repeat=2))
    assert pmin>0
    print(json.dumps(dict(test="physical_chain",orders=len(words),min_coincidence=str(pmin))))


def reflected_perms():
    for m in range(1,8):
        for a in itertools.permutations(range(m)):
            r=[None]*m
            for i in range(m):
                if r[i] is not None:
                    continue
                v=[i]
                while a[v[-1]]!=i:
                    v.append(a[v[-1]])
                for j,u in enumerate(v):
                    r[u]=v[-j]
            assert comp(r,r)==tuple(range(m))
            assert comp(comp(r,a),r)==inv(a)
    print(json.dumps(dict(test="reversing_cycles",all_sizes=[1,7])))


if __name__=="__main__":
    for m in range(1,5):
        test(m)
    physical()
    reflected_perms()
