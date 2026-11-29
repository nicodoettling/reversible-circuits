"""Bounded exact representation and free-tree rank checks, with native marker diagnostics."""
from collections import Counter
from itertools import product
import json
import owner_voltage_v1 as marked
import stallings_domain_v2 as schreier
import carry_bank_v1 as bank
import currents_v1 as lit


class ToyQ:
    def value(self,w):
        return w.count(1)%2


class ToyFiber:
    def __init__(self,m):
        self.rows=[tuple(w for w in product(range(3),repeat=k) if not ToyQ().value(w))
                   for k in range(m+1)]
    def counts(self,target):
        assert not target
        return tuple(map(len,self.rows))
    def unrank(self,target,k,r):
        assert not target
        return self.rows[k][r]


class ToyTokens:
    n=1
    spacing=1
    large_length=4
    short_length=2
    menu=((0,0),)
    def large(self,z):
        return (2,0,z,2)
    def read_large(self,w):
        return w[2] if len(w)==4 and w[2] in (0,1) and self.large(w[2])==w else None


def reduced(w):
    res=[]
    for a in w:
        if res and res[-1]==a:
            res.pop()
        else:
            res.append(a)
    return tuple(res)


def actual_core_accept(table,w):
    v=0
    for a in reduced(w):
        v=table[v][a]
        if v is None:
            return False
    return v==0


def run():
    q=ToyQ()
    output={}
    for m in (4,6,8):
        dom=marked.Domain(q,ToyFiber(m),ToyTokens(),m,small_cap=1)
        hist=Counter(dom.draw(r) for r in range(dom.total))
        expected={w:dom.multiplicity(w) for w in product(range(3),repeat=m)}
        assert all(hist[w]==count for w,count in expected.items())
        assert all(not q.value(w) for w in hist)
        assert max(hist.values())<=dom.bound()
        output[f"owner_m{m}"]={"distinct_words":len(hist),"representations":dom.total,
                              "maximum_multiplicity":max(hist.values())}
    for m in (0,2,4,6,8):
        graph=schreier.folded_core(3,((0,1,0,1),(1,2,2,1),(0,1,1,0)))
        ch=schreier.Chart(graph,m)
        expected=tuple(w for w in product(range(3),repeat=m) if actual_core_accept(graph,w))
        assert all(ch.accepts(w)==actual_core_accept(graph,w) for w in product(range(3),repeat=m))
        assert tuple(ch.unrank(i) for i in range(ch.count))==expected
        output[f"core_m{m}"]={"vertices":len(graph),"accepted":ch.count}
    tokens=marked.NativeTokens(15,4)
    assert all(tokens.read_large(tokens.large(z))==z for z in range(16))
    menu=marked.short_menu()
    R=menu[lit.ID[3,0,1,"I"]]*2
    assert len(reduced(R))==10 and all(lit.SYMBOLS[a][0]==3 for a in R)
    for x,y in ((0,1),(7,13),(6,15)):
        wx,wy=bank.bank(2,x),bank.bank(2,y)
        cx,cy=schreier.conjugates(2,x),schreier.conjugates(2,y)
        split=reduced(wx)+R+reduced(wx[::-1]+wy)+R[::-1]+reduced(wy)[::-1]
        assert reduced(cx+cy[::-1])==split and reduced(wx[::-1]+wy)
    output["native"]={"bank_rank":4,"decoded":16,"conjugate_pairs":3,"marker_length":10}
    return output


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
