"""Exact checks for the record chain, local transition, signed delay and ties."""
import itertools
import math
import collections
import functools
import json
from fractions import Fraction as Rat
from erasure import eye,linear,product,mult,projects,matrix,norm

def minus(a,b):
    return linear((1,a),(-1,b))

def moments():
    checks=degs=0
    for m in range(1,21):
        for l in (2,7,128):
            for j in sorted({0,1,l//2,l-1}):
                nodes=[j+64*l*i*i for i in range(m)]
                b=[math.prod((Rat(y,y-x) for y in nodes if y!=x),start=Rat(1)) for x in nodes]
                assert b[0]<Rat(17,16)
                assert sum(map(abs,b[1:]))<=b[0]/16
                for d in range(m):
                    assert sum(t*x**d for x,t in zip(nodes,b))==(d==0)
                    degs+=1
                checks+=1
    print(json.dumps(dict(kind="signed weights",checks=checks,moments=degs)))
    checks=degs=0
    for r in range(1,100):
        m=math.isqrt(r)
        a=[2*(-1)**(j-1)*Rat(math.factorial(m)**2,math.factorial(m-j)*math.factorial(m+j))
           for j in range(1,m+1)]
        assert sum(map(abs,a))<=2*m
        for d in range(m):
            assert sum(x*Rat(math.comb(r-d,j*j),math.comb(r,j*j)) for j,x in enumerate(a,1))==1
            degs+=1
        checks+=1
    print(json.dumps(dict(kind="subset weights",groups=checks,degrees=degs)))
    count=good=bad=0
    for M in range(5,1000,4):
        starts=set(range(1,M-2))
        def cover(phases):
            selected={i for i in starts if i%4 in phases}
            return selected|{M-2-i for i in selected}
        assert cover((1,3))==starts
        good+=1
        if M>5:
            assert cover((1,2))!=starts
            bad+=1
        for i in starts:
            a=set(range(i,i+4))
            assert {M+1-x for x in a}==set(range(M-2-i,M+2-i))
            count+=1
    print(json.dumps(dict(kind="reflections",windows=count,one_three=good,one_two_failed=bad)))

def tensor(a,b):
    return tuple(tuple(x*y for x in r for y in s) for r in a for s in b)

def vec(m):
    return tuple(tuple(x/sum(map(sum,m)) for r in m for x in r) for i in range(1))
def times(v,m):
    return tuple(sum(x*y for x,y in zip(v,col)) for col in zip(*m))
def diff(u,v):
    return tuple(x-y for x,y in zip(u,v))

def delays():
    # One projection leaves a different boundary piece fixed on each side.
    P=projects([[0,1],[2,3]])
    Q=projects([[0],[1,2],[3]])
    H=eye(4)
    K=linear((Rat(1,2),H),(Rat(1,4),P),(Rat(1,4),Q))
    A=tensor(P,Q)
    R=linear((Rat(1,2),tensor(K,H)),(Rat(1,2),tensor(H,K)))
    L=minus(eye(16),A)
    assert mult(A,L)==linear((0,A)) and mult(A,R)!=mult(R,A)
    mu=vec(mult(K,K,K))[0]
    assert times(mu,R)==vec(mult(K,K,K,K))[0]
    nu=times(mu,A)
    # Smaller scale for exact arithmetic. The telescoping identity holds at all scales.
    k,l,spacing=4,3,2
    powers=[eye(16)]
    for _ in range(l+spacing*l*k*k):
        powers.append(product(powers[-1],R))
    terms=[]
    for j in range(l):
        n=[j+spacing*l*i*i for i in range(k)]
        for x in n:
            coeff=math.prod(Rat(y,y-x) for y in n if x!=y)
            terms.append((coeff/l,powers[x]))
    S=linear(*terms)
    assert times(nu,A)==nu
    left=diff(times(diff(mu,nu),mult(S,L)),diff(mu,nu))
    right=diff(times(diff(times(mu,S),mu),L),times(diff(times(nu,S),nu),L))
    assert left==right
    telescope=(0,)*16
    one=diff(times(nu,R),nu)
    for coeff,power in terms:
        t=powers.index(power)
        for j in range(t):
            telescope=tuple(x+coeff*y for x,y in zip(telescope,times(one,powers[j])))
    assert telescope==diff(times(nu,S),nu)
    print(json.dumps(dict(kind="signed delay",coordinates=16,nodes=len(terms),commuting=False)))

def psd(A):
    assert A==tuple(zip(*A))
    a=[list(r) for r in A]
    rank=0
    for i in range(len(a)):
        z=a[i][i]
        assert z>=0
        if z:
            rank+=1
            for j in range(i+1,len(a)):
                if not a[j][i]:continue
                q=a[j][i]/z
                for k in range(i+1,len(a)):
                    a[j][k]-=q*a[i][k]
        else:
            assert not any(a[i][i:])
    return rank

def action(w):
    out=[]
    for x in range(8):
        for t in reversed(w):
            mask=7^(1<<t)
            if x&mask==mask:x^=1<<t
        out.append(x)
    return tuple(out)
def blocks(keys):
    d=collections.defaultdict(list)
    for i,key in enumerate(keys):d[key].append(i)
    return tuple(map(tuple,d.values()))
def restrict(A,cell):
    return tuple(tuple(A[i][j] for j in cell) for i in cell)

def native():
    W=list(itertools.product(range(3),repeat=5))
    cells=blocks(map(action,W))
    laws=[blocks((w[:i],action(w[i:i+4]),w[i+4:]) for w in W) for i in range(2)]
    tags=[{k:j for j,c in enumerate(ls) for k in c} for ls in laws]
    assert all(len({action(W[x]) for x in c})==1 for ls in laws for c in ls)
    ranks=collections.Counter()
    variations=collections.Counter()
    stats=collections.Counter()
    def matpow(K,j):
        return functools.reduce(product,[K]*j,eye(len(K)))
    for cell in cells:
        groups=[blocks([a[x] for x in cell]) for a in tags]
        n=len(cell)
        I=eye(n)
        R,J=map(projects,groups)
        K=linear((Rat(1,2),I),(Rat(1,4),R),(Rat(1,4),J))
        L=mult(J,K,J)
        U=mult(J,R,J)
        assert any(len(c)>1 for c in groups[1])
        assert all(sum(r)==1 for r in L)
        assert mult(U,J)==mult(J,U)==U
        assert all(r[j]>0 for i,r in enumerate(U) for j in range(n) if R[i][j]>0)
        if product(U,U)!=U:stats["Q1_not_projection"]+=1
        assert L==linear((Rat(3,4),J),(Rat(1,4),U))
        for t in [1,2,4,7]:
            Kt,Lt=matpow(K,t),matpow(L,t)
            D1=linear((4+16*t,minus(I,K)),(-1,minus(I,Lt)))
            D2=linear((2*t,minus(I,L)),(-1,minus(I,Kt)))
            for key,A in (("forward",D1),("reverse",D2)):
                ranks[key,psd(A)]+=1
            nu=mult(J,Kt,J)
            assert mult(J,R,J,Kt,J)==mult(J,R,nu)
            assert mult(J,R,Lt,J)==mult(J,R,J,Lt)
            assert mult(Lt,J)==mult(J,Lt)==Lt
            variations["actual_refilled"]+=mult(J,R,Kt,J)!=mult(J,R,J,Kt,J)
            variations["Q_K"]+=nu!=Lt
            # Verify local tie correction on every next record and every remote record.
            ca=groups[1]
            S0=matrix([[K[x][y] if tags[1][cell[x]]==tags[1][cell[y]] else 0
                        for y in range(n)] for x in range(n)])
            S0=matrix([[x+(1-sum(row) if i==j else 0) for j,x in enumerate(row)]
                       for i,row in enumerate(S0)])
            assert mult(S0,J)==mult(J,S0)==J
            for H in (1,3,5):
                m=linear(*[(Rat(1,H),matpow(S0,j)) for j in range(H)])
                B=mult(m,K,J)
                assert linear((1,mult(K,J)),(-H,mult(minus(I,S0),B)))==mult(matpow(S0,H),K,J)
                for x in range(n):
                    for z in ca:
                        if x in z:continue
                        direct=sum(K[x][y] for y in z)
                        avg=sum(B[x][y] for y in z)
                        diff=sum(K[x][t0]*(avg-sum(B[t0][y] for y in z)) for t0 in range(n)
                                 if tags[1][cell[x]]==tags[1][cell[t0]])
                        target=sum(mult(matpow(S0,H),K,J)[x][y] for y in z)
                        assert direct-H*diff==target
                        stats["tie"]+=1
                # Conditional reconstruction for all pairs with nonzero fresh transitions.
            for a in ca:
                for b in ca:
                    mass=sum(K[x][y] for x in a for y in b)
                    assert all(U[x][y]==sum(R[r][s] for r in a for s in b)/(len(a)*len(b)) for x in a for y in b)
                    if mass:
                        assert all(K[x][y]/mass==K[y][x]/mass for x in a for y in b)
                        for remote in ca:
                            pref=sum(nu[x][h] for x in a for h in remote)
                            assert sum(nu[x][h]*K[x][y] for x in a for y in b for h in remote)==pref*mass/len(a)
                            stats["reconstruction"]+=1
    counts=collections.Counter(map(len,laws[1]))
    assert len(counts)>1 and variations["actual_refilled"] and variations["Q_K"]
    print(json.dumps(dict(kind="native",n=3,M=5,words=len(W),record_sizes=counts,
                          components_by_product=list(map(len,cells)),checks=stats,different=variations,
                          energy_certificate_ranks=[[a,b,v] for (a,b),v in sorted(ranks.items())])))

if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    moments()
    delays()
    native()

