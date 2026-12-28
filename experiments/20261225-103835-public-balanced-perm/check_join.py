"""Exact schedule counts and small full-code models for join.tex."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, permutations
import json


def row(test, **fields):
    print(json.dumps(dict(test=test, **fields), sort_keys=True))


def check_activation():
    for w in (4, 5, 6, 7, 9, 15, 32, 63, 128):
        probs = set()
        for i in range(w):
            hit = [j for j in range(w) if abs(j-i)<=3]
            d = len(hit)
            p = (1-(1-F(d,2*w))**w)/d
            assert p > F(1,8)
            trials = sum((2*w-d)**t * (2*w)**(w-1-t) for t in range(w))
            assert trials == p*(2*w)**w
            assert p*(1/(8*p)) == F(1,8)
            probs.add(d)
        row("erasure", windows=w, degrees=sorted(probs))


def check_last():
    # Keep only neighborhoods as scheduled categories. Enumerate all category
    # streams and check that conditional last positions vary independently.
    for d,e in ((2,2),(2,3),(3,3),(3,4)):
        n=5
        counts = {}
        for seq in product(range(d+e+1),repeat=n):
            categories=tuple(0 if x<d else 1 if x<d+e else 2 for x in seq)
            if 0 not in categories or 1 not in categories:continue
            x=next(x for x in seq[::-1] if x<d)
            y=next(x-d for x in seq[::-1] if d<=x<d+e)
            counts.setdefault(categories,Counter())[x,y]+=1
        for c in counts.values():
            assert len(c)==d*e and len(set(c.values()))==1
        row("last_ranks", categories=len(counts), first=d, second=e)


def check_order_bit():
    for width in range(1,12):
        counts=Counter()
        for rank in range(1<<width):
            u,b = divmod(rank,2)
            assert rank%24 == 2*(u%12)+b
            counts[u%12,b]+=1
        assert all(counts[u,0]==counts[u,1] for u in range(12))
        row("finite_low_bits", width=width, ranks=1<<width)


def check_trajectory():
    # Conditioning on a successful schedule and an arbitrary fixed exterior,
    # use one visible old order bit, one resampled order bit, two terminal
    # low bits, two mask bits, independent c,v,U and one idle two-bit Z.
    Q=range(4)
    num=0
    for P in permutations(Q):
        chi=lambda z:P.index(z)//2
        for mask in Q:
            push=[Counter(),Counter()]
            selected=[Counter(),Counter()]
            totals=[0,0]
            raw=[Counter(),Counter()]
            tables=[Counter(),Counter()]
            for a,x,r,d,idle,c,v,u in product(range(2), range(2), range(2),
                                             Q,Q,range(2),range(2),range(2)):
                W = r if a else x
                # Last-hit parity from the ordinary rank tape.
                Z=d^mask
                Y=P[2*x+u] if a and not c else Z
                after=Y^mask
                push[a][W,after,c]+=1
                totals[a]+=int(chi(Y)==x)
                h=chi(Z)^((1^x) if a and c else v)
                if h==0:
                    selected[a][x,Y]+=1
                # Check that the common encoding is involutive.
                new_d,new_idle=(idle^mask,d^mask)
                assert (new_idle^mask,new_d^mask)==(d,idle) and new_d^mask==idle
                # Every predictor on the visible two-bit terminal.
                raw[a][x,Y]+=1
                for e2 in range(2):
                    tables[a][x,Y]+=(-1)**(a+h*e2)
            for table in push:
                assert len(table)==16 and len(set(table.values()))==1
            assert selected[0]==selected[1]
            assert all(tables[0][q]+tables[1][q]==0 for q in set(tables[0])|set(tables[1]))
            assert F(totals[1]-totals[0],sum(push[0].values()))==F(1,4)
            for f in product(range(2),repeat=4):
                eps=F(sum(f[y]==chi(y) for y in Q),4)-F(1,2)
                vals=[sum(c for (x,y),c in r.items() if f[y]==x) for r in raw]
                assert F(vals[1]-vals[0],sum(push[0].values()))==eps/2
                num+=1
    row("trajectory_and_bit",permutations=24,masks=4,predictor_checks=num,activated_gap="1/4")


if __name__=="__main__":
    check_activation()
    check_last()
    check_order_bit()
    check_trajectory()
