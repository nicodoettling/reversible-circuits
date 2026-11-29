#!/usr/bin/env python3
"""Exact tiny pair fibers/kernels and seeded F2 diagnostics. Checker-only DP."""
from collections import Counter,defaultdict
from fractions import Fraction
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import random
import subprocess
import time
import candidate_v1 as f1
import candidate_v2 as f2
from check_v1 import symbols,group_model,endpoint_counts,ideal_sample


def brute_pairs(d):
    ss=symbols(d)
    fibers=defaultdict(list)
    for a in ss:
        for b in ss:
            fibers[f1.multiply(f1.gate(a,d),f1.gate(b,d))].append((a,b))
    return ss,fibers


def expand_description(h,d,ss):
    kind,data=f2.pair_fiber_description(h)
    if kind=='identity': return [(a,a) for a in ss]
    if kind=='rank_two': return data
    if kind=='empty': return []
    w,f=data
    first=[((w,c),(w,c^f)) for c in range(1,1<<d) if c!=f and not f1.parity(w&c)]
    second=[((u,f),(u^w,f)) for u in range(1,1<<d) if u!=w and not f1.parity(f&u)]
    return first+second


def pair_checks(d):
    ss,fibers=brute_pairs(d)
    cases=Counter()
    for h,expected in fibers.items():
        kind,_=f2.pair_fiber_description(h)
        actual=expand_description(h,d,ss)
        assert len(actual)==len(set(actual))
        assert set(actual)==set(expected)
        cases[kind]+=1
        for a,b in expected:
            assert f1.gate(f2.conjugate_by_gate(a,b),d)==f1.multiply(f1.multiply(f1.gate(b,d),f1.gate(a,d)),f1.gate(b,d))
        for seed in [1401,1402,1403]:
            a,b=expected[0]
            got=f2.refresh_pair(a,b,d,random.Random(seed))
            assert got in expected
    return {'kind':'exact_pairs','d':d,'symbols':len(ss),'ordered_pairs':len(ss)**2,
            'reachable_endpoints':len(fibers),'endpoint_cases':dict(cases),'passed':True},ss,fibers


def tiny_kernel(d,m,ss,fibers):
    words=[]
    # Enumeration is checker-only; these dimensions/lengths are frozen tiny.
    for prefix in itertools.product(ss,repeat=m-2):
        h=f1.inverse(f1.evaluate(prefix,d))
        for tail in fibers.get(h,[]):
            words.append(prefix+tail)
    index={w:i for i,w in enumerate(words)}
    assert len(index)==len(words)
    kernel=[]
    choose=m*(m-1)//2
    for wi,w in enumerate(words):
        row=defaultdict(Fraction)
        row[wi]+=Fraction(1,2)
        for i in range(m):
            for j in range(i+1,m):
                z=f2.transport(w,i,j)
                assert tuple(f2.inverse_transport(z,i,j))==w
                assert f1.evaluate(z,d)==f1.identity(d)
                h=f1.multiply(f1.gate(z[i],d),f1.gate(z[i+1],d))
                for a,b in fibers[h]:
                    y=list(z)
                    y[i],y[i+1]=a,b
                    y=tuple(f2.inverse_transport(y,i,j))
                    row[index[y]]+=Fraction(1,2*choose*len(fibers[h]))
        assert sum(row.values())==1
        kernel.append(dict(row))
    for i,row in enumerate(kernel):
        for j,p in row.items():
            assert kernel[j].get(i,0)==p
    unseen=set(range(len(words)))
    sizes=[]
    while unseen:
        reached={unseen.pop()}
        todo=list(reached)
        for i in todo:
            for j in kernel[i]:
                if j not in reached:
                    reached.add(j)
                    unseen.discard(j)
                    todo.append(j)
        sizes.append(len(reached))
    return {'kind':'exact_kernel','d':d,'m':m,'identity_words':len(words),
            'directed_nonzero_entries':sum(map(len,kernel)),
            'component_sizes':sorted(sizes),'row_sums_one':True,'symmetric':True,
            'transport_product_and_inverse':True}


def feature(w,d):
    m=len(w)
    prefix=f1.evaluate(w[:m//2],d)
    counts=Counter(w)
    return {'cyclic_repeat':int(f1.cyclic_repeat(w)),
            'cyclic_equal_count':sum(w[i]==w[(i+1)%m] for i in range(m)),
            'cyclic_equal_u':sum(w[i][0]==w[(i+1)%m][0] for i in range(m)),
            'cyclic_equal_c':sum(w[i][1]==w[(i+1)%m][1] for i in range(m)),
            'all_pair_label_collisions':sum(n*(n-1)//2 for n in counts.values()),
            'maximum_label_multiplicity':max(counts.values()),
            'midpoint_rank':f2.rank(tuple(row^(1<<i) for i,row in enumerate(prefix))),
            'u_span_rank':len(f1.rref([u for u,c in w],d)[1]),
            'c_span_rank':len(f1.rref([c for u,c in w],d)[1]),
            'first_label':list(w[0]),
            'window_ranks':{str(r):[f2.rank(tuple(row^(1<<i) for i,row in enumerate(f1.evaluate(w[j:j+r],d)))) for j in range(m-r+1)] for r in [2,3,4]}}


def simulations():
    out=[]
    for d,m,n in [(2,10,20),(3,12,20),(4,14,4)]:
        if d<=3:
            ss,gg,rows=group_model(d)
            hist=endpoint_counts(rows,m)
        for seed in [1401,1402,1403]:
            rng=random.Random(seed)
            observed=[]
            ideal=[]
            encoded=[]
            for _ in range(n):
                w=f2.sample(d,m,rng)
                assert len(w)==m and f1.evaluate(w,d)==f1.identity(d)
                observed.append(feature(w,d))
                encoded.append(tuple(w))
                if d<=3:
                    ideal.append(feature(ideal_sample(ss,rows,hist,m,rng),d))
            out.append({'kind':'seeded_diagnostics','d':d,'m':m,'n':n,'seed':seed,
                        'steps':d*d*m*m,'candidate':observed,'ideal_reference':ideal,
                        'whole_word_repeats':n-len(set(encoded)),'identity_and_length':True})
    for d in [2,3,4]:
        for m in [0,2,2*d+6]:
            w=f2.sample(d,m,random.Random(1401),strict=True)
            assert len(w)==m and f1.evaluate(w,d)==f1.identity(d)
    out.append({'kind':'strict_boundary_checks','passed':True,'dimensions':[2,3,4]})
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',required=True)
    args=parser.parse_args()
    p=Path(args.out)
    assert not p.exists(),'immutable output exists'
    started=time.monotonic()
    rec=[]
    for d,ms in [(2,[4]),(3,[3,4]),(4,[])]:
        result,ss,fibers=pair_checks(d)
        rec.append(result)
        for m in ms:
            rec.append(tiny_kernel(d,m,ss,fibers))
    rec+=simulations()
    data={'status':'complete','script':'check_v2.py','python':platform.python_version(),
          'dependencies':'standard library only','elapsed_seconds':time.monotonic()-started,
          'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
          'command':['/usr/bin/python3','-B',__file__,'--out',str(p)],
          'candidate_sha256':hashlib.sha256(Path(__file__).with_name('candidate_v2.py').read_bytes()).hexdigest(),
          'records':rec}
    tmp=p.with_suffix(p.suffix+'.tmp')
    tmp.write_text(json.dumps(data,indent=2)+'\n')
    os.replace(tmp,p)
    print(json.dumps({'status':'complete','output':str(p),'records':len(rec),'elapsed_seconds':data['elapsed_seconds']}))

if __name__=='__main__': main()
