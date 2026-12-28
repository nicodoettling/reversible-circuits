"""One biased unmarked step with half the starts in each of two reflected sets."""
from fractions import Fraction as Q
import itertools
import json
from erasure import eye,linear,mult,product,projects,norm
from records import vec,tensor,times,diff

def emit(**data):
    print(json.dumps(data))

def steps(M,L):
    # For L=6 the two sets are complementary. Larger L gives overlapping coverage.
    assert M%2 and L%2==0 and L>=6
    m=(M-3)//2
    cuts=[0]+[u for u in range(1,M) if (u-m)%L==0]+[M]
    sel=set()
    for a,b in itertools.pairwise(cuts):
        assert b-a<=L
        sel.update(range(a+1,b-2))
    loc=set(range(1,M-2))
    ref={M-2-i for i in sel}
    assert sel|ref==loc
    assert not sel&ref if L==6 else True
    assert sel=={i for i in loc if 1<=(i-m)%L<=L-3}
    return sel

def masks():
    count=windows=0
    for M in range(5,705,2):
        for L in range(6,66,2):
            A=steps(M,L)
            count+=1
            if L==6:
                assert len(A)==(M-3)//2
                windows+=len(A)
    emit(check="all odd lengths from 5 through 703, even piece lengths 6 through 64",
         partitions=count,selected_in_six=windows)
def toy():
    # Three projections on a six-state block, plus reflected interblock symmetries.
    # Work on four states instead for the joint pair calculation.
    P=projects([[0,1],[2],[3]])
    Q1=projects([[3,2],[0],[1]])
    R=projects([[1,2],[0],[3]])
    A=linear((Q(2,3),P),(Q(1,3),R))
    B=linear((Q(2,3),Q1),(Q(1,3),R))
    assert product(P,R)!=product(R,P) and product(A,B)!=product(B,A)
    I=eye(4)
    K=linear((Q(1,2),I),(Q(1,4),A),(Q(1,4),B))
    checks=trials=0
    for t in (1,3,7):
        law=vec(mult(I,*[K]*t))[0]
        def shift(D):
            return times(law,tensor(D,I))
        for e in map(Q,("1","1/2","1/7","1/2048")):
            U=linear((Q(1,2),I),((1+e)/4,A),((1-e)/4,B))
            V=linear((Q(1,2),I),((1-e)/4,A),((1+e)/4,B))
            up,vp=map(shift,(U,V))
            assert vp==up[::-1] and law==law[::-1]
            assert shift(A)==tuple(z+((1+e)*(x-z)-(1-e)*(y-z))/e
                for x,y,z in zip(up,vp,law))
            checks+=1
            # Repeated simulation for a larger selected fraction.
            both=linear((1-e,tensor(I,K)),(e,tensor(A,I)))
            same=tensor(linear((1-e,K),(e,A)),I)
            assert times(law,both)==times(law,same)
            if e!=1:
                assert times(law,mult(both,both))!=times(law,mult(same,same))
            step=law
            delta=diff(law,times(law,both))
            chain=(0,)*16
            for k in range(1,11):
                chain=tuple(a+b for a,b in zip(chain,delta))
                step=times(step,both)
                delta=times(delta,both)
                assert chain==diff(law,step)
                trials+=1
    emit(check="bias inversion, reflection, change of side only at first law",
         exact_inversions=checks,signed_telescoping=trials)
def mix():
    # Disconnected classes and repeated updates with overlap.
    n=6
    P=[projects([[i,i+1]]+[[j] for j in range(6) if j not in (i,i+1)])
       for i in (0,1,2)]
    D=linear(*[(Q(1,3),c) for c in P])
    A=projects([[0,1,2,3],[4],[5]])
    assert all(mult(A,c)==A for c in P)
    R=eye(n)
    for k in range(240):
        for x,y in zip(R,A):
            assert norm(diff(x,y))**2<=n*(1-Q(1,3*n**3))**(2*k)
        R=mult(R,D)
    assert max(norm(diff(x,y)) for x,y in zip(R,A))<Q(1,10**9)
    emit(check="three overlapping noncommuting updates on a disconnected block",
         states=6,powers=240,component_sizes=[4,1,1])
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    masks()
    toy()
    mix()
