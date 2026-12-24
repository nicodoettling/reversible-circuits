"""Exact raw order and tie-correction identities."""
from fractions import Fraction as F
import itertools as it
from check_selector import mm, avg, heat, log
from check_fixedrecords import add


def check(layers,rec,H):
    n=len(rec)
    B=range(n)
    labels=sorted(set(rec))
    I=heat(list(B))
    J=heat(rec)
    K=avg([I,avg([heat(g) for g in layers])])
    P=mm(K,mm(K,K))
    S=[list(row) for row in K]
    for i,j in it.product(B,repeat=2):
        if rec[i]!=rec[j]:
            S[i][i]+=S[i][j]
            S[i][j]=F(0)
    S=tuple(map(tuple,S))
    assert S==tuple(zip(*S)) and mm(S,J)==J and mm(J,S)==J
    powers=[I]
    for _ in range(H):
        powers.append(mm(powers[-1],S))
    A=avg(powers[:-1])
    q=[[sum(row[i] for i in B if rec[i]==b) for b in labels] for row in K]
    A_q=mm(A,q)
    SH_q=mm(powers[-1],q)
    filled=mm(J,q)
    ranklist=[*labels[::-1],*labels,labels[0]]
    N=len(ranklist)
    d=max(sum(abs(u-v) for u,v in zip(row,j)) for row,j in zip(powers[-1],J))
    total=F(0)
    tests=0
    for u,v,c0 in it.product(labels,repeat=3):
        def h(a,d,c):
            return int((a,d,c)==(u,v,c0))-int((d,a,c)==(u,v,c0))
        raw=tie=smoothed=refill=F(0)
        for x,y in it.product(B,repeat=2):
            a,c=rec[x],rec[y]
            w=P[x][y]/n
            for b in labels:
                raw+=w*q[x][b]*h(a,b,c)
                smoothed+=w*SH_q[x][b]*h(a,b,c)
                refill+=w*filled[x][b]*h(a,b,c)
            for xp in B:
                if rec[xp]!=a:
                    continue
                for j,b in enumerate(ranklist):
                    if j!=ranklist.index(b):
                        continue
                    tie+=w*K[x][xp]*h(a,b,c)*(A_q[x][b]-A_q[xp][b])/N
        assert raw-N*H*tie==smoothed
        assert abs(raw-N*H*tie-refill)<=d
        total+=abs(tie)
        tests+=1
    log(case="hidden move",n=n,labels=len(labels),steps=H,slots=N,
        total=str(total),abs_error_bound=str(d),tests=tests)


if __name__=="__main__":
    for layers,r in [([[0,0,1,1],[0,1,1,2]],[0,1,2,2]),
                     ([[0,0,1],[0,1,1]],[0,0,1]),
                     ([[0,0,1],[0,1,1]],[0,0,0]),
                     ([[0,1,2]],[0,1,2])]:
        for H in (1,3,7,30):
            check(layers,r,H)
