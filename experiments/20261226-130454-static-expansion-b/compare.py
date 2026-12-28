"""Exact energy on all literal words at one product. Input from observation.hpp."""
import json
from fractions import Fraction as Q
import sys


def load(name):
    with open(name+".jsonl") as stream:
        return [json.loads(z) for z in stream]


def main(n):
    rows = load(f"observed{n}")
    graph = rows[0]
    target = graph["target"]
    assert graph['width']==n
    group = [r for r in load("overlap3" if n==3 else "overlap128")
             if r.get("target")==target and "width" in r][0]
    for k in ("words","full_left","full_right"):
        assert group[k]==graph[k]
    assert group["classes"]==graph["components"] and group["unmerged_incidents"]==graph["edges"]
    if n==4:
        rec = load("sample")[127]
        assert rec["target"]==target==8976537839380
        for key in ("words","components","edges","max_mass"):
            assert rec[key]==graph[key]
        lower = next(r for r in rows if "gap_exp" in r)
        upper = next(r for r in rows if "upper_exp" in r)
        assert lower["gap_exp"]==rec["bound"] and upper["upper_exp"]==rec["upper"]
    score = next(r for r in rows if r.get("check")=="score")
    merged = next(r for r in rows if r.get("check")=="merge")
    norm = score["square"]-Q(score["sum"]**2, merged["mass"])
    assert norm>0
    assert merged["classes"]<=graph["components"] and merged["mass"]>=score["mass"]
    energy = {}
    for r in rows:
        if r.get("check")!="energy":
            continue
        key = (r["layer"],r["first"])
        assert key not in energy
        if key==(1,1):
            assert r["names"]==graph["full_left"]
        if key==(1,2):
            assert r["names"]==graph["full_right"]
        energy[key] = sum((Q(v,m) for m,v in r["nonzero_by_size"]),Q())/norm
        assert 0<=energy[key]<=1
    assert energy[1,1]==0
    for i in range(1,5):
        e = [energy[0,j] for j in range(i,11,4)]
        assert max(e)<=energy[1,i]<=sum(e)
    a = [energy[1,i] for i in range(1,5)]
    c = [energy[0,i] for i in range(1,11)]
    orig = sum(a[:2])/2
    conditional = orig*norm/(score["square"]-Q(score["sum"]**2,score["mass"]))
    assert conditional>=orig
    both = sum(a)/4
    one = sum(c)/20
    assert orig>0 and both/5<=one<=3*both/5
    def exponent(x):
        k=0
        while x*2<=1:
            x*=2
            k+=1
        return k
    print(json.dumps(dict(width=n, target=target, words=graph["words"],
        before=graph["components"], after=merged["classes"], support_component=merged["mass"],
        old_mass=score["mass"], layers=list(map(float,a)), starts=list(map(float,c)),
        two=float(orig),two_conditional=float(conditional),four=float(both),half_lazy=float(one),multiplier=float(both/orig),
        dyadic_upper=[exponent(z) for z in (orig,both,one)],
        exact=[str(z) for z in (orig,both,one,conditional)]),sort_keys=True))


if __name__=="__main__":
    for n in sys.argv[1:]:
        main(int(n))

