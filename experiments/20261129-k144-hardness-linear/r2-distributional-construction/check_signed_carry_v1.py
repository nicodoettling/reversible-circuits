"""Small exact tests for R2.06--09. No full J construction."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
import json
import platform

import carry_v1 as carry
import signed_lpn_v1 as signed
import cosets_v2 as c
from temporal_v1 import Hecke


def algebra():
    # One full-rank column in D=3, a two-bit fine code, and a coarse parity.
    # The test distinguishes raw pair classes while all sums stay small.
    D,k = 3,1
    words = tuple(range(4))
    ccode = lambda x:x
    gcode = lambda x:x//2
    test = lambda x,y:int(x%2 != y%2)
    pc = Fraction(sum(test(x,y) for x in words for y in words if ccode(x)==ccode(y)),4)
    pg = Fraction(sum(test(x,y) for x in words for y in words if gcode(x)==gcode(y)),8)
    signed_score = Fraction()
    for col in range(1,8):
        d = signed.DualSection((col,),D)
        ker = [v for v in range(8) if d.project(v)==0]
        assert sorted({z ^ d.lift(d.project(z)) for z in range(8)})==ker
        for y in range(8):
            # Exactly average independent seed and Bernoulli-1/4 bits.
            mass = sum(Fraction(3**(D-(y^(u*col)).bit_count()),4**D) for u in (0,1))/2
            gap = mass-Fraction(1,8)
            for x,x2 in product(words,repeat=2):
                shifts = ker if ccode(x)!=ccode(x2) else (0,)
                lead = d.lift(gcode(x)^gcode(x2))
                sign = Fraction(sum((-1)**(((lead^z)&y).bit_count()) for z in shifts),len(shifts))
                signed_score += Fraction(1,7*16)*gap*sign*(test(x,x2)-pc)
    gamma = (1-Fraction(2**k,2**D))*(2**D*Fraction(3,4)**D-1)/(2**D-1)
    assert signed_score == gamma*Fraction(1,2)*(pg-pc)
    return dict(gamma=str(gamma),signed_score=str(signed_score),pc=str(pc),pg=str(pg))


def collision():
    s=15
    a,b,j = (c.literal.ID[0,i,k,"I"] for i,k in ((0,1),(1,2),(0,2)))
    table = Hecke(s,(j,),(a,b,j))
    pairs = signed.CollisionPairs(table,3)
    words = list(product(table.alphabet,repeat=3))
    expected = {x+y[::-1] for x,y in product(words,repeat=2) if table.encode(x)==table.encode(y)}
    ranked = {pairs.word(rank) for rank in range(pairs.total)}
    assert len(ranked)==pairs.total and ranked==expected
    probes = tuple((1<<bit,1,1,1,1,1) for bit in (0,15,30))
    assert all(c.apply_point(s,w,p)==p for p in probes for w in ranked)
    return dict(letters=len(table.alphabet),length=6,collision_words=pairs.total)


def carries():
    cases=[]
    w=carry.base_word()
    assert len(w)==88
    for s,k in ((15,3),(16,4),(31,5)):
        u=carry.witness(s)
        assert c.apply_point(s,w,u)==(u[0]^1,*u[1:])
        probes=(u,(u[0],1,1,1,1,(1<<s)+1),(u[0],1,1,1,1,1))
        bad=Counter()
        low=set()
        for mask in range(1<<k):
            g=carry.conjugator(k,mask)
            v=carry.conjugate_word(k,mask)
            assert len(g)==2*k+4*mask.bit_count() and len(v)==88+2*len(g)
            moved=c.apply_point(s,g[::-1],u)
            assert c.apply_point(s,v,moved)!=moved
            low.add(c.apply_point(s,g,u)[5] % (1<<s))
            for ix,p in enumerate(probes):
                bad[ix]+=int(c.apply_point(s,v,p)!=p)
        assert len(low)==1<<k and max(bad.values())<=2
        cases.append(dict(s=s,k=k,distinct_low=len(low),bad_per_probe=list(bad.values())))
    return cases


def projectors():
    from conservation_v1 import coefficient_integers
    out=[]
    for n in (1,2,8,18*15):
        den,coeff=coefficient_integers(n)
        norm=Fraction(sum(abs(x) for x in coeff),den)
        assert sum(coeff)==den and norm<16
        # Evaluate directly only at three small ranks and use elementary
        # integer root factors for the full-dimensional boundary.
        for r in {1,min(2,n),min(3,n)}:
            assert sum(v << (r*(n-i)) for i,v in enumerate(coeff))==0
        out.append(dict(n=n,coefficient_bits=max(abs(v).bit_length() for v in coeff),
                        numerator_norm_bits=sum(abs(v) for v in coeff).bit_length()))
    return out


if __name__=='__main__':
    print(json.dumps(dict(python=platform.python_version(),algebra=algebra(),collision=collision(),
                          carries=carries(),projectors=projectors()),sort_keys=True,indent=2))
