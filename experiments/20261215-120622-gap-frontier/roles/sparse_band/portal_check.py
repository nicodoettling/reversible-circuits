#!/usr/bin/env python3
"""Literal selected/reverse transitions on complete fixed-profile fibers."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path
import json, platform, subprocess, time

ROOT=Path(__file__).resolve().parent

def evaluate(w,n):
    p=list(range(n))
    for a,b in w: p[a],p[b]=p[b],p[a]
    return tuple(p)

def components(w,n):
    par=list(range(n))
    def root(a):
        while a!=par[a]:a=par[a]
        return a
    for a,b in w:par[root(a)]=root(b)
    blocks={}
    for a in range(n):blocks.setdefault(root(a),set()).add(a)
    gates=Counter(root(a) for a,b in w)
    index={a:r for r,V in blocks.items() for a in V}
    return blocks,gates,index

def selected(w,i,new,n):
    if w[i]!=w[i+1]:return False
    blocks,gates,index=components(w,n)
    donor=index[w[i][0]]; V=blocks[donor]
    if gates[donor]<4*len(V)+2:return False
    remaining=w[:i]+w[i+2:]
    rem,_,idx=components(remaining,n)
    if rem[idx[next(iter(V))]]!=V:return False
    return index[new[0]]!=index[new[1]]

def potential(w,n):return sum(len(V)**2 for V in components(w,n)[0].values())

def main():
    t0=time.monotonic();rows=[]
    for n in [4,5,6]:
        edges=tuple(combinations(range(n),2)); d=len(edges); m=12
        aa=(0,1); bb=(2,3)
        words=[]
        for positions in combinations(range(m),2):
            w=[aa]*m
            for i in positions:w[i]=bb
            words.append(tuple(w))
        assert len(words)==66
        f_count=g_count=forward=reverse=third=0
        for w in words:
            assert evaluate(w,n)==tuple(range(n))
            oldpot=potential(w,n)
            for i in range(m-1):
                if w[i]!=w[i+1]:continue
                for new in edges:
                    if new==w[i]:continue
                    y=w[:i]+(new,new)+w[i+2:]
                    assert evaluate(y,n)==tuple(range(n))
                    if selected(w,i,new,n):
                        forward+=1; delta=potential(y,n)-oldpot
                        assert delta>0
                        f_count+=delta
                        oldindex=components(w,n)[2]
                        if oldindex[w[i][0]] not in (oldindex[new[0]],oldindex[new[1]]):third+=1
                        # Its inverse fragments the joined component and restores
                        # a square internally to the original donor support.
                        assert y[i]==y[i+1]
                        before=components(y,n)[0]
                        after=components(y[:i]+y[i+2:],n)[0]
                        assert len(after)==len(before)+1
                    if selected(y,i,w[i],n):
                        reverse+=1; delta=oldpot-potential(y,n)
                        assert delta>0
                        g_count+=delta
        denom=len(words)*2*(m-1)*d
        f=Fraction(f_count,denom);g=Fraction(g_count,denom)
        sizes=[2,2]+[1]*(n-4); S=sum(a*a*b*b for i,a in enumerate(sizes) for b in sizes[i+1:])
        expected_f=Fraction(10*9,2*m*(m-1))*Fraction(2*S,d)
        expected_g=Fraction(2,m*(m-1)*d)
        assert f==expected_f and g==expected_g,(n,f,g,expected_f,expected_g)
        # Independent literal size of the triple fiber of aa.
        target=evaluate((aa,),n)
        F=sum(evaluate(w,n)==target for w in product(edges,repeat=3))
        assert F==(3*n*n+n-12)//2 and F<=4*d
        transition_ratio=Fraction((m-1)*d,3*(m-2)*F)
        assert transition_ratio>=Fraction(1,12)
        rows.append({'test':'literal_selected_and_reverse_flow','N':n,'m':m,'profile':'10 gates on {0,1}, 2 gates on {2,3}, remaining labels isolated','words':len(words),'forward_directed_transitions':forward,'third_donor_transitions':third,'reverse_directed_transitions':reverse,'weighted_forward':str(f),'weighted_reverse':str(g),'triple_fiber_size':F,'triple_to_pair_edge_ratio_lower_bound':str(transition_ratio),'passed':True})
    meta={'commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'python':platform.python_version(),'dependencies':'standard library','seed':None,'method':'complete literal fixed-profile fibers and all adjacent square refreshes','command':'python3 -B experiments/20261215-120622-gap-frontier/roles/sparse_band/portal_check.py','elapsed_seconds':time.monotonic()-t0}
    with (ROOT/'portal-results.jsonl').open('w') as f:
        f.write(json.dumps({'metadata':meta})+'\n')
        for row in rows:f.write(json.dumps(row)+'\n')
    print(json.dumps({'metadata':meta,'checks':rows},indent=2))

if __name__=='__main__':main()
