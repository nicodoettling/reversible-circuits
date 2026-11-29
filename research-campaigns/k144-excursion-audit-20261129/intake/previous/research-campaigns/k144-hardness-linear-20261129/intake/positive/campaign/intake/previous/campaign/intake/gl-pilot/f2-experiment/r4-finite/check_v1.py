#!/usr/bin/env python3
"""Deterministic exact falsification tests; run only under coordinator lease."""
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
INTAKE = ROOT / 'research-campaigns/f2-convergence-20261114/intake/experiment/r1-fixed-candidate'
sys.path.insert(0, str(INTAKE))
import candidate_v1 as f1
import candidate_v2 as f2


def frac(x):
    x = Fraction(x)
    return {'numerator': x.numerator, 'denominator': x.denominator}


def symbols(d):
    return [(u,c) for u in range(1,1<<d) for c in range(1,1<<d)
            if not (u&c).bit_count()%2]


def pair_fibers(d):
    out = defaultdict(list)
    for a in symbols(d):
        for b in symbols(d):
            out[f1.multiply(f1.gate(a,d),f1.gate(b,d))].append((a,b))
    return out


def endpoint_dp(d,ss,m):
    ident=f1.identity(d)
    gates=[f1.gate(a,d) for a in ss]
    group=[ident]
    index={ident:0}
    transitions=[]
    for a in group:
        row=[]
        for b in gates:
            h=f1.multiply(a,b)
            if h not in index:
                index[h]=len(group)
                group.append(h)
            row.append(index[h])
        transitions.append(row)
    counts=[1]+[0]*(len(group)-1)
    history=[counts]
    for _ in range(m):
        nxt=[0]*len(group)
        for i,row in enumerate(transitions):
            for j in row:
                nxt[j]+=counts[i]
        counts=nxt
        history.append(counts)
    return group,index,history


def hyperplane_pair_check(d):
    su=[a for a in symbols(d) if a[0] < 1<<(d-1)]
    allowed=set(su)
    fibers=pair_fibers(d)
    exceptional=0
    rank_two=0
    rank_two_options=0
    for a,b in itertools.product(su,repeat=2):
        h=f1.multiply(f1.gate(a,d),f1.gate(b,d))
        rank=f2.rank(tuple(r^(1<<i) for i,r in enumerate(h)))
        special=(a[0]==b[0] or a[1]==b[1])
        assert special == (rank<=1)
        exceptional+=special
        if rank==2:
            rank_two+=1
            for p,q in fibers[h]:
                assert p in allowed and q in allowed
                rank_two_options+=1
    n=(1<<(d-1))-1
    k=(1<<(d-2))-1
    assert len(su)==n*n
    assert exceptional==n**3+2*n*k*k
    assert Fraction(exceptional,len(su)**2)<=Fraction(2,n)
    return {'d':d,'restricted_symbols':len(su),'restricted_ordered_pairs':len(su)**2,
            'exceptional_pairs':exceptional,'exceptional_fraction':frac(Fraction(exceptional,len(su)**2)),
            'rank_two_pairs':rank_two,'rank_two_refresh_options_checked':rank_two_options,
            'rank_two_never_exits':True},su,fibers


def hyperplane_flow(d,m,su,fibers):
    gg,idx,hist=endpoint_dp(d,su,m)
    fg,fi,fh=endpoint_dp(d,symbols(d),m)
    assert len(gg)==24 and len(fg)==168
    allowed=set(su)
    total=hist[m][0]
    exact_exit=Fraction(0)
    conditional_collision=Fraction(0)
    for a,b in itertools.product(su,repeat=2):
        h=f1.multiply(f1.gate(a,d),f1.gate(b,d))
        completion=hist[m-2][idx[f1.inverse(h)]]
        escape=sum(p not in allowed or q not in allowed for p,q in fibers[h])
        exact_exit+=Fraction(completion*escape,2*total*len(fibers[h]))
        if a[0]==b[0] or a[1]==b[1]:
            conditional_collision+=Fraction(completion,total)
    mass=Fraction(total,fh[m][0])
    assert 0<mass<Fraction(1,2)
    assert exact_exit<=conditional_collision/2
    n=(1<<(d-1))-1
    k=(1<<(d-2))-1
    exceptional=n**3+2*n*k*k
    iid=Fraction(exceptional,len(su)**2)
    return_ratio=Fraction(hist[m-2][0]*len(su)**2,total)
    assert conditional_collision<=iid*return_ratio
    assert return_ratio**(m//2)<=len(gg)
    assert (exact_exit*n)**(m//2)<=len(gg)
    return {'d':d,'m':m,'restricted_group_size':len(gg),'full_group_size':len(fg),
            'restricted_return_counts':[a[0] for a in hist],
            'full_return_counts':[a[0] for a in fh],
            'stationary_cut_mass':frac(mass),'conditional_lazy_exit':frac(exact_exit),
            'conditional_collision_probability':frac(conditional_collision),
            'iid_exceptional_probability':frac(iid),'return_ratio_p_m_minus_2_over_p_m':frac(return_ratio),
            'rayleigh_cut_upper_bound':frac(exact_exit/(1-mass)),
            'collision_return_bound_passed':True,'moment_root_bound_passed':True}


def gl2_check(m=10):
    ss=symbols(2)
    enc={a:i for i,a in enumerate(ss)}
    fibers=pair_fibers(2)
    for a,b in itertools.product(range(3),repeat=2):
        assert enc[f2.conjugate_by_gate(ss[a],ss[b])]==(2*b-a)%3
        h=f1.multiply(f1.gate(ss[a],2),f1.gate(ss[b],2))
        assert set(fibers[h])=={(ss[(a+t)%3],ss[(b+t)%3]) for t in range(3)}
    basis=[[0]*m]
    alt=[1 if k%2==0 else -1 for k in range(m)]
    for k in range(m-1):
        x=[0]*m
        x[k]=1
        x[-1]=(-alt[k]*alt[-1])%3
        basis.append(x)
    position_cases=0
    for x in basis:
        assert sum(a*b for a,b in zip(x,alt))%3==0
        w=[ss[a] for a in x]
        assert f1.evaluate(w,2)==f1.identity(2)
        for i in range(m):
            for j in range(i+1,m):
                z=f2.transport(w,i,j)
                assert f2.inverse_transport(z,i,j)==w
                a,b=enc[z[i]],enc[z[i+1]]
                for t in range(3):
                    q=list(z)
                    q[i],q[i+1]=ss[(a+t)%3],ss[(b+t)%3]
                    got=[enc[a] for a in f2.inverse_transport(q,i,j)]
                    expected=[(v+(t if k in (i,j) else 2*t if i<k<j else 0))%3 for k,v in enumerate(x)]
                    assert got==expected
                    position_cases+=1
    spectrum=Counter()
    warm_spectrum=Counter()
    allpairs=m*(m-1)//2
    for tail in itertools.product(range(3),repeat=m-1):
        y=tail+(0,)
        z=[]
        prefix=0
        for v in y:
            z.append((v+2*prefix)%3)
            prefix=(prefix+v)%3
        nonorth=0
        unequal=0
        for i in range(m):
            for j in range(i+1,m):
                dot=(y[i]+y[j]+2*sum(y[i+1:j]))%3
                assert dot==(z[j]-z[i])%3
                nonorth+=dot!=0
                unequal+=z[i]!=z[j]
        assert nonorth==unequal
        spectrum[nonorth]+=1
        ma=all((y[2*k]+y[2*k+1])%3==0 for k in range(m//2))
        mb=all((y[(2*k+1)%m]+y[(2*k+2)%m])%3==0 for k in range(m//2))
        if nonorth:
            assert not (ma and mb)
            if ma or mb:
                warm_spectrum[nonorth]+=1
    assert spectrum[0]==1
    assert min(k for k in spectrum if k)==m-1
    assert sum(spectrum.values())==3**(m-1)
    chi0=Fraction(sum(warm_spectrum.values()),4)
    assert chi0==40
    dirichlet=sum((Fraction(k*n,4*m*(m-1)) for k,n in warm_spectrum.items()),Fraction(0))
    rayleigh=dirichlet/chi0
    assert min(warm_spectrum)>=m-1
    assert rayleigh>=Fraction(2,m*m)
    return {'d':2,'m':m,'encoding_labels':[list(a) for a in ss],
            'bridge_characters':sum(spectrum.values()),'basis_transport_refresh_cases':position_cases,
            'nonorthogonal_pair_count_spectrum':dict(sorted(spectrum.items())),
            'exact_gap':frac(Fraction(m-1,m*(m-1))),
            'warm_nonzero_fourier_spectrum':dict(sorted(warm_spectrum.items())),
            'F1_chi_square_initial':frac(chi0),'F1_initial_dirichlet':frac(dirichlet),
            'F1_initial_rayleigh':frac(rayleigh),'warm_support_min_gap':frac(Fraction(min(warm_spectrum),m*(m-1))),
            'frozen_steps':4*m*m,'all_assertions_passed':True}


def d32_check():
    d=32;m=128;n=(1<<31)-1
    # gamma < 2 * sqrt(2**31) / (2**31-1) < 1/4096.
    left=4*(1<<31)*(d*m)**2
    right=n*n
    assert left<right
    return {'d':d,'m':m,'GAP_F2_required_gap':frac(Fraction(1,d*m)),
            'upper_bound_squared':frac(Fraction(4*(1<<31),n*n)),
            'squared_comparison_left_integer':left,'squared_comparison_right_integer':right,
            'strict_inequality_verified':True,'finite_kernel_enumerated':False}


def main():
    out=Path(sys.argv[1])
    assert not out.exists()
    started=time.monotonic()
    pair3,su3,fibers3=hyperplane_pair_check(3)
    pair4,_,_=hyperplane_pair_check(4)
    records=[pair3,pair4,hyperplane_flow(3,12,su3,fibers3),d32_check(),gl2_check()]
    hashes={name:hashlib.sha256((INTAKE/name).read_bytes()).hexdigest()
            for name in ['candidate_v1.py','candidate_v2.py']}
    raw={'status':'complete','python':platform.python_version(),'dependencies':'standard library',
         'seed':'none; deterministic exhaustive enumeration','git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         'command':[sys.executable,'-B',str(Path(__file__).resolve()),str(out.resolve())],
         'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'input_sha256':hashes,
         'elapsed_seconds':time.monotonic()-started,'records':records}
    tmp=out.with_name(out.name+'.tmp')
    tmp.write_text(json.dumps(raw,indent=2)+'\n')
    os.replace(tmp,out)
    print(json.dumps({'status':'complete','records':len(records),'raw':str(out),
                      'elapsed_seconds':raw['elapsed_seconds']}))

if __name__=='__main__':main()
