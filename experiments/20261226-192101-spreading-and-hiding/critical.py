"""Projection, selector and interpolation checks for the exact-time reductions."""
from colors import gate,emit,support,table
from collections import Counter,defaultdict
from fractions import Fraction as Q
import functools
import itertools as it
import math
from erasure import linear,eye,product,projects

letters=(gate(0,1,2),gate(0,2,1),gate(3,4,5),gate(6,7,8),gate(3,4,2))
all_names=tuple(range(9))
def commute(i,j):
    a,b,t=letters[i]
    c,d,r=letters[j]
    return t not in (c,d) and r not in (a,b)
def disjoint(i,j):
    return not set(letters[i])&set(letters[j])

def isolate(w):
    count=Counter(w)
    return tuple(i for i,j in count.items() if j==2 and all(disjoint(i,m) for m in count if m!=i))

@functools.cache
def extensions(w):
    todo=[w]
    seen={w}
    while todo:
        t=todo.pop()
        for i in range(len(t)-1):
            if commute(t[i],t[i+1]):
                u=t[:i]+(t[i+1],t[i])+t[i+2:]
                if u not in seen:
                    todo.append(u)
                    seen.add(u)
    return seen

def deletion(w):
    b=isolate(w)
    residual=tuple(i for i in w if i not in b)
    return (len(b),min(extensions(residual)))

@functools.cache
def labels(rest,count):
    choices=[i for i in range(len(letters)) if all(disjoint(i,g) for g in rest)]
    return [t for t in it.permutations(choices,count) if all(disjoint(i,j) for i,j in it.combinations(t,2))]

def test_records():
    f=defaultdict(set)
    checked=Counter()
    for w in it.product(range(len(letters)),repeat=6):
        key=deletion(w)
        f[key].add(w)
    for (r,rest),words in f.items():
        obs=table(tuple(letters[i] for i in rest),all_names)
        assert all(obs==table(tuple(letters[i] for i in w),all_names) for w in words)
        assert not isolate(rest)
        possible=labels(rest,r)
        orders=math.factorial(6)//math.factorial(len(rest))//2**r
        assert len(words)*math.factorial(r)==orders*len(extensions(rest))*len(possible)
        checked["r"+str(r)+"_records"]+=1
        checked["words"]+=len(words)
        if r==0:continue
        for word in words:
            for i in isolate(word):
                p=word.index(i)
                q=word.index(i,p+1)
                u=word
                for a in range(p,q-1):
                    assert disjoint(u[a],u[a+1])
                    u=u[:a]+(u[a+1],u[a])+u[a+2:]
                assert u[q-1:q+1]==(i,i)
                for j, in labels(u[:q-1]+u[q+1:],1):
                    after=u[:q-1]+(j,j)+u[q+1:]
                    result=after[:p]+(j,)+after[p:q-1]+after[q:]
                    assert result==tuple(j if g==i else g for g in word)
                    assert result in words
                    checked["routes"]+=1
    emit(check="all length-six words on five positive gates, nine wires",**checked)

def interp(nodes,x):
    return [math.prod(Q(x-b,a-b) for b in nodes if b!=a) for a in nodes]

def test_times():
    checks=0
    for q in range(2,20):
        for h in (1,2,6,9,47,711):
            step=math.ceil(Q(h,q))
            nodes=[step*i for i in range(q)]
            w=interp(nodes,-h)
            assert sum(map(abs,w))<12**q
            for k in range(q):
                assert sum(a*t**k for a,t in zip(w,nodes))==(-h)**k
                checks+=1
        for l in (2,7):
            for j in range(l):
                nodes=[j+1024*l*q*i*i for i in range(q)]
                w=interp(nodes,0)
                assert sum(map(abs,w))<=1+Q(1,16*q)
                assert sum(map(abs,w[1:]))<=Q(1,32*q)
                for k in range(q):
                    assert sum(a*t**k for a,t in zip(w,nodes))==int(k==0)
                    checks+=1
    emit(check="earlier clocks and short signed delays",identities=checks)

def selector():
    count=0
    for n in range(5,9):
        def index(seq):
            use=list(range(n))
            x=0
            for i in seq:
                x=x*len(use)+use.index(i)
                use.remove(i)
            return x
        for K in (3,12,17):
            occ=Counter(index(p[:4])%K for p in it.permutations(range(n)))
            assert min(occ.values())>=1
            assert max(occ.values())-min(occ.values())<=math.factorial(n-4)
            assert sum(occ.values())==math.factorial(n)
            count+=1
    emit(check="renaming selector",n=[5,6,7,8],block_pairs=[3,12,17],checks=count)

def ordered_transfer():
    I=eye(4)
    A=projects([[0,1],[2,3]])
    D=linear((1,I),(-1,A))
    R=linear((Q(1,2),I),(Q(1,4),A),(Q(1,4),projects([[0],[1,2],[3]])))
    assert product(A,R)!=product(R,A)
    powers=[I]
    for _ in range(16):powers.append(product(powers[-1],R))
    # Shorten the spacing only for this exact algebra check.
    time=8
    for shift in range(5):
        S=linear(*[(a,powers[t]) for a,t in zip(interp([shift,shift+1,shift+4],0),[shift,shift+1,shift+4])])
        H=D
        shadow=D
        for i in range(time):
            forward=product(S,H)
            term=product(A,forward)
            H=product(D,forward)
            shadow=linear((1,product(S,shadow)),(-1,term))
            assert H==shadow
            assert product(A,H)==linear((0,I))
    emit(check="decomposition of the centered scores",tests=5*time)

if __name__=="__main__":
    test_records()
    test_times()
    selector()
    ordered_transfer()
