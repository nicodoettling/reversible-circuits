"""Exact finite regressions for product selectors, physical voltages and self-keying."""
from collections import Counter
from itertools import product as cartesian
import json
import platform
import random
import sys

sys.dont_write_bytecode=True
import matrix_section_001 as one
import mixed_voltage_001 as mixed
import product_section_001 as prod
import voltage_001 as voltage


def mark_matrix(t,marks):
    return prod.left_matrix(t,marks,tuple(1<<i for i in range(3*t)))


def trace_formula():
    out={}
    for n in range(2,5):
        total=Counter()
        for word in range(1<<(n*n)):
            rows=tuple((word>>(j*n))&((1<<n)-1) for j in range(n))
            basis={}
            if all(one.independent(basis,v) for v in rows):
                total[prod.trace(rows)]+=1
        assert total[0]-total[1]==(-1)**n*(1<<(n*(n-1)//2))
        for bit in (0,1):
            assert prod.trace(prod.trace_matrix(n,bit,3,lambda w:0))==bit
        out[n]=[total[0],total[1]]
    return out


def navigation():
    lengths=[]
    for sd in (14429,714429,900409):
        rng=random.Random(sd)
        targets=[]
        for t in (2,3):
            n=3*t
            rows=[1<<j for j in range(n)]
            for _ in range(3*n):
                i,j=rng.sample(range(n),2)
                rows[i]^=rows[j]
            targets.append(tuple(rows))
        parity=rng.getrandbits(6)
        marks=prod.program_marks(2,targets,parity,(2,4,5,2,0))
        actual=0
        for a in marks:
            actual^=1<<a
        assert actual==parity
        for t,want in zip((2,3),targets):
            assert mark_matrix(t,marks)==want
        lengths.append(len(marks))
    return lengths


def triangular():
    counts={}
    for s in (15,16,17,21,31):
        d=max(0,s-16)
        inputs=list(cartesian((0,1),repeat=d)) if d<=5 else [tuple(random.Random(sd+j).getrandbits(1) for j in range(d)) for sd in (14429,714429,900409)]
        for target in inputs:
            w=voltage.prescribed(s,target)
            assert len(w)==36*s
            if d:
                assert voltage.readout(s,w)==target
        counts[s]=len(inputs)
    return counts


def fields():
    counts={}
    for w in (1,2,4,8):
        bad=0
        for x in range(1,1<<w):
            if not any(mixed.field_product(w,x,y)==1 for y in range(1,1<<w)):
                bad+=1
        assert bad==0
        counts[w]=(1<<w)-1
    return counts


def physical():
    s=112
    cfg=(2,4,1)
    found=Counter()
    for sd in (14429,714429,900409):
        rng=random.Random(sd)
        p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
        for pair in ((0,1),(0,2)):
            c=mixed.color(s,p,pair,cfg)
            for a in range(144):
                if a%4!=2:
                    moved=mixed.prior.apply_point(s,(a,),p)
                    assert mixed.color(s,moved,pair,cfg)==c
            for code in range(2):
                w=mixed.menu(pair,2,code)
                assert len(w)==496
                t=mixed.poly_gate(pair[0],4|(code<<1))
                u=mixed.open_gate(pair[1],0,1)
                pp=mixed.prior.apply_point(s,t,p)
                pq=mixed.prior.apply_point(s,u,p)
                both=mixed.prior.apply_point(s,u,pp)
                ideal=c^mixed.color(s,pp,pair,cfg)^mixed.color(s,pq,pair,cfg)^mixed.color(s,both,pair,cfg)
                endpoint,val=mixed.lifted(s,w,p,pair,cfg)
                assert endpoint==p and val==ideal
                otherpair=(0,3) if pair==(0,1) else (0,1)
                assert mixed.lifted(s,w,p,otherpair,cfg)==(p,0)
                found[str(val)]+=1
        b=mixed.open_gate(0,0,1)
        changed=mixed.prior.apply_point(s,b,p)
        mask=(1<<s)-1
        assert changed[0]==(p[0]^(((p[0]>>s)&mask)>>1))
        for h in range(6):
            tri=prod.triangle(h,1)
            assert voltage.lifted(s,tri,p)==(p,0)
    return dict(found)


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"trace_counts":trace_formula(),
                      "product_navigation_lengths":navigation(),"prescribed_panels":triangular(),
                      "nonzero_field_elements":fields(),"mixed_lamp_counts":physical()},sort_keys=True))
