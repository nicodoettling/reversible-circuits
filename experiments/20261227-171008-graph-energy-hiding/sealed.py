"""Independent four-slot check. The two-plus-two enumerator has no small-rank restriction."""
from sparse import *
from extras import total, mult
import sys
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island as q

def groups(w):
    sets=[]
    for z in w:
        c=set(z)
        touch=[a for a in sets if c&a]
        for a in touch:
            c.update(a)
            sets.remove(a)
        sets.append(c)
    return tuple(sorted((tuple(sorted(s)),sum(x[0] in s for x in w)) for s in sets))

def four():
    # If two words differ in lengths of the connected factors, the
    # sets of names or the incidences on a factor, retain an example.
    for n in range(7,13):
        k=12-n
        c=Counter()
        for w in words(4,k):
            c['all']+=1
            c['all_mass']+=mult(w)
            if reducible(w):continue
            c['reduced']+=1
            p=forms(w,n)
            edges=[(t,)+a for t,a in p]
            assert {j for x in edges for j in x}==set(range(n))
            assert [v for v,l in groups(w)]==[v for v,l in groups(edges)]
            g0=groups(w)
            assert all(len(s)!=4 or h in (2,3) for s,h in g0)
            minimal=sum((1 if len(s)==3 and l==1 else 2 if len(s)==4 else l) for s,l in g0)
            if minimal<4:
                assert minimal==3 and sum(len(s)==4 for s,h in g0)==1
                c['three_on_four']+=1
        assert c['all_mass']==total(4,n)
        emit(n=n,summary=dict(c))

def independent():
    rows=[r["disconnected"] for r in map(json.loads,open("extras.jsonl")) if 'disconnected' in r]
    assert len(rows)==2
    checks=plates=0
    for words0 in rows:
        L,V=(tuple(map(tuple,x)) for x in words0)
        assert q.truth(L,9)==q.truth(V,9) and trace(L)!=trace(V)
        assert q.essential(q.truth(L,9))==tuple(range(9))
        for w in (L,V):
            U=sorted({b for b in permutations(w) if trace(b)==w})
            assert len(U)==2
            for z in U:
                for a in (z[:4],z[1:]):
                    live,subs=q.forms(a)
                    assert len(live)==len(q.wires(a))
                    lifted={q.relabel(b,dict(enumerate(live))) for b,k in subs if k==0}
                    assert len(lifted)==len(subs)
                    assert lifted=={y for y in permutations(a) if trace(a)==trace(y)}
                    checks+=1
                    plates+=len(subs)
            emit(word=w,commuting_orders=len(U),windows=2*len(U))
    emit(classes=len(rows),window_checks=checks,substitutions=plates,extra_names=0)

if __name__=="__main__":
    four()
    independent()
