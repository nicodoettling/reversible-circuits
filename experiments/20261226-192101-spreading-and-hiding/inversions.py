"""Orbit, simultaneous-swap and rank checks for inversions.tex."""
from colors import gate,support,emit
from collections import Counter
import itertools as it
import math

catalogue={}
for i,x in enumerate("ABC"):
    catalogue[x]=gate(5*i+1,5*i+2,5*i)
    catalogue[x.lower()]=gate(5*i+3,5*i+4,5*i)
for i,x in enumerate("pqrst"):
    catalogue[x]=gate(15+3*i,16+3*i,17+3*i)
pairs="ABC"

def swap(x,idx):
    y=list(x)
    a,b=idx
    y[a],y[b]=y[b],y[a]
    return "".join(y)

def inspect(trace,schedule):
    word=trace[0]
    found={}
    for p in pairs:
        if p not in word or p.lower() not in word:continue
        wires=support((catalogue[p],catalogue[p.lower()]))
        assert all(not wires.intersection(catalogue[x]) for x in word if x.upper()!=p)
        positions=[]
        for j,i in enumerate(schedule):
            current=trace[j]
            a,b=sorted((current.index(p),current.index(p.lower())))
            positions.append((a,b))
            other=[catalogue[x] for x in current[i:i+4] if x.upper()!=p]
            if len(other)==4:continue
            if wires&support(other):break
            if len(other)==2:
                found[p]=tuple(positions)
                break
            if len(support(other))<8:break
            if sorted(current[i:i+4])!=sorted(trace[j+1][i:i+4]):break
    return found

def change(trace,paths,selection):
    changed=list(trace)
    for p in selection:
        for j,idx in enumerate(paths[p]):
            changed[j]=swap(changed[j],idx)
    return tuple(changed)

def projected(x):
    letters=[catalogue[c] for c in x]
    targets=tuple(g[2] for g in letters)
    controls=tuple(tuple(g for g in letters if i in g[:2]) for i in range(30))
    counted=tuple(sorted(letters))
    bits=[]
    # Surround each word with repeated types as well.
    for p in pairs:
        sub=[c for c in p+p.lower()+x+p+p.lower() if c.upper()==p]
        bits.append(sum(c>d for c,d in it.combinations(sub,2))%2)
    return (targets,controls,counted),bits

def check(trace,schedule,seen):
    paths=inspect(trace,schedule)
    if not paths:
        seen["no_success"]+=1
        return
    seen["success_"+str(len(paths))]+=1
    if len(paths)<sum(c in trace[0] for c in pairs):seen["mixed"]+=1
    summary,bits=projected(trace[0])
    representatives=set()
    for nn in range(len(paths)+1):
        for chosen in it.combinations(paths,nn):
            z=change(trace,paths,chosen)
            assert inspect(z,schedule)==paths
            assert change(z,paths,chosen[::-1])==trace
            assert z[-1]==trace[-1]
            for j,i in enumerate(schedule):
                # Here all letters commute. The ordered windows must use the same
                # multiset. If the old multiset changed between traces, there
                # was a single-tag encounter. Its fiber size remains 4!.
                u,v=z[j],z[j+1]
                assert u[:i]==v[:i] and u[i+4:]==v[i+4:]
                assert sorted(u[i:i+4])==sorted(v[i:i+4])
                if sorted(trace[j][i:i+4])!=sorted(u[i:i+4]):
                    for s in (trace[j],u):
                        assert len(support([catalogue[a] for a in s[i:i+4]]))>=11
            s,b=projected(z[0])
            assert s==summary
            assert b==[v^(p in chosen) for p,v in zip(pairs,bits)]
            representatives.add(z[0])
            seen["transforms"]+=1
    assert len(representatives)==2**len(paths)

def orbit_test():
    seen=Counter()
    for x in ("ABpqabrs","ABpqarbs","ABCpabcq","ABapbCqc","ABCpqa bc".replace(" ","")):
        for schedule in ((0,2,4),(1,3,2),(4,1,3)):
            # Full first and second permutations, several last ones.
            i,j,k=schedule
            for a in it.permutations(x[i:i+4]):
                y=x[:i]+"".join(a)+x[i+4:]
                for b in it.permutations(y[j:j+4]):
                    u=y[:j]+"".join(b)+y[j+4:]
                    for c in (u[k:k+4],u[k:k+4][::-1]):
                        v=u[:k]+c+u[k+4:]
                        check((x,y,u,v),schedule,seen)
    assert seen["mixed"] and seen["success_2"]
    emit(check="simultaneous target exchanges",**seen)

def code_test():
    # A small concatenated binary code over GF(4), 4 evaluation points.
    def product(x,y):
        v=x*(y&1)^((x<<1)*(y>>1))
        return v^7 if v>=4 else v
    def inner(x):
        return (x&1,(x>>1)&1,(x&1)^(x>>1))
    rows=[]
    for i in (1,2,4,8):
        rows.append(tuple(a for x in range(4) for a in inner((i&3)^product(x,i>>2))))
    comb=[tuple(sum(rows[i][j] for i in range(4) if (s>>i)&1)%2 for j in range(12))
          for s in range(1,16)]
    d=min(sum(x) for x in comb)
    assert d==6
    m=0
    for a in range(d):
        for missing in it.combinations(range(12),a):
            assert all(any(v and j not in missing for j,v in enumerate(x)) for x in comb)
            m+=1
    assert m==sum(math.comb(12,a) for a in range(d))
    emit(check="small concatenated evaluation code",columns=12,rows=4,distance=d,masked_sets=m)

if __name__=="__main__":
    orbit_test()
    code_test()
