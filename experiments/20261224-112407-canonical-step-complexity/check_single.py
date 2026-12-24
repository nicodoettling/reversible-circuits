"""Finite exact audits of the one-query comparison construction."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb, factorial, prod
from functools import lru_cache
from check_step import emit, extensions
from check_majority import ratio, word_pairs, wire_poset


def count(pairs):
    return extensions(word_pairs(pairs))


def convolve(p,q):
    c=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            c[i+j]+=x*y
    return c


def linears(factors):
    out=[Q(1)]
    for f in factors:
        out=convolve(out,f)
    return out


def graph_test(v,edges,grid=False):
    deg=[sum(i in a for a in edges) for i in range(v)]
    d=max(1,max(deg))
    sets=edges+[(i,) for i,c in enumerate(deg) for _ in range(d-c)]
    q=len(sets)
    B=v*d
    D=v*(B+1)
    orders=[]
    for z in permutations(range(v)):
        orders.append([sum(bool(set(e)&set(z[:i])) for e in sets) for i in range(1,v+1)])
    F={}
    if grid:
        # Count using a recursion on original vertices and predecessor chains.
        for s,t in product(range(D+1),repeat=2):
            @lru_cache(None)
            def dfs(mask,remaining,u):
                if not mask and not any(remaining) and not u:
                    return 1
                ans=0
                if u:
                    ans=dfs(mask,remaining,u-1)
                for i,c in enumerate(remaining):
                    if c:
                        ans+=dfs(mask,remaining[:i]+(c-1,)+remaining[i+1:],u)
                if not u:
                    for i in range(v):
                        if (mask>>i)&1 and all(not left or i not in e for left,e in zip(remaining,sets)):
                            ans+=dfs(mask^(1<<i),remaining,0)
                return ans
            c=dfs((1<<v)-1,(s,)*q,t)
            y=Q(factorial(s)**q*factorial(t)*c,factorial(v+s*q+t))
            assert y==sum(Q(1,prod(i+b*s+t for i,b in enumerate(order,1))) for order in orders)
            F[s,t]=y*prod(i+b*s+t for i in range(1,v+1) for b in range(B+1))
    outputs=[]
    for k in range(1,v+1):
        wanted=sum(all(not (set(e)<=set(z)) for e in edges) for z in combinations(range(v),k))
        den=linears((i-k,b-d*k) for i in range(1,v+1) for b in range(B+1) if (i,b)!=(k,k*d))
        assert not any(den[:B]) and den[B]
        g=[linears((i-k,b-d*k) for i in range(1,v+1) for b in range(B+1) if b!=order[i-1])
           for order in orders]
        num=sum(w[B] for w in g)
        if grid:
            # Lagrange basis in s and t with the latter restricted to the line.
            def L(a,x,y):
                return linears((Q(x-i,a-i),Q(y,a-i)) for i in range(D+1) if i!=a)
            terms=[(L(s,0,1),L(s,-k,-d*k)) for s in range(D+1)]
            via_grid=sum(w*convolve(terms[s][0],terms[t][1])[B] for (s,t),w in F.items())
            assert num==via_grid
        ans=Q(num,den[B])/(k*(-1)**(k-1))
        assert ans==wanted
        outputs.append(int(ans))
    emit("independent sets by pole",v=v,edges=edges,grid_counts=len(F),sizes=outputs)


def min_order(pairs):
    partial=wire_poset(word_pairs(pairs))
    return len([g for g,S in partial.items() if not S])


def assert_exposed(P):
    pairs,a,b=P
    z,g=[max(i for i,e in enumerate(pairs) if u in e) for u in (a,b)]
    w=word_pairs(pairs)
    pred=wire_poset(w)
    assert z!=g and len(pred[w[g]])==len(w)-2 and w[z] not in pred[w[g]]
    assert not any(w[z] in pred[k] for k in w)
    return ratio(P)


def factors(U):
    u=U[0]
    a=u[0]
    b=200
    G=[(h,b) for h in sorted(set(sum(U,()))-{a})]
    l=len(U)
    E00=count(G+list(U))
    leading=[]
    base=1
    nf=0
    for j in range(l+1):
        B=[(a,300+i) for i in range(j)]
        current=G+B+list(U)
        if j:
            extra=(b,B[1][1] if j>1 else 600)
            P=(current[::-1]+[extra],B[0][1],b)
            assert min_order(P[0])<=2
            base*=assert_exposed(P)-1
            nf+=1
        Y=base
        ylist=[Y]
        assert Y==Q(count(current),E00)
        for t in range(1,l+j+1):
            C=[(b,400+i) for i in range(t)]
            E=(U[-1][0],C[-2][1] if t>1 else 600)
            P=(current+C+[E],C[-1][1],U[-1][0])
            assert min_order(P[0])<=2
            Y*=assert_exposed(P)-1
            nf+=1
            assert Y==Q(count(current+C),E00)
            ylist.append(Y)
        ans=sum((-1)**(l+j-i)*comb(l+j,i)*y for i,y in enumerate(ylist))
        assert ans==Q(count(B+list(U)),E00)
        leading.append(ans)
    r=sum((-1)**j*comb(l+1,j+1)*v for j,v in enumerate(leading))/leading[0]
    assert r==Q(count(list(U)[1:]),count(list(U)))
    return r,nf


def ratios():
    for U in [[(0,1)],[(0,1),(2,3),(1,3)],[(0,4),(1,5),(2,3),(1,2),(4,1)],
              [(2,3),(0,1),(4,5),(1,3),(1,5)]]:
        a=1
        rows=0
        for i in range(len(U)):
            r,m=factors(tuple(U[i:]))
            a/=r
            rows+=m
        assert a==count(U)
        emit("exposed formula",items=len(U),elements=U,queries=rows,count=int(a))


def F(p,x,y):
    b=Q(p,2*(2*p-1))
    return (10*x*y+20*(x+y)+192*b)/(2*x*y+Q(7,2)*(x+y)+30*b)


def join():
    def side(b,p,k):
        return [(b,10+b*30+i) for i in range(p-1)]+[(b+1,10+b*30+k-1 if k else 100+b)]
    suffix=[(0,2),(0,6),(0,2),(0,1),(2,3),(1,3),(6,7)]
    checks=0
    for p in (2,3,4,5):
        for i,j in product(range(p),repeat=2):
            P=side(0,p,i)
            Q0=side(2,p,j)
            x=assert_exposed((P,1,0))
            y=assert_exposed((Q0,3,2))
            r=assert_exposed((P+Q0+suffix,7,1))
            assert r==F(p,x,y)
            checks+=1
    emit("junction",p_range=[2,5],pairs=checks)


def dF(p,a):
    b=Q(p,2*(2*p-1))
    D=2*a*a+7*a+30*b
    z=-(5*a*a+84*b*a+72*b)/D**2
    mix=((168*b-35)*a*a-12*b*a+504*b-2520*b*b)/D**3
    return z,mix,(2*F(p,a,a)-10)/D


def one_level(p,s,values):
    a=Q(5)
    L=2**24
    q=2*p+7+L
    r=2*q+7
    a1=F(p,a,a)
    a2=F(q,a1+L,a1+L)
    dxy,h,t=dF(p,a)
    dG,_,gdiff=dF(q,a1+L)
    coeff=dF(r,a2)[0]*(dG*h+gdiff*dxy**2)
    assert coeff>Q(1,1<<90)
    eps=Q(1,2**s)
    def pair(x,y):
        A,B=a+x*eps,a-x*eps
        C,D=a+y*eps,a-y*eps
        return (F(q,L+F(p,A,C),L+F(p,B,D)),F(q,L+F(p,A,D),L+F(p,B,C)))
    x,y,z,w=values
    plus,minus=pair(x,y)
    otherp,otherm=pair(z,w)
    got=(F(r,plus,otherp)-F(r,minus,otherm))/(coeff*(2*eps)**2)
    want=x*y+z*w
    assert abs(got-want)<eps
    return int(bool(want))


def arithmetic():
    for s in (40,80,150):
        cases=[one_level(p,s,v) for p in (1000,10**20) for v in
               [(1,2,3,4),(3,-5,1,15),(4,-2,1,-1),(0,5,0,7),(1,3,-7,4)]]
        emit("rational arithmetic",precision_bits=s,examples=len(cases),nonzero=sum(cases))
    f=lambda t:4+Q(1,t+1)
    for j in (2,12,100):
        def power(t):
            for _ in range(j):
                t=f(t)
            return t
        c=1
        for _ in range(j-1):
            c=1+Q(1,4+c)
        a=power(4)
        scale=power(5)-a
        assert Q(1,2**(6*j))<=scale<=Q(1,2**(4*j))
        for t in (1,4,Q(7,3),400):
            u=(power(t)-a)/scale
            assert u==Q((t-4)*(5+c),t+c)
            assert (4*(5+c)+c*u)/(5+c-u)==t
        emit("leaf encoding",steps=j,counts=4)


if __name__=="__main__":
    graph_test(2,[(0,1)],grid=True)
    graph_test(3,[(0,1)],grid=True)
    graph_test(3,[(0,1),(1,2)])
    graph_test(4,[(0,1),(1,2),(2,3),(3,0)])
    graph_test(4,[(0,1),(2,3),(0,2),(0,3),(1,3)])
    graph_test(3,[])
    ratios()
    join()
    arithmetic()
