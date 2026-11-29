from collections import Counter
from itertools import product
import json
import platform
import syllable_excursion_v1 as sh

am=sh.am


def main():
    tag=am.lit.ID
    tags=tuple(tag[h,0,1,"B" if h<2 else "I"] for h in range(4))
    b,c,i,k=tags
    geo=am.Geometry(15,tags,[])
    lift=sh.relative.Lift(geo,4)
    w=(c,i,b,k,b,i,k,c)
    y,phase=geo.value(w)
    assert phase==0 and len(y)==4 and y[0]==y[-1]
    core=y[1:-1]
    assert core[0][0]!=core[-1][0] and lift.kernel_phase(core)==0
    chart=sh.Shells(lift,core)
    ref=Counter()
    states=Counter()
    for n in (4,6,8):
        for raw in product(tags,repeat=n):
            if raw.count(b)%2 or raw.count(c)%2:
                continue
            val,j=geo.value(raw)
            residue=val
            while len(residue)>=2 and residue[0]==residue[-1]:
                residue=residue[1:-1]
            if residue==core:
                ref[n,j]+=1
                if n==8:
                    states[val,j]+=1
        for j in range(geo.size):
            assert chart.count(n,j)==ref[n,j],(n,j,chart.count(n,j),ref[n,j])
    assert len({val for val,j in states if len(val)>len(core)})>=2
    for j in range(geo.size):
        ranks=Counter(chart.state_at(8,j,r) for r in range(chart.count(8,j)))
        assert ranks=={q:n for q,n in states.items() if q[1]==j}
    # Every count of excursions at every internal split, including many paths to a midpoint.
    cuts=0
    for length in (2,4,6,8):
        for split in range(1,length):
            expected=Counter()
            for seq in product((b,c),repeat=length):
                val=am.DZERO
                hist=[]
                for a in seq:
                    val=chart.factor_step(val,a)
                    hist.append(val)
                if hist[-1]==am.DZERO and am.DZERO not in hist[:-1]:
                    expected[hist[split-1]]+=1
            assert sum(expected.values())==chart.exc[length]
            assert Counter(chart.midpoint(length,split,r) for r in range(chart.exc[length]))==expected
            cuts+=1
    # Physical P swap really acts on two different B labels, including reversal.
    a0,a1=tag[0,0,1,"I"],tag[0,1,0,"I"]
    x,z=tag[0,0,2,"B"],tag[0,1,2,"B"]
    gg=am.Geometry(15,(a0,a1,x,z,c),[am.swap_tag(0,0,1)])
    twist=object.__new__(sh.Shells)
    twist.geo=gg
    verified=0
    for j,rep in enumerate(gg.reps):
        twist.phase=j
        twist.source_phase.cache_clear()
        twist.back.cache_clear()
        for color,rep_index in enumerate(gg.trans):
            h=gg.reps[rep_index]
            for middle in ((x,), (z,), (x,z), (x,c)):
                plain=gg.value(middle)[0][0][1]
                restored=twist.back(color,plain)
                expected=gg.value(rep+h+middle[::-1]+h[::-1]+rep[::-1])
                assert expected==((restored,),0)
                verified+=1
    print(json.dumps(dict(python=platform.python_version(),s=15,clocks=[4,6,8],
         counts={str(n):[ref[n,j] for j in range(geo.size)] for n in (4,6,8)},
         total_ranks=sum(states.values()),state_types=len(states),wrapped_types=sum(len(v)>len(core) for v,j in states),
         cut_histograms=cuts,actual_twist_checks=verified),sort_keys=True))

if __name__=="__main__":
    main()
