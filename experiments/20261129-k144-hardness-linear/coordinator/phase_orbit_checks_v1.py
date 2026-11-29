from collections import Counter
from itertools import product
import json,platform
import phase_orbit_v1 as mod
am=mod.am


def main():
    words=mod.high_words()
    orders={}
    for g in words:
        r,v=1,g
        while v!=mod.E:
            r+=1
            v=mod.mult(v,g)
        orders.setdefault(r,g)
    assert len(words)==168 and max(orders)==7
    choices=tuple(orders[k] for k in sorted(orders))
    rows=[]
    columns=0
    for n in range(len(choices)+1):
        phase=tuple(choices[(n+i)%len(choices)] for i in range(6)) if n<len(choices) else mod.ONE
        jword=tuple(am.lit.ID[h,i,j,"I"] for h,g in enumerate(phase) for i,j in words[g])
        marks=mod.Marks(phase)
        assert mod.high(jword)==phase
        for h in range(6):
            w=marks.menu(h)
            assert marks.read(w)==(h,)
            assert marks.read(jword+w+jword[::-1])==(h,)
            for axis,p in product(range(6),range(45)):
                x=tuple(1<<p if i==axis else 1 for i in range(6))
                assert am.cos.apply_point(15,w,x)==x
                columns+=1
        rows.append([len(marks.axes),max(len(marks.menu(h)) for h in range(6))])
    print(json.dumps(dict(python=platform.python_version(),H=len(words),orders=sorted(orders),
                          six_mark_fixtures=rows,physical_columns=columns),sort_keys=True))

if __name__=="__main__":
    main()
