from collections import Counter
from itertools import product
import json,platform
import syllable_cyclic_v1 as cy

am=cy.am


def main():
    s=15
    mark=cy.whole.relative.src.phase_marker(0,0,1)
    extra=am.lit.ID[1,0,1,"B"]
    geo=am.Geometry(s,tuple(sorted(set(mark+(extra,)))),[])
    assert len(geo.alphabet)==4 and geo.size==4
    lift=cy.whole.relative.Lift(geo,6)
    y,j=geo.value(mark)
    assert j!=0 and lift.kernel_phase(y)==j
    name=cy.pack(lift,y)
    chart=cy.Cyclic(lift,name)
    assert chart.phase==j
    # Here P is trivial, each coset corresponds to an element of elementary
    # abelian J, and D is C2 x C2 on distinct axes. Implement the twist manually.
    jc=[]
    for p in geo.trans:
        q=j
        for a in geo.reps[p]:
            q=geo.right[q,a]
        jc.append(geo.coord[q][0])
    def phasepack(v):
        data=list(v)
        while len(data)>=2 and (jc[data[0][0]],data[0][1])==data[-1]:
            data=data[1:-1]
        if len(data)>=2 and jc[data[0][0]]==data[-1][0]:
            a,z=data[0][1],data[-1][1]
            tails=tuple(x if not v else v if not x else () for x,v in zip(a,z))
            data=data[1:-1]+[(data[-1][0],tails)]
        word=tuple(data)
        if not word:
            return ()
        reps=[]
        for _ in range(2*len(word)):
            reps.append(word)
            c,val=word[0]
            word=word[1:]+((jc[c],val),)
        return min(reps)
    states=Counter({am.ROOT:1})
    out=[]
    for n in range(1,12):
        nxt=Counter()
        for state,ways in states.items():
            for a in geo.alphabet:
                nxt[geo.append(state,a)]+=ways
        states=nxt
        if n<9:
            continue
        hist=Counter({(y,p):v for (y,p),v in states.items() if phasepack(y)==name})
        totals=[]
        for p in range(geo.size):
            ref={q:v for q,v in hist.items() if q[1]==p}
            num=sum(ref.values())
            assert chart.count(n,p)==num
            totals.append(num)
            if num<=3000:
                sampled=Counter(chart.state_at(n,p,r) for r in range(num))
                assert sampled==ref
            else:
                for r in (0,num//2,num-1):
                    assert chart.state_at(n,p,r) in ref
        out.append(dict(clock=n,total_formal_states=len(states),mass_by_raw_phase=totals))
    assert out[-1]["mass_by_raw_phase"][j]>0
    other=cy.whole.relative.src.phase_marker(1,0,1)
    w=mark+other+(0,)*(36*s-len(mark)-len(other))
    assert len(w)==540
    for h,p in product(range(6),range(3*s)):
        x=tuple(1<<p if d==h else 1 for d in range(6))
        assert am.cos.apply_point(s,w,x)==x
    # The J deletion acts nontrivially, although w itself is physically true.
    erased=tuple(a for a in w if a%4!=2)
    assert any(am.cos.apply_point(s,erased,pt)!=pt for pt in lift.panel)
    print(json.dumps(dict(s=s,positive_true_phase=j,cyclic_namesize=len(name),raw=out,
              fixed_length=len(w),basis_columns=18*s,python=platform.python_version()),sort_keys=True))

if __name__=="__main__":
    main()
