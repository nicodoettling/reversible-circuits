from collections import Counter
from fractions import Fraction
from itertools import product
import json
import relative_amalgam_v1 as lift

am=lift.am


def key(s,w):
    """Direct native linear action of these I/B literals on two physical coordinates."""
    axes=list(range(2))
    mask=(1<<s)-1
    vals=[]
    for h in axes:
        for n in range(3*s):
            v=1<<n
            for a in reversed(w):
                hh,i,j,c=am.lit.SYMBOLS[a]
                if hh!=h:
                    continue
                t=(v>>(j*s))&mask
                if c=="B":
                    t=(t>>1)|((t&1)<<(s-1))
                elif c!="I":
                    raise ValueError("outside finite fixture")
                v^=t<<(i*s)
            vals.append(v)
    return tuple(vals)


def run():
    lit=am.lit
    tags=(lit.ID[0,0,1,"I"],lit.ID[0,1,0,"I"],lit.ID[0,0,2,"B"],
          lit.ID[0,1,2,"B"],lit.ID[1,0,1,"B"])
    g=am.Geometry(15,tags,[am.swap_tag(0,0,1)])
    m=2
    tool=lift.Lift(g,m)
    targets={key(15,r):i for i,r in enumerate(g.reps)}
    open_weights=Counter()
    target_words=set()
    for n in range(m,2*m+1,2):
        for w in product(tags,repeat=n):
            k=key(15,w)
            if k in targets:
                y,j=g.value(w)
                open_weights[y]+=len(tags)**(2*m-n)
                if k==key(15,()) and n==m:
                    target_words.add(w)
    uniform=Counter()
    total=0
    for y,mass in open_weights.items():
        num,den,j=tool.weights(y)
        assert mass==den
        assert targets[key(15,tool.spelling(y)[::-1])]==j
        total+=num
        if not num:
            continue
        count=tool.heat.counts((y,j))[m]
        for i in range(count):
            w=tool.heat.unrank((y,j),m,i)
            uniform[w]+=Fraction(mass*num,den*count)
    assert set(uniform)==target_words and len(set(uniform.values()))==1
    acceptance=Fraction(total,sum(open_weights.values()))
    assert acceptance>=Fraction(1,g.size*(1+m//2))
    return {"m":m,"open_y":len(open_weights),"ideal_root_words":len(target_words),
            "J":g.size,"acceptance":str(acceptance),"normalizer":sum(open_weights.values()),
            "uniform_mass_per_accepted_literal":str(next(iter(uniform.values())))}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
