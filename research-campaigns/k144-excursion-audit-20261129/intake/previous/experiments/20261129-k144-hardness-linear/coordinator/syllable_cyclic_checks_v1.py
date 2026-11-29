from collections import Counter,defaultdict
from itertools import product
import json
import platform
import syllable_cyclic_v1 as cy

am=cy.am


def commuting_pack(y):
    a=list(y)
    while len(a)>1 and a[0]==a[-1]:
        a=a[1:-1]
    split=False
    if len(a)>1 and a[0][0]==a[-1][0]:
        u,w=a[0][1],a[-1][1]
        # The two independent B marks have separate coordinates, each C2.
        s=tuple(t if not v else v if not t else () for t,v in zip(u,w))
        a=a[1:-1]+[(a[-1][0],s)]
        split=True
    if not a:
        return (),split
    return min(tuple(a[i:]+a[:i]) for i in range(len(a))),split


def small():
    tag=am.lit.ID
    tags=tuple(tag[h,0,1,"B" if h<2 else "I"] for h in range(4))
    geo=am.Geometry(15,tags,[])
    lift=cy.whole.relative.Lift(geo,4)
    b,c,i,k=tags
    family=[(),(b,i,b,i),(c,i,c,i)]
    names={commuting_pack(geo.value(z)[0])[0] for z in family}
    bins=defaultdict(Counter)
    types=Counter()
    for n in (4,6,8):
        for z in product(tags,repeat=n):
            if z.count(b)%2 or z.count(c)%2:
                continue
            y,j=geo.value(z)
            name,split=commuting_pack(y)
            if name in names:
                bins[name,n,j][y,j]+=1
                types[split]+=1
    n_ranks=n_splits=0
    detail=[]
    for name in sorted(names):
        chart=cy.Cyclic(lift,name)
        for n in (4,6,8):
            for j in range(geo.size):
                vals=bins[name,n,j]
                count=sum(vals.values())
                assert chart.count(n,j)==count,(len(name),n,j,chart.count(n,j),count)
                # The empty canonical class has the single state using all ranks.
                if name:
                    actual=Counter(chart.state_at(n,j,r) for r in range(count))
                    assert actual==vals
                    n_ranks+=count
                else:
                    if count:
                        assert set(vals)=={((),j)}
                        assert chart.state_at(n,j,count-1)==((),j)
            if name:
                n_splits+=sum(part.count(n,j) for part in chart.parts if isinstance(part,cy.Split)
                              for j in range(geo.size))
        detail.append((len(name),len(chart.parts),sum(bins[name,8,0].values())))
    assert n_splits==types[True] and n_splits>0
    return dict(charts=detail,complete_nonempty_ranks=n_ranks,split_ranks=n_splits,
                physical_clock8=4**8)


def nonabelian():
    tags=tuple(am.lit.ID[0,i,j,"B"] for i,j in ((0,1),(1,0),(2,1)))
    geo=am.Geometry(15,tags,[])
    heat=am.Heat(geo,7)
    def left(v,a):
        return (am.hx.canonical((am.hx.tag(a),)+v[0]),)+v[1:]
    goals={left(am.DZERO,a) for a in tags}
    goals.update(left(left(am.DZERO,a),b) for a,b in product(tags,repeat=2) if a!=b)
    cases=ranks=0
    for d in goals:
        obj=object.__new__(cy.Split)
        obj.geo,obj.heat,obj.limit,obj.d=geo,heat,7,d
        for n in range(2,8):
            paths=[]
            for native in product(tags,repeat=n):
                vals=[am.DZERO]
                for a in native:
                    vals.append(left(vals[-1],a))
                if vals[-1]==d:
                    paths.append(vals)
            for i in range(1,n):
                ref=Counter(v[i] for v in paths if am.DZERO not in v[1:i+1] and d not in v[i:-1])
                size=sum(ref.values())
                assert size==obj.seam(i,n-i)
                ret=Counter(obj.split_midpoint(i,n-i,r) for r in range(size))
                assert ret==ref,(d,i,n,ret,ref)
                cases+=1
                ranks+=size
    return dict(finite_targets=len(goals),cut_histograms=cases,midpoint_ranks=ranks)

if __name__=="__main__":
    print(json.dumps(dict(physical=small(),nonabelian=nonabelian(),
                          python=platform.python_version()),sort_keys=True))
