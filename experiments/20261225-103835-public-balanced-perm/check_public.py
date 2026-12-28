"""Deterministic arithmetic tests for public.tex and separation.tex."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
import json


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def bits_dot(x, y):
    return (x & y).bit_count() & 1


def check_extraction():
    # A two-to-one map on four inputs. Check every mask and ordered tuple
    # of nonempty fibers, including differently oriented pairs.
    for count in (1, 2, 3):
        data = Counter()
        for a,b,c,d in permutations(range(4)):
            pairs = [(a,b),(c,d)]
            for fibers in product(pairs, repeat=count):
                for masks in product(range(4), repeat=count):
                    parity = Counter()
                    for preimages in product(*fibers):
                        parity[sum(bits_dot(x,m) for x,m in zip(preimages,masks))%2] += 1
                    balanced = parity[0] == parity[1]
                    assert balanced == any(bits_dot(x^y, m) for (x,y), m in zip(fibers, masks))
                    data[balanced] += 1
        assert data[False] * 2**count == sum(data.values())
        row("one_extra_bit", count=count, cases=sum(data.values()), exceptional=data[False])


def affine(matrix, point):
    return sum(bits_dot(r,point) << j for j,r in enumerate(matrix))


def check_xors():
    for l,r in [(1,1),(1,2),(2,2)]:
        left, right = range(2**l), range(2**r)
        domain = list(product(left,right))
        if l+r<=3:
            hkeys = list(product(right,repeat=len(left)))
            fkeys = list(product(left,repeat=len(right)))
            gkeys = hkeys
        else:
            hkeys = [tuple(affine(m,x) for x in left) for m in product(left,repeat=r)]
            fkeys = hkeys
            gkeys = hkeys
        tested = 0
        for h,f,g in product(hkeys,fkeys,gkeys):
            outputs=set()
            for a,b in domain:
                v=b^h[a]
                w=a^f[v]
                z=v^g[w]
                back_v=z^g[w]
                back_a=w^f[back_v]
                assert (a,b) == (back_a,back_v^h[back_a])
                outputs.add((w,z))
            assert len(outputs)==len(domain)
            tested += 1
        sparse = 0
        for num in range(1,min(4,len(domain))+1):
            for subset in combinations(domain,num):
                count=0
                for m in product(left,repeat=r):
                    first = [b^affine(m,a) for a,b in subset]
                    count += len(set(first)) != num
                assert F(count,2**(l*r)) <= F(num*(num-1),2*2**r)
                sparse += 1
        row("permutation_reindex", left=l, right=r, triples=tested, subsets=sparse)


def check_graph():
    # For every two-bit permutation and bit predictor check the prediction
    # excess identity and both preimage graphs.
    total = 0
    for p in permutations(range(4)):
        inverse = [p.index(y) for y in range(4)]
        for table in range(256):
            f=lambda y,b: (table>>(2*y+b))&1
            g=sum(f(y,inverse[y]//2) for y in range(4))
            spread=sum(f(y,b) for y,b in product(range(4),range(2)))
            hits=sum((b if f(y,b) else 1-b)==inverse[y]//2 for y,b in product(range(4),range(2)))
            assert F(hits,8)-F(1,2)==F(g,4)-F(spread,8)
            total+=1
    row("graph_preimage", cases=total)


def check_defect():
    # All choices of equal partition, two-bit samplers and two selector masks.
    tests=0
    small = [tuple((m>>i)&1 for i in range(4)) for m in range(16)]
    for s in combinations(range(4),2):
        chi=[int(i in s) for i in range(4)]
        for d0,d1 in product(small,repeat=2):
            raw0,raw1 = sum(d0),sum(d1)
            opt=[1,-1] if raw0<=raw1 else [-1,1]
            for a,b in product(small,repeat=2):
                v0,v1=Counter(),Counter()
                corr0=corr1=0
                for i in range(4):
                    v0[d0[i]] += chi[i]==a[i]
                    v1[d1[i]] += chi[i]==b[i]
                    corr0+=(-1)**(chi[i]^a[i])*opt[d0[i]]
                    corr1+=(-1)**(chi[i]^b[i])*opt[d1[i]]
                score=sum(opt[i]*(v0[i]-v1[i]) for i in (0,1))
                assert 2*score==2*abs(raw0-raw1)+corr0-corr1
                assert score<=sum(abs(v0[i]-v1[i]) for i in (0,1))
                tests+=1
    row("independent_partition_defect", cases=tests)


if __name__=="__main__":
    check_extraction()
    check_xors()
    check_graph()
    check_defect()
