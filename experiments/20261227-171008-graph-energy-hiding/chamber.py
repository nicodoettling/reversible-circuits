"""Cross the guard, then compare the window sum to its block decomposition.
Lists are chronological, in the convention of response.pdf.
"""
from count import newlayout,letter,graph_orders,options,emit,check_unique
from itertools import permutations
from collections import defaultdict, Counter
from fractions import Fraction as Q
import sys
CASES=[
    ([(0,1),(0,2)],(1,2)),
    ([(0,1),(2,3)],(0,2)),
    ([(0,1),(1,2),(2,3)],(0,3)),
    ([(0,1),(1,2),(2,3)],(0,2)),
    ([(0,1),(0,2),(0,3)],(1,2)),
    ([(0,1),(1,2),(0,2),(2,3)],(0,3)),
    ([(0,1),(0,2),(0,3),(1,3),(2,3)],(1,2)),
    ([(0,1),(1,2),(2,3),(3,4)],(0,4)),
    ([(0,1),(0,2),(0,3),(0,4)],(1,2)),
    ([(0,1),(0,2),(0,3),(3,4)],(1,4))
]

def build(which,N):
    E,e=CASES[which]
    v=1+max(sum(E,()))
    assert N>=8
    f=newlayout()
    X=[letter(f(),f(),f()) for _ in range(v)]
    z=f()
    letters=tuple(X+[letter(z,X[i][0],X[j][0]) for i,j in E])
    token=letter(f(),X[e[0]][0],X[e[1]][0])
    guard=letter(f(),z,f())
    check_unique(letters+(token,guard))
    aux=[guard]
    t=[f() for _ in range(16)]
    inp=[f() for _ in range(16)]
    for i in range(N+5):
        aux.append(letter(t[i%16],aux[-1][0],token[0] if i==N-1 else inp[i%16]))
    chain=tuple(aux)
    core=list(graph_orders(letters))
    cap=list(graph_orders(letters+(token,)))
    words=[u+chain for u in cap]
    for j in range(1,N+1):
        words.extend(u+chain[:j]+(token,)+chain[j:] for u in core)
    return letters,core,cap,words

def classes(words,width,starts,brute=False):
    for i in starts:
        groups=defaultdict(list)
        for k,w in enumerate(words):
            groups[w[:i]+w[i+4:]].append(k)
        for g in groups.values():
            if brute:
                true={words[k][i:i+4] for k in g}
                for p in true:
                    assert true==set(options(p))
            if len(g)>1:yield g

def groupgen(which,N,verify=False):
    p,U,C,W=build(which,N)
    l,L,h=len(p),len(U),len(C)
    full=list(classes(W,len(W[0]),range(len(W[0])-3),verify)) if verify else []
    # Graph-only generator, and cap with the first three slots after the guard.
    small=list(classes(U,l,range(l)))
    end=list(classes(W[:h+3*L],l+4,range(l+1)))
    if verify:
        lifted=end[:]
        for j in range(3,N):
            lifted.extend([[h+j*L+i for i in g] for g in small])
        for a in range(N-1):
            for i in range(L):
                lifted.append([h+i+j*L for j in range(a,min(N,a+4))])
        assert Counter(map(tuple,lifted))==Counter(map(tuple,full))
        # Count linear extensions independently by the recurrence on ideals.
        def number(E):
            v=max(sum(E,()))+1
            prev=[0]*v+[(1<<i)+(1<<j) for i,j in E]
            counts=Counter({0:1})
            for s in range((1<<len(prev))-1):
                for i,m in enumerate(prev):
                    if not s>>i&1 and s&m==m:counts[s+(1<<i)]+=counts[s]
            return counts[(1<<len(prev))-1]
        e,g=CASES[which]
        assert number(e)==L and number(e+[g])==h
        emit(case=which,graph=e,extra=g,N=N,L=L,cap=h,ratio=str(Q(h,L)),
             states=len(W),slots=len(W[0]),tested_windows=(len(W[0])-3)*len(W),
             direct_nontrivial=len(full),block_nontrivial=len(lifted),
             local_orders=options.cache_info().currsize,largest=max(map(len,full)))
    return h,L,small,end,full

def write_case(case,verify):
    h,L,small,end,_=groupgen(case,21 if case==0 else 9,verify)
    with open(f"/tmp/srday/chamber-{case}.dat","w") as f:
        print(case,h,L,file=f)
        for q in (small,end):
            print(len(q),file=f)
            for g in q:print(len(g),*g,file=f)

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="extended":
        for case in range(6,len(CASES)):write_case(case,True)
    else:
        for case in range(6):write_case(case,True)
