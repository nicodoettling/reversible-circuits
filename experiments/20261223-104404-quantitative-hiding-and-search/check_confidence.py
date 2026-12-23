"""Direct exact enumeration of the two squared response events and amplification."""
from fractions import Fraction as Q
from itertools import product
from check_prefix import emit


def sample_laws():
    cases=0
    for a,b,c in product(range(3),repeat=3):
        P=[[Q(0) for _ in range(3)] for _ in range(3)]
        for (i,j),k in zip(((0,1),(1,2),(0,2)),(a,b,c)):
            P[i][j]=P[j][i]=Q(k,8)
        for i in range(3):
            P[i][i]=1-sum(P[i])
        for x in range(3):
            # Compare at each possible public reference before averaging.
            for f in product((Q(0),Q(1,2),Q(1)),repeat=3):
                g=[sum(p*r for p,r in zip(row,f)) for row in P]
                m=sum(p*r for p,r in zip(P[x],g))
                A=sum(p*(r-m)**2 for p,r in zip(P[x],g))
                B=sum(P[x][u]*P[u][v]*(f[v]-g[u])**2 for u,v in product(range(3),repeat=2))
                D=sum(p*(r-m)**2 for p,r in zip(P[x],f))
                out=[Q(0)]*4
                for u,v in product(range(3),repeat=2):
                    first=P[u][x]*P[x][v]
                    second=P[x][u]*P[u][v]
                    e=(2*g[u]-m-f[v])**2/4
                    h=(m-f[v])**2
                    assert 0<=e<=1 and 0<=h<=1
                    for j,z in enumerate([e*first,e*second,h*first,h*second]):
                        out[j]+=z
                assert out==[(4*A+D)/4,(A+B)/4,D,A+B]
                ep=max(Q(0),(out[0]-2*out[1])/3,(out[3]-2*out[2])/3)
                assert A<=Q(3,5)*B+6*ep
                cases+=1
    emit("each initial state, all ternary score rows and 27 symmetric kernels",cases=cases)


def repetitions():
    cases=0
    for r in (1,2,3,7,17,50):
        for i in range(1,17):
            for j in range(1+i//2):
                p=Q(i,16)
                q=Q(j,16)
                eps=(p+q)/2
                assert (p**r+q**r)/2>=eps**r/2
                assert q**r/(p**r+q**r)<=Q(1,2**r)
                a=(p+q)/2
                error=q/(p+q)
                assert a*(1-2*error)==(p-q)/2
                cases+=1
    emit("response amplification at six repetition counts",cases=cases)


def increments():
    cases=0
    for r in (2,3,10,30,75):
        for e in (Q(0),Q(1,2**7),Q(1,2**65)):
            a=Q(3,5)
            v=Q(1,4)
            for _ in range(r-1):
                v=a*v+6*e
            assert v<=a**(r-1)/4+15*e
            cases+=1
    emit("maximal backward recurrence including additive error",cases=cases)


if __name__=="__main__":
    sample_laws()
    repetitions()
    increments()
