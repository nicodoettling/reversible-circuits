"""Finite exact checks for hidden-multiplicity and mixed carry banks."""
from collections import Counter
from itertools import combinations,product
from math import comb
import json
import platform
import random
import carry_bank_v1 as bank
import multiplicity_v1 as mult
import mixed_switch_v1 as switch
import cosets_v2 as c


def toy(s,x):
    return (5*x+1) % (1<<s)


def is_check():
    cases=[]
    for vertices,edges in ((2,((0,1),)),(3,((0,1),(1,2))),
                           (4,((0,1),(1,2),(0,2))),
                           (5,((0,1),(1,2),(2,3),(3,4)))):
        s,data=mult.independent_set_instance(vertices,edges)
        rows,tail,r,out=data
        t=len(rows)//2
        count=sum(all(mult.row_value(row,z)==0 for row in rows) for z in range(1<<t))
        inds=sum(all(not ((bits>>i&1) and (bits>>j&1)) for i,j in edges)
                 for bits in range(1<<vertices))
        used={v for e in edges for v in e}
        assert count==4*(1<<(t-vertices-3))*(inds+2**(vertices-len(used)))
        cases.append(dict(vertices=vertices,edges=len(edges),count=count,independent_sets=inds))
    return cases


def frames():
    out=[]
    for s in (15,16,31,64):
        for seed in (17,29,53):
            r=random.Random(seed)
            data=mult.transcript(s,toy,True,r.getrandbits)
            w=mult.frame(s,data)
            assert len(w)==36*s and mult.decode(s,w)==data
            p=(1<<s,1,1,1,1,1<<s)
            assert c.apply_point(s,w,p)==p
        out.append(dict(s=s,length=36*s,seeds=[17,29,53]))
    return out


def banks():
    out=[]
    for s in (15,31):
        k=2
        points=[bank.point(s,k,b) for b in range(1<<k)]
        for z in range(1<<(1<<k)):
            w=bank.bank(k,z)
            assert len(w)==104*(1<<k)-16 and bank.charge(s,k,w)==z
        tests=0
        for shift in (0,1,2,3):
            for low in (0,1,2,3,(1<<s)-2,(1<<s)-1):
                p=(1<<s,1,1,1,1+shift,(1<<s)|low)
                changed=[c.apply_point(s,bank.carry.conjugate_word(k,b),p)!=p for b in range(1<<k)]
                assert sum(changed)<=1
                tests+=1
        k0,n=bank.schedule(s)
        w=bank.three(s,(1<<n)-1,(1<<n)//3)
        assert len(w)==36*s and all(c.apply_point(s,w,p)==p for p in points)
        out.append(dict(s=s,checked_masks=16,explicit_slice=tests,native_bank_rank=n))
    return out


def switches():
    n=4
    samples=[]
    for bits in product((0,1),repeat=2*n):
        if sum(bits)%2==0:
            w=tuple(a for b in bits for a in switch.HALVES[b])
            samples.append(w)
    hist=Counter()
    p=(1<<15,1,1,1,1,1<<15)
    for w in samples:
        for payload in product((0,1),repeat=2):
            changed=switch.program(w,payload)
            hist[changed]+=1
            if changed!=w:
                # All input cells have total charge zero and preserved charge.
                parsed=[switch.PAIRS[changed[i:i+176]] for i in range(0,len(w),176)]
                assert sum(a^b for a,b in parsed)%2==0
    assert set(hist)==set(samples) and set(hist.values())=={4}
    for w in samples[:4]:
        assert c.apply_point(15,w,p)==p
    return dict(carriers=len(samples),payloads=4,uniform_histogram_count=4)


def insertions():
    # C2 symbols 0 is neutral, 1 flips, l=4, m=10 includes a two-letter remainder.
    l,m=4,10
    rr=(1,0,0,1)
    n=m//l
    short=[w for w in product((0,1),repeat=m-l) if sum(w)%2==0]
    ways=Counter(w[:i*l]+rr+w[i*l:] for w in short for i in range(n))
    universe=[w for w in product((0,1),repeat=m) if sum(w)%2==0]
    j=lambda w:sum(w[l*i:l*(i+1)]==rr for i in range(n))
    assert all(ways[w]==j(w) for w in universe)
    return dict(return_words=len(universe),marked_hist=dict(Counter(j(w) for w in universe)))


if __name__=='__main__':
    print(json.dumps(dict(python=platform.python_version(),is_counts=is_check(),frames=frames(),
                          banks=banks(),switches=switches(),insertions=insertions()),
                     indent=2,sort_keys=True))
