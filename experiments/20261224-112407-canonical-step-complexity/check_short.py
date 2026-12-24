"""Short-lag diagnostics, exact rational calculations only."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, permutations
from check_step import emit, extensions
from check_majority import wire_poset


def records(word):
    return tuple(tuple(g for g in word if w in g) for w in sorted(set(sum(word,()))))


def lists(word):
    P=wire_poset(word)
    def visit(w,S):
        if not S:
            yield w
        for g in S:
            if not (P[g]&S):
                yield from visit(w+(g,),S-{g})
    return visit((),set(word))


def exact_cases(p,i,j):
    def side(b,k,base):
        z=[(b,base+i,base+10+i) for i in range(p-1)]
        return tuple(z+[(b+1,base+k-1 if k else base+9,base+19)])
    P=side(0,i,10)
    R=side(2,j,40)
    X,Y=[Q(extensions(v),extensions(v[:-1])) for v in (P,R)]
    b=Q(p,2*(2*p-1))
    S,A,B,D=(0,2,70),(1,0,71),(3,2,72),(0,2,73)
    U=P+R
    word=U+(S,A,B)
    pref=Counter(w.index(A)<w.index(B) for w in lists(word))
    assert Q(pref[True],sum(pref.values()))-Q(1,2)==(X-Y)/(4*(2*X*Y+Q(3,2)*(X+Y)+6*b))
    result=records(U+(A,B,D,S))
    def reachable(z):
        count=total=0
        for w in lists(z):
            total+=1
            for j in range(len(w)-3):
                # Include every position capable of reversing S and the last of A,B.
                if S not in w[j:j+4] or w[-1] not in w[j:j+4]:
                    continue
                count+=sum(records(w[:j]+u+w[j+4:])==result for u in permutations(w[j:j+4]))
        assert total==extensions(z)
        return count,total
    aa=reachable(U+(S,A,D,B))
    bb=reachable(U+(S,B,D,A))
    assert aa[0]==bb[0]>0
    obs=Q(*aa)/(Q(*aa)+Q(*bb))-Q(1,2)
    assert obs==(Y-X)/(2*(2*X*Y+2*(X+Y)+8*b))
    return (len(U),sum(pref.values()),aa[1],bb[1],aa[0])


# Three positive commuting Toffolis. This finite check restricts the allowed
# alphabet to test repeated occurrences, changed wire contacts and starts.
ALPH=((0,1,4),(2,3,5),(0,2,6))


def evs(w):
    count=Counter()
    for i in w:
        yield (i,count[i])
        count[i]+=1


@lru_cache(None)
def coded(w):
    seq=tuple(evs(w))
    wires=tuple(tuple(g for g in seq if i in ALPH[g[0]]) for i in range(7))
    return seq,wires


def contract(start,end,touched):
    # The pairs are (initial touched events, final touched events),
    # from left to right with each component contracted to one vertex.
    A={}
    C={}
    m=len(touched)
    for i,(X,Y) in enumerate(touched):
        for j,(x,y) in enumerate(zip(X,Y)):
            A[x]=(i,j)
            C[y]=(i,j)
    for k in range(3):
        L=[e for e in start[4+k] if e not in A]
        R=[e for e in end[4+k] if e not in C]
        assert len(L)==len(R)
        for x,y in zip(L,R):
            A[x]=C[y]=(m,0)
            m+=1
    prev=[(1<<(i-1)) if 0<i<len(touched) else 0 for i in range(m)]
    for rel,table in ((start,A),(end,C)):
        for w in rel:
            for a,b in zip(w,w[1:]):
                i,pi=table[a]
                j,pj=table[b]
                if i==j:
                    assert pi<pj
                else:
                    prev[j]|=1<<i
    @lru_cache(None)
    def solve(s):
        if not s:
            return 1
        return sum(solve(s^(1<<i)) for i in range(m) if (s>>i)&1 and not s&prev[i])
    return solve((1<<m)-1)


def histories(word,lag):
    def parity(z):
        return tuple(z.count(i)%2 for i in range(3))
    fibers=defaultdict(list)
    for z in product(range(3),repeat=4):
        fibers[parity(z)].append(z)
    init=coded(word)[1]
    roots=sorted({w for w in permutations(word) if coded(w)[1]==init})
    starts=len(word)-3
    # Group all full histories by the proposed position-free decomposition.
    data=Counter()
    weight={}
    direct=Counter()
    def visit(x,y,steps,prob):
        if len(steps)<lag:
            visit(x,y,steps+((None,None),),prob/2)
            for i in range(starts):
                zlist=fibers[parity(y[i:i+4])]
                for z in zlist:
                    visit(x,y[:i]+z+y[i+4:],steps+((i,z),),prob/(2*starts*len(zlist)))
            return
        terms=[]
        for i in sorted(i for i,_ in steps if i is not None):
            if terms and terms[-1][1]>i:
                terms[-1][1]=i+4
            else:
                terms.append([i,i+4])
        init_e,_=coded(x)
        end_e,target=coded(y)
        internal=tuple((init_e[l:r],end_e[l:r]) for l,r in terms)
        tagged=tuple(None if i is None else next((j,i-l,z) for j,(l,r) in enumerate(terms) if l<=i<r)
                      for i,z in steps)
        signature=(target,internal,tagged)
        data[signature]+=1
        if signature in weight:
            assert weight[signature]==prob
        weight[signature]=prob
        direct[target]+=prob
    for root in roots:
        visit(root,root,(),Q(1,len(roots)))
    predicted=Counter()
    multi=0
    contracted={}
    for s,k in data.items():
        target,internal,tagged=s
        key=target,internal
        if key not in contracted:
            contracted[key]=contract(init,target,internal)
        h=contracted[key]
        assert k==h
        if h>1:
            multi+=1
        predicted[target]+=h*weight[s]
    assert predicted==direct and sum(direct.values())==1
    emit("contracted histories",root=word,root_lists=len(roots),lag=lag,histories=sum(data.values()),
         descriptions=len(data),multi=multi,records=len(direct),max_components=max(len(s[1]) for s in data))


def forced():
    checks=0
    for t in (2,3,4):
        options=0
        for w in product(range(5),repeat=t+1):
            if sum(w)==4 and max(w)<4:
                assert sum(n*(n-1)//2 for n in w[:t])<=3
                options+=1
        assert 6*(t-1)+3<6*t-2
        checks+=options
    emit("mixed group obstruction",lags=[2,3,4],patterns=checks)


if __name__=="__main__":
    for p in (2,3):
        results=[exact_cases(p,i,j) for i,j in product(range(p),repeat=2)]
        emit("posterior at one attempt",size=p,examples=len(results),integer_counts=results)
    forced()
    histories((0,1,0,2,1,0,1,2),1)
    histories((0,2,1,2,0,2,1,2),2)
