"""Exact finite controls for transfer.tex, including noncommuting kernels."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt
from check import emit, gate, apply


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(u) for u in zip(*A)]


def mm(A, B):
    return [[sum(a*b for a,b in zip(u,v) if a and b) for v in transpose(B)] for u in A]


def add(A, B, l=1, r=1):
    return [[l*a+r*b for a,b in zip(x,y)] for x,y in zip(A,B)]


def power(A, n):
    acc = identity(len(A))
    while n:
        if n%2:
            acc = mm(acc,A)
        n //= 2
        if n:
            A = mm(A,A)
    return acc


def avg(seq):
    x=seq[0]
    for v in seq[1:]:
        x=add(x,v)
    return [[v/len(seq) for v in r] for r in x]


def mass(A):
    return sum(map(sum,A))/len(A)


def le(A,B):
    return all(x<=y for a,b in zip(A,B) for x,y in zip(a,b))


def quad(A):
    return [[(sum(A[i])+sum(transpose(A)[i]) if i==j else 0)-A[i][j]-A[j][i]
             for j in range(len(A))] for i in range(len(A))]


def psd(A):
    assert A == transpose(A)
    while A:
        assert A[0][0] >= 0
        if A[0][0]:
            A = [[x-y*z/A[0][0] for x,z in zip(row[1:],A[0][1:])]
                 for row,y in ((r,r[0]) for r in A[1:])]
        else:
            assert not any(A[0])
            A = [r[1:] for r in A[1:]]


def projection(blocks):
    n=sum(map(len,blocks))
    A=identity(n)
    for block in blocks:
        for i,j in product(block,repeat=2):
            A[i][j] = Q(1,len(block))
    return A


def layer_checks():
    P=[projection(t) for t in [[(0,1),(2,3)], [(0,),(1,2),(3,)], [(0,2,3),(1,)]]]
    I=identity(4)
    K=avg([I,avg(P)])
    noncomm=0
    for r in range(1,6):
        count=0
        for seq in product(P,repeat=r):
            L=I
            for J in seq:
                L=mm(L,J)
            noncomm+=int(mm(L,K)!=mm(K,L))
            psd(add(quad(K),quad(L),4*r*len(P),-1))
            s=add(I,I,0,0)
            for J in seq:
                s=add(s,quad(J),1,2)
            psd(add(s,quad(L),1,-1))
            count+=1
        emit("projection products", layers=r, checked=count, cumulative_noncommuting=noncomm)


def F(A):
    return [[float(v) for v in r] for r in A]


def entropy(q):
    return -sum(x*log(x) for x in q if x)


def norm_bound(A,C,b):
    # Choose elementary exp-free rational lower bounds for ln 2,3,4.
    ell={2:Q(69,100),3:Q(109,100),4:Q(138,100)}[len(A)]
    absolute = [[abs(v) for v in row] for row in A]
    psd(add(identity(len(A)),mm(transpose(absolute),absolute),8*C*ell/(b+1),-1))


def test_kernel(K,L,C,label,blocks):
    n=len(K)
    assert K == transpose(K) and all(sum(row)==1 for row in K+L)
    psd(K)
    psd(add(quad(K),quad(L),C,-1))
    seq=[identity(n)]
    for t in range(max(blocks)):
        seq.append(mm(seq[-1],K))
    for i in range(n):
        for t in range(max(blocks)):
            q=[float(x) for x in seq[t][i]]
            q2=[float(x) for x in seq[t+1][i]]
            energy=sum(float(K[a][b])*(sqrt(q[a])-sqrt(q[b]))**2
                       for a,b in product(range(n),repeat=2))
            assert energy <= 2*(entropy(q2)-entropy(q))+1e-12
    noncomm=mm(K,L)!=mm(L,K)
    for b in blocks:
        A=seq[b]
        inserts=[mm(mm(seq[b-t],L),seq[t]) for t in range(b+1)]
        B=avg(inserts)
        norm_bound(add(A,B,1,-1),C,b)
        probs=[]
        for candidate in (B,inserts[0],inserts[-1]):
            R=[[max(0,x-y) for x,y in zip(a,z)] for a,z in zip(A,candidate)]
            J=add(A,R,1,-1)
            assert le(J,candidate) and le(R,A)
            overlap=list(map(sum,J))
            for k in (1,2,3,5):
                left=power(A,k)
                rest=power(R,k)
                exact=rest
                dominates=rest
                for j in range(k):
                    tail=power(A,k-1-j)
                    exact=add(exact,mm(mm(power(R,j),J),tail))
                    dominates=add(dominates,mm(mm(power(A,j),candidate),tail))
                assert exact == left and le(left,dominates)
                residual=mass(rest)
                bound=Q(1)
                for j in range(k):
                    bound -= sum(p*min(Q(1,n),max(Q(0),bound-Q(i,n)))
                                 for i,p in enumerate(sorted(overlap)))
                assert residual <= bound
                for lam in (Q(1,3),Q(1,2),Q(1),*overlap):
                    bad=Q(sum(x<lam for x in overlap),n)
                    assert residual <= (1-lam)**k+(1-(1-lam)**k)*bad
                probs.append(float(residual))
        emit("kernel and overlap", case=label, states=n, block=b,
             commutes=(not noncomm), substochastic=(mass(B)==1),
             insertion_positions=b+1, positive_comparisons=len(probs),
             min_residual_rounded=round(min(probs),14),
             entropy_tolerance="1e-12")


def kernels():
    for m in (2,3,4):
        I=identity(m)
        P=projection([tuple(range(m))])
        K=avg([I,P])
        collapse=[I[0] for _ in I]
        test_kernel(K,collapse,m,"all-to-one",[0,1,3,8,64])
        if m==4:
            L=mm(projection([(0,1),(2,3)]),projection([(0,),(1,2,3)]))
            test_kernel(K,L,4,"ordered projections",[1,2,7,48])
    P=projection([(0,1),(2,3)])
    R=projection([(0,),(1,2),(3,)])
    K=avg([identity(4),avg([P,R])])
    test_kernel(K,mm(P,R),16,"two noncommuting layers",[0,1,2,5,16])
    test_kernel(K,mm(R,P),16,"reversed layers",[1,3,8])


def gate_layers():
    sig=[gate(a,b,i) for i in range(3)
         for a,b in [tuple(k for k in range(3) if k!=i)]]
    def image(w):
        return tuple(apply(w,x) for x in range(8))
    # A two-window, five-slot schedule with one gate of each outside boundary fixed.
    # A transfer matrix only on a four-word witness subfamily is not assumed closed.
    slots=list(product(sig,repeat=5))
    choices={}
    for i in (0,1):
        for w in slots:
            c=w[:i]+w[i+4:]
            choices.setdefault((i,c,image(w[i:i+4])),[]).append(w)
    def row(i,w):
        return choices[(i,w[:i]+w[i+4:],image(w[i:i+4]))]
    def sample(i,w):
        a,b=row(i,w),{}
        for u in a:
            z=row(1-i,u)
            for v in z:
                b[v]=b.get(v,Q(0))+Q(1,len(a)*len(z))
        return b
    different=0
    for w in slots:
        a,b=sample(0,w),sample(1,w)
        assert sum(a.values())==sum(b.values())==1
        assert all(image(v)==image(w) for v in set(a)|set(b))
        different+=a!=b
    assert different
    emit("Toffoli schedule", width=3, slots=5, states=len(slots), order_changes=different)


def dense():
    cases=0
    for d in range(2,5):
        for w in product(range(3),repeat=d):
            if not sum(w):
                continue
            p=[Q(x,sum(w)) for x in w]
            for f in product((Q(0),Q(1,2),Q(1)),repeat=d):
                for k in (1,2,5):
                    a=min(t+k*sum(x*max(y-t,0) for x,y in zip(p,f)) for t in set(f)|{0,1})
                    score=0
                    left=1
                    for y,x in sorted(zip(f,p),reverse=True):
                        take=min(left,k*x)
                        score+=take*y
                        left-=take
                    assert not left and score==a
                    cases+=1
    emit("density truncation", cases=cases, max_states=4)


if __name__=="__main__":
    layer_checks()
    kernels()
    gate_layers()
    dense()
