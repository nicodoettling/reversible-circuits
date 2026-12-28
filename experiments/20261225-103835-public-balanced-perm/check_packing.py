"""Exact tests of the cover, reversible rank coding and stopped deck counts."""
from collections import Counter
from itertools import product, permutations, combinations
from functools import lru_cache
import json


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def exchange():
    # All pairs of covering sets in a six-state universe with room for
    # at most three list entries. The first three points are safe.
    X=range(6)
    sets=[S for k in range(4) for S in combinations(X,k)]
    count=overlap=0
    for A,B in product(sets,repeat=2):
        all_entries=A+B
        if len(all_entries)>3:continue
        for err in sets:
            if not set(err).issubset(set(all_entries)-set(range(3))):continue
            def swap(x):
                if x in err:return all_entries.index(x)
                if x<len(all_entries):
                    v=all_entries[x]
                    if v in err and all_entries.index(v)==x:return v
                return x
            assert all(swap(swap(x))==x for x in X)
            assert all(swap(x) not in err for x in range(len(all_entries),6))
            count+=1
            overlap+=bool(set(A)&set(B))
    row('overlapping_cover',cases=count,overlapping=overlap)


def rank():
    # For ordinary cycles of every small size and a class of 24 positional
    # orders, test raw-code bijectivity and every fixed-code virtual update.
    orders=list(permutations(range(4)))
    pos=[[orders.index(tuple(x[j] for j in p)) for p in orders] for x in orders]
    for g in (1,2,3,7,9,24,31):
        for B in (32,49):
            L=B//g*g
            def phys(x,c):
                if c>=L:return x
                return pos[x][c%g] if g==24 else (x+c)%g
            for c in range(B):
                assert set(phys(x,c) for x in range(g))==set(range(g))
            def encode(x,r):
                if r>=L:return r
                residue=pos[x].index(r%g) if g==24 else (r-x)%g
                return g*(r//g)+residue
            for x in range(g):
                assert len(set(encode(x,r) for r in range(B)))==B
                for r in range(L):
                    assert phys(x,encode(x,r))==r%g
            # A tape with two updates may encounter a partial block early.
            for x in range(g):
                tape=set()
                for a,b in product(range(B),repeat=2):
                    codes=(encode(x,a),encode(a%g,b))
                    tape.add(codes)
                    v=phys(phys(x,codes[0]),codes[1])
                    if a<L and b<L:assert v==b%g
                assert len(tape)==B**2
            row('virtual_and_actual',size=g,ranks=B,complete=L)


def dp():
    orders=list(permutations(range(4)))
    for M,cap,k in ((9,5,2),(11,6,2),(12,4,2),(13,3,3)):
        w=M-3
        i,j=3,4
        # Toy fields use few residue values while retaining all locations.
        locations=w+1
        codes=3
        alphabet=list(product(range(2),range(locations),range(codes)))
        coarse=Counter((h,ll%w,r%24) for h,ll,r in alphabet)
        @lru_cache(None)
        def step(p,q,h,l,r):
            if p<0 or h:return p,q,0
            c=(l<=p<l+4)+(l<=q<l+4)
            if c==2:return -1,-1,1
            def move(a):
                return l+orders[r].index(a-l) if l<=a<l+4 else a
            u,v=move(p),move(q)
            if v-u>=cap or u<3 or v>M-4:return -2,-2,c
            return u,v,c
        @lru_cache(None)
        def count(t,p,q):
            if t==k:return int(p!=-1),0
            failures=touches=0
            for a,mult in coarse.items():
                u,v,h=step(p,q,*a)
                f,n=count(t+1,u,v)
                failures+=mult*f
                touches+=mult*(n+h*len(alphabet)**(k-1-t))
            return failures,touches
        @lru_cache(None)
        def move_raw(p,q,a):
            return step(p,q,a[0],a[1]%w,a[2]%24)
        def unrank(idx):
            p,q=i,j
            out=[]
            for t in range(k):
                for a in alphabet:
                    u,v,h=move_raw(p,q,a)
                    f=count(t+1,u,v)[0]
                    if idx<f:
                        out.append(a);p,q=u,v
                        break
                    idx-=f
            assert len(out)==k and idx==0
            return tuple(out)
        f=n=0
        for sched in product(alphabet,repeat=k):
            p,q=i,j
            for a in sched:
                p,q,h=move_raw(p,q,a)
                n+=h
            if p!=-1:
                if f%19==0 or k==2:assert unrank(f)==sched
                f+=1
        assert (f,n)==count(0,i,j)
        row('stopped_count',M=M,cap=cap,k=k,schedules=len(alphabet)**k,fail=f,touches=n)


exchange()
rank()
dp()

