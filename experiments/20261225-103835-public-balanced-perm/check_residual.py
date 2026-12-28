"""Exact finite counts for the one-bit recycling reduction and symmetric join."""
from collections import Counter
import json
from itertools import permutations, product, combinations
from fractions import Fraction as F


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def signed(A):
    return 1-2*((A>>2)^((A&1)&((A>>1)&1)))


def residual():
    # q=3, v empty, j and d each one bit. Take P_a(j)=a xor j.
    # Record is the label when j=0, identical 2 when j=1.
    X=range(8)
    def out(j,d,b):
        a,e=divmod(b,4)
        if j:a,d=d,a
        return (a,j^a,d,e)

    def decode(u):
        a,w,d,e=u
        j=w^a
        z=a if not j else 2
        return z,signed(4*a+e)

    vals={b:[out(j,d,b) for j,d in product(range(2),repeat=2)] for b in X}
    assert len(set(u for v in vals.values() for u in v))==32
    nperm=0
    for A in permutations(X):
        assert len(set(u for b in A for u in vals[b]))==32
        nperm+=1
    row("template_permutations",circuits=nperm)

    totals=Counter()
    orders=sorted(set(permutations((0,0,1,1,2,2,3,3))))
    for image in combinations(X,4):
        base=Counter()
        full=Counter()
        for b in image:
            base[b>>2]+=signed(b)
            for u in vals[b]:
                z,h=decode(u)
                full[z]+=h
        for z in range(3):
            assert full[z]==2*base[z]
        ok=not any(base.values())
        for indices in orders:
            outputs=Counter(u for i in indices for u in vals[image[i]])
            assert len(outputs)==16 and set(outputs.values())=={2}
            totals['balanced' if ok else 'unbalanced']+=1
    row("template_doubles",cases=sum(totals.values()),**totals)

    for h in (1,2,3):
        q=2**h
        for v in (1,2,4,8):
            # Indexed record arrays with arbitrary differences at j=0.
            z=[[((3*i+5*j+a*(j==0))%7) for j in range(q) for i in range(v)] for a in range(2)]
            diff=[Counter(s) for s in z]
            exc=[Counter(s[:v]) for s in z]
            for label in range(7):
                assert F(diff[0][label]-diff[1][label],q*v)==F(exc[0][label]-exc[1][label],v*q)
            row("residual_signal",prefix=h,length=v)


def join():
    # x,x' are independent uniform states of one class. For each unordered
    # pair use any bijection fixing E; success means agreement of endpoints.
    # Check every achievable success set listing E plus a subset of its complement.
    p=F(1,8)
    for n in (3,4,5,6):
        tapes=range(n)
        q=F(1,n)
        count=0
        for rest in permutations(range(1,n)):
            U=(0,)+rest
            V=tuple(U.index(j) for j in tapes)
            for failbits in range(1<<(n-1)):
                bad={j for j in range(1,n) if (failbits>>(j-1))&1}
                f=F(len(bad),n)
                law=Counter()
                prior=Counter()
                join=Counter()
                moved=F(0)
                for x in range(2):
                    for y in range(2):
                        trans=(U if x==0 else V) if x!=y else tuple(tapes)
                        failure=(bad if x==0 else {U[j] for j in bad}) if x!=y else set()
                        rate=f if x!=y else F(0)
                        a0=sum((p/q if j in failure else p) for j in range(1,n))/(n-1)
                        assert a0==p+p*rate/q
                        for r in tapes:
                            a=a0 if r==0 else F(0) if r in failure else p
                            assert 0<=a<=1
                            assert a==0 or r not in failure
                            for b,w,t in [(1,y,trans[r]),(0,x,r)]:
                                v=a if b else 1-a
                                law[w,t]+=v
                                join[x,w]+=v
                                prior[x,w]+=p if b else 1-p
                            moved+=abs(a-p)
                assert set(law.values())=={2} and len(law)==2*n
                assert join==prior
                assert moved/(4*n)==p*f
                count+=1
        row("symmetric_activation",tapes=n,cases=count)


residual()
join()

