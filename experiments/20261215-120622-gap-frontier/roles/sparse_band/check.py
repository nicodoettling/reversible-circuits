#!/usr/bin/env python3
"""Exact connected/capped counts; no sampling or asymptotic inference."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
import json, platform, subprocess, time

ROOT=Path(__file__).resolve().parent
@lru_cache(None)
def partitions(n, top=None):
    if n==0: return ((),)
    if top is None: top=n
    return tuple((a,)+p for a in range(min(n,top),0,-1) for p in partitions(n-a,a))

def dimension(lam):
    hooks=1
    for i,r in enumerate(lam):
        for j in range(r):
            hooks*=r-j+sum(s>j for s in lam[i+1:])
    return factorial(sum(lam))//hooks

def total_table(vmax,kmax):
    T=[[0]*(kmax+1) for _ in range(vmax+1)]
    T[0][0]=1
    for v in range(1,vmax+1):
        terms=[(dimension(lam)**2,sum(j-i for i,r in enumerate(lam) for j in range(r))) for lam in partitions(v)]
        for k in range(kmax+1):
            T[v][k],rem=divmod(sum(f2*c**(2*k) for f2,c in terms),factorial(v))
            assert rem==0
    return T

def connected_table(T):
    vmax=len(T)-1; kmax=len(T[0])-1
    C=[[0]*(kmax+1) for _ in range(vmax+1)]
    C[1][0]=1
    for v in range(2,vmax+1):
        for k in range(1,kmax+1):
            if k<v-1: continue
            val=T[v][k]-T[v-1][k]
            for a in range(2,v):
                for j in range(a-1,k+1):
                    val-=comb(v-1,a-1)*comb(2*k,2*j)*C[a][j]*T[v-a][k-j]
            assert val>=0,(v,k,val)
            C[v][k]=val
    return C

def capped_table(C,nmax,kmax,cap):
    A=[[0]*(kmax+1) for _ in range(nmax+1)]
    A[0][0]=1
    types=[(v,k,C[v][k]) for v in range(2,len(C)) for k in range(v-1,min(cap,len(C[v])-1)+1) if C[v][k]]
    labels={(n,v):comb(n-1,v-1) for n in range(1,nmax+1) for v in range(2,min(n,len(C)-1)+1)}
    positions={(k,j):comb(2*k,2*j) for k in range(kmax+1) for j in range(min(k,cap)+1)}
    for n in range(1,nmax+1):
        for k in range(kmax+1):
            val=A[n-1][k]
            for v,j,c in types:
                if v<=n and j<=k:
                    val+=labels[n,v]*positions[k,j]*c*A[n-v][k-j]
            A[n][k]=val
    return A

def profile(word,n):
    p=list(range(n)); par=list(range(n))
    def root(a):
        while a!=par[a]: a=par[a]
        return a
    for a,b in word:
        p[a],p[b]=p[b],p[a]; par[root(a)]=root(b)
    if p!=list(range(n)): return None
    weights=Counter(root(a) for a,b in word)
    vertices=Counter(root(a) for a in range(n))
    return tuple(sorted((vertices[r],weights[r]//2) for r in vertices))

def main():
    started=time.monotonic(); rows=[]
    T=total_table(17,24); C=connected_table(T)
    safe_cells=bad_cells=0
    for v in range(2,18):
        d=comb(v,2)
        for k in range(v,25):
            g=k-v+1; ell=2*k
            assert C[v][k]*(2*g)*(2*g-1)<=d*d*ell*(ell-1)*C[v][k-1],(v,k)
            safe_cells+=1
            # Count square deletions that disconnect the original support.
            numerator=0; weighted_numerator=0
            for a in range(1,v):
                b=v-a
                for j in range(k):
                    term=comb(v,a)*a*b*comb(ell-2,2*j)*C[a][j]*C[b][k-1-j]
                    numerator+=term
                    weighted_numerator+=a*b*term
            assert numerator%2==0
            unsafe=numerator//2
            assert unsafe*ell*(ell-1)<=v*C[v][k],(v,k)
            assert weighted_numerator*ell*(ell-1)<=2*v*(v-1)*C[v][k],(v,k)
            bad_cells+=1
    rows.append({'test':'connected_ratio_and_unsafe_square_bounds','v_max':17,'half_length_max':24,'safe_cells':safe_cells,'unsafe_cells':bad_cells,'passed':True})
    for n,m in [(2,0),(2,2),(2,4),(3,4),(4,4),(4,6),(3,3)]:
        observed=Counter()
        for w in product(tuple(combinations(range(n),2)),repeat=m):
            p=profile(w,n)
            if p is not None: observed[p]+=1
        expected=0 if m%2 else T[n][m//2]
        assert sum(observed.values())==expected
        if m%2==0:
            for cap in range(1,max(2,m//2+1)):
                A=capped_table(C,n,m//2,cap)
                actual=sum(count for p,count in observed.items() if all(k<=cap for v,k in p))
                assert A[n][m//2]==actual,(n,m,cap)
        rows.append({'test':'raw_word_cap_counts','N':n,'m':m,'identity_words':sum(observed.values()),'profiles':len(observed),'passed':True})
    # Exact profile-averaged selected merger and reverse flow weights.
    for n,prof in [(16,[(4,32)]*4),(25,[(5,40)]*5),(36,[(6,48)]*6),
                   (25,[(7,40)]+[(2,18)]*8+[(2,16)])]:
        m=sum(ell for v,ell in prof); d=comb(n,2); K=max(ell//2 for v,ell in prof)
        assert sum(v for v,ell in prof)<=n and m>=8*n and 4*n*K*K<=m*m
        f=Fraction(0); g=Fraction(0)
        dense=[(v,ell) for v,ell in prof if ell>=4*v]
        for i,(v,ell) in enumerate(dense):
            safe=Fraction(comb(v,2)*C[v][ell//2-1],C[v][ell//2])
            for j,(w,length) in enumerate(dense):
                if i!=j:
                    f+=Fraction(ell*(ell-1),2*m*(m-1))*safe*Fraction(v*w,d)*(2*v*w)
            reverse=0
            for a in range(1,v):
                b=v-a
                for k in range(ell//2):
                    x=2*k; y=ell-2-x
                    choices=comb(a,2)*(x+2>=4*a and y>=4*b)+comb(b,2)*(x>=4*a and y+2>=4*b)
                    reverse+=comb(v,a)*(a*b)**2*comb(ell-2,x)*C[a][k]*C[b][y//2]*choices
            g+=Fraction(ell*(ell-1)*reverse,2*m*(m-1)*d*C[v][ell//2])
        V2=sum(v*v for v,ell in dense); V4=sum(v**4 for v,ell in dense)
        S=sum(ell*ell*sum(w*w for j,(w,_) in enumerate(dense) if i!=j) for i,(v,ell) in enumerate(dense))
        assert f>=Fraction(S,2*m*(m-1)*d)
        assert g<=Fraction(V4,2*m*(m-1)*d)
        assert f-g>=Fraction(V2,32*n*d)
        rows.append({'test':'exact_profile_weighted_flow','N':n,'m':m,'K':K,'profile':prof,'forward':float(f),'reverse':float(g),'drift_lower_bound':float(Fraction(V2,32*n*d)),'passed':True})
    for n,prof in [(16,[(2,16)]*8),(24,[(3,24)]*8),(32,[(4,32)]*8),
                   (48,[(6,48)]*8),(48,[(2,48)]*8+[(1,0)]*32),
                   (48,[(4,48)]*7+[(6,20),(2,28)]+[(1,0)]*12)]:
        m=sum(ell for v,ell in prof); d=comb(n,2); K=max(ell//2 for v,ell in prof)
        assert sum(v for v,ell in prof)==n and m>=8*n and 16*K<=m
        f=Fraction(0); g=Fraction(0); B=sum(v*v for v,ell in prof)
        for i,(v,ell) in enumerate(prof):
            if ell>=4*v+2:
                safe=Fraction(comb(v,2)*C[v][ell//2-1],C[v][ell//2])
                for j in range(len(prof)):
                    for k in range(j+1,len(prof)):
                        if i not in (j,k):
                            a,b=prof[j][0],prof[k][0]
                            f+=Fraction(ell*(ell-1),2*m*(m-1))*safe*Fraction(a*b,d)*(2*a*b)
            if ell<2: continue
            weighted=0
            for a in range(1,v):
                b=v-a
                for k in range(ell//2):
                    weighted+=comb(v,a)*(a*b)**2*comb(ell-2,2*k)*C[a][k]*C[b][ell//2-1-k]
            donor_edges=sum(comb(w,2) for j,(w,length) in enumerate(prof) if j!=i and length>=4*w)
            g+=Fraction(ell*(ell-1)*weighted*donor_edges,2*m*(m-1)*d*C[v][ell//2])
        assert f>=Fraction(B,64*d)
        assert g<=Fraction(B*n*n,2*m*(m-1)*d)
        assert f-g>=Fraction(B,160*d)
        rows.append({'test':'exact_third_donor_weighted_flow','N':n,'m':m,'K':K,'profile':prof,'forward':float(f),'reverse':float(g),'drift_lower_bound':float(Fraction(B,160*d)),'passed':True})
    for n,prof in [(16,[(4,32)]*4),(25,[(5,40)]*5),(36,[(6,48)]*6),
                   (25,[(7,40)]+[(2,18)]*8+[(2,16)]),
                   (16,[(2,16)]*8),(24,[(3,24)]*8),(32,[(4,32)]*8),
                   (48,[(6,48)]*8),(48,[(2,48)]*8+[(1,0)]*32),
                   (48,[(4,48)]*7+[(6,20),(2,28)]+[(1,0)]*12),
                   (4,[(2,24)]*2),(6,[(3,36)]*2)]:
        m=sum(ell for v,ell in prof); d=comb(n,2); K=max(ell//2 for v,ell in prof)
        assert sum(v for v,ell in prof)==n
        R=m-4*n-2*K
        assert R>0 and R*R>2*n*n
        B=sum(v*v for v,ell in prof)
        S=sum(prof[j][0]**2*prof[k][0]**2 for j in range(len(prof)) for k in range(j+1,len(prof)))
        f=Fraction(0); g=Fraction(0)
        for i,(v,ell) in enumerate(prof):
            if ell>=4*v+2:
                safe=Fraction(comb(v,2)*C[v][ell//2-1],C[v][ell//2])
                f+=Fraction(ell*(ell-1),2*m*(m-1))*safe*Fraction(2*S,d)
            if ell<2: continue
            weighted=0
            other_edges=sum(comb(w,2) for j,(w,length) in enumerate(prof) if j!=i and length>=4*w)
            for a in range(1,v):
                b=v-a
                for k in range(ell//2):
                    x=2*k; y=ell-2-x
                    choices=other_edges+comb(a,2)*(x>=4*a)+comb(b,2)*(y>=4*b)
                    weighted+=comb(v,a)*(a*b)**2*comb(ell-2,x)*C[a][k]*C[b][y//2]*choices
            g+=Fraction(ell*(ell-1)*weighted,2*m*(m-1)*d*C[v][ell//2])
        lower=Fraction(B*(R*R-2*n*n),4*m*(m-1)*d)
        assert f>=Fraction(R*R*B,4*m*(m-1)*d)
        assert g<=Fraction(B*B,2*m*(m-1)*d)
        assert f-g>=lower
        if m>=8*n and 8*K<=m: assert f-g>=Fraction(B,160*d)
        rows.append({'test':'exact_combined_donor_weighted_flow','N':n,'m':m,'K':K,'profile':prof,'forward':float(f),'reverse':float(g),'general_drift_lower_bound':float(lower),'passed':True})
    # Fixed finite caps: exact stationary boundary layer, not a mixing claim.
    for cap,nmax in [(4,32),(6,48),(8,64),(12,64)]:
        kmax=2*nmax
        A=capped_table(C,nmax,kmax,cap)
        inner=capped_table(C,nmax,kmax,cap//2)
        for n in [nmax//2,nmax]:
            for m in [n//2,n,2*n,4*n]:
                if m%2: m+=1
                k=m//2; den=A[n][k]
                if not den:
                    rows.append({'test':'finite_cap_boundary','N':n,'m':m,'K':cap,'empty':True}); continue
                largest=[]
                for j in range(1,cap+1):
                    num=sum(comb(n,v)*comb(m,2*j)*C[v][j]*A[n-v][k-j] for v in range(2,min(n,j+1)+1) if j<=k)
                    largest.append(float(num/den))
                rows.append({'test':'finite_cap_boundary','N':n,'m':m,'K':cap,'empty':False,'p_max_halfsize_gt_K_over_2':1-float(inner[n][k]/den),'E_Z':largest,'capped_count_decimal_digits':len(str(den))})
    metadata={'commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'python':platform.python_version(),'dependencies':'standard library','seed':None,'method':'deterministic exact integer counts; displayed ratios rounded to float','command':'python3 -B experiments/20261215-120622-gap-frontier/roles/sparse_band/check.py','elapsed_seconds':time.monotonic()-started}
    with (ROOT/'results.jsonl').open('w') as f:
        f.write(json.dumps({'metadata':metadata})+'\n')
        for row in rows:f.write(json.dumps(row)+'\n')
    print(json.dumps({'checks':len(rows),'elapsed_seconds':metadata['elapsed_seconds'],'output':str(ROOT/'results.jsonl')}))
    for row in rows:
        if row['test']=='finite_cap_boundary': print(json.dumps(row))

if __name__=='__main__':main()
