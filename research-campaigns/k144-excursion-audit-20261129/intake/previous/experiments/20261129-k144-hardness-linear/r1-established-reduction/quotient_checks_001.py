"""Exhaustive faithful subalphabet checks for full-quotient arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import platform
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PREVIOUS=HERE.parents[2]/"research-campaigns/k144-hardness-linear-20261129/intake/positive/campaign/intake/previous/experiment"
sys.path.insert(0,str(PREVIOUS/"r3-reference-and-redteam"))
import k144_short_reference as reference
from quotient_001 import Fiber, Quotient
from cosets_v2 import literal


def atom(q):
    return repr(q)


def finite_score():
    rows=[]
    for a,b in (((0,1,3),(4,2,1)),((2,1,0),(0,0,4)),((1,1,2),(4,0,0)),((2,2,1),(2,2,1))):
        mu=[Fraction(x,sum(a)) for x in a]
        pi=[Fraction(x,sum(b)) for x in b]
        tv=sum(abs(x-y) for x,y in zip(mu,pi))/2
        score=[None if x==0 else y/x for x,y in zip(mu,pi)]
        gain=sum(y*x*(1 if score[i] is None or score[i]>score[j] else Fraction(1,2) if score[i]==score[j] else 0)
                 for i,y in enumerate(pi) for j,x in enumerate(mu) if y and x)-Fraction(1,2)
        assert gain>=tv/2
        rows.append([str(tv),str(gain)])
    return rows


def enumerate_fibers(s,alphabet,nmax):
    qspace=Quotient(s,alphabet)
    fiber=Fiber(qspace,nmax)
    layers=[]
    for n in range(nmax+1):
        layer=defaultdict(list)
        for w in product(alphabet,repeat=n):
            layer[qspace.value(w)].append(w)
        layers.append(layer)
    universe=set().union(*layers)
    for endpoint in universe:
        assert fiber.counts(endpoint)==tuple(len(layer.get(endpoint,())) for layer in layers)
    for n,layer in enumerate(layers[:5]):
        for endpoint,words in layer.items():
            for rank,word in enumerate(words):
                assert fiber.unrank(endpoint,n,rank)==word
    return qspace,fiber,layers


def faithful_band(alphabet):
    qspace,fiber,layers=enumerate_fibers(15,alphabet,6)
    bins={}
    for n in (2,4):
        true=Counter()
        for q,words in layers[n].items():
            for word in words:
                mid=n//2
                if reference.positive_key(word[:mid])==reference.positive_key(word[mid:][::-1]):
                    true[q]+=1
            if true[q]:
                assert true[q]==len(words)
        bins[n]=true
    d=len(alphabet)
    heat={n:Fraction(sum(c.values()),d**n) for n,c in bins.items()}
    total=sum(heat.values())
    beta=Counter()
    for n,c in bins.items():
        for q,count in c.items():
            beta[q]+=Fraction(count,d**n)/total
    thin=Counter()
    for q,mass in beta.items():
        u,v=fiber.bulk_ratio(q,2)
        thin[q]=mass*Fraction(u,v)
    acceptance=sum(thin.values())
    assert acceptance==heat[2]/total and acceptance>=Fraction(1,2)
    assert all(thin[q]/acceptance==Fraction(bins[2][q],sum(bins[2].values())) for q in beta)
    word=fiber.thin_and_lift(lambda:(),2,lambda width:0)
    assert qspace.value(word)==()
    return {"alphabet":alphabet,"J_order":len(qspace.reps),"length6_quotient_vertices":len(layers[6]),
            "literal_return_counts":{str(n):sum(c.values()) for n,c in bins.items()},
            "kernel_vertices":len(beta),"thin_acceptance":str(acceptance)}


if __name__=="__main__":
    i=literal.ID
    alphabets=(tuple(sorted((i[0,0,1,"I"],i[0,0,1,"G"],i[0,0,1,"B"],i[0,1,0,"B"],i[1,1,2,"B"]))),
               tuple(sorted((i[0,0,1,"I"],i[0,1,0,"I"],i[1,1,2,"B"]))),
               (i[0,0,1,"B"],))
    print(json.dumps({"python":platform.python_version(),"s":15,"score":finite_score(),
                      "exhaustive":[faithful_band(a) for a in alphabets]},sort_keys=True))
