"""Exact finite simulations of two trajectory flags and first acceptance."""
from fractions import Fraction as Q
from itertools import product
from check import emit
from check_transfer import add, avg, identity, mass, mm, power, projection, transpose


def l1(H):
    return sum(abs(q) for row in H for q in row)/len(H)


def div(H,x):
    return [[v/x for v in row] for row in H]


def forward(A,S,J,k):
    total = [[Q(0) for v in row] for row in A]
    for j in range(k):
        total = add(total,mm(mm(power(S,j),J),power(A,k-1-j)))
    return total


def trial(A,S,B,flag,k):
    # Directly enumerate the backwards simulation. One challenge replaces
    # a full block. Flag a is required to fail in every earlier block.
    n=len(A)
    out=[[Q(0) for _ in row] for row in A]
    for j in range(k):
        for u,v in product(range(n),repeat=2):
            wt=B[u][v]*flag[u][v]/k
            if wt==0:
                continue
            left=identity(n)[u]
            right=identity(n)[v]
            for _ in range(j):
                left=mm([left],transpose(S))[0]
            for _ in range(k-1-j):
                right=mm([right],A)[0]
            for x,y in product(range(n),repeat=2):
                out[x][y]+=left[x]*right[y]*wt
    return out


if __name__=="__main__":
    I=identity(3)
    P=projection([(0,1),(2,)])
    R=projection([(0,),(1,2)])
    A=avg([I,avg([P,R])])
    for name,B in (("ordered",mm(P,R)),("reversed",mm(R,P)),
                   ("concentrated",[I[0]]*3),("invariant",I)):
        JA=[[min(a,b) for a,b in zip(row,other)] for row,other in zip(A,B)]
        S=add(A,JA,1,-1)
        for k in (1,2,4,8):
            mu=power(A,k)
            err=power(S,k)
            assert add(err,forward(A,S,JA,k))==mu
            for scale in (Q(1),Q(255,256)):
                JB=div(JA,1/scale)
                ratio=[[y/b if b else Q(0) for y,b in zip(u,v)] for u,v in zip(JB,B)]
                zeta=l1(add(JA,JB,1,-1))
                error=mass(err)+k*zeta
                one=trial(A,S,B,ratio,k)
                joint=div(one,Q(1,k))
                assert joint==forward(A,S,JB,k)
                assert l1(add(joint,mu,1,-1))<=error
                accept=mass(one)
                assert accept>0
                assert abs(accept*k-1)<=error
                returned=div(one,accept)
                assert mass(returned)==1
                gap=l1(add(returned,mu,1,-1))/2
                assert gap<=2*error
                emit("flag test", example=name, blocks=k, scale=str(scale),
                     acceptance=str(accept), actual_TV=str(gap), residual=str(mass(err)),
                     mismatch=str(zeta), nonvacuous=(2*error<1))
