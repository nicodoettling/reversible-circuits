#!/usr/bin/env python3
"""Exact tiny bridge controls; ideal DP is deliberately confined to this checker."""
import argparse
from collections import deque
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import subprocess
from candidate_v1 import *


def symbols(d):
    return [(u,c) for u in range(1, 1<<d) for c in range(1, 1<<d) if not parity(u&c)]


def group_model(d):
    ss = symbols(d)
    mats = [gate(s,d) for s in ss]
    gg = [identity(d)]
    index = {gg[0]:0}
    rows = []
    for a in gg:
        row = []
        for b in mats:
            c = multiply(a,b)
            if c not in index:
                index[c] = len(gg)
                gg.append(c)
            row.append(index[c])
        rows.append(row)
    return ss, gg, rows


def endpoint_counts(rows, m):
    hist = [[1]+[0]*(len(rows)-1)]
    for _ in range(m):
        new = [0]*len(rows)
        for g,row in enumerate(rows):
            for h in row:
                new[g] += hist[-1][h]
        hist.append(new)
    return hist


def cyclic_no_repeat_count(rows, m, s):
    # Fix first label0. All transvections are conjugate, so multiply by s.
    states = {(rows[0][0],0):1}
    for _ in range(m-1):
        new = {}
        for (g,last),count in states.items():
            for a,h in enumerate(rows[g]):
                if a != last:
                    new[h,a] = new.get((h,a),0)+count
        states = new
    return s*sum(count for (g,last),count in states.items() if g==0 and last!=0)


def ideal_sample(ss, rows, hist, m, rng):
    word = []
    g = 0
    for left in range(m,0,-1):
        total = hist[left][g]
        pick = rng.randrange(total)
        for a,h in enumerate(rows[g]):
            n = hist[left-1][h]
            if pick < n:
                word.append(ss[a])
                g = h
                break
            pick -= n
    assert g==0
    return word


def check():
    records = []
    for d,lengths in [(2,[2,4,10,12]),(3,[2,4,12,18])]:
        ss,gg,rows = group_model(d)
        hist = endpoint_counts(rows,max(lengths))
        for g in gg:
            f = factor(g)
            assert evaluate(f,d)==g
            assert len(f)==len(rref([row^(1<<i) for i,row in enumerate(g)],d)[1])
        for m in lengths:
            cm = hist[m][0]
            ratio = Fraction(hist[m-2][0]*len(ss)**2,cm)
            assert ratio**(m//2)<=len(gg)
            no_repeat = cyclic_no_repeat_count(rows,m,len(ss))
            exact_a = Fraction(cm-no_repeat,cm)
            pair_prob = Fraction(hist[m-2][0]*len(ss),cm)
            assert exact_a<=min(1,m*pair_prob)
            rec = {'kind':'exact_bridge','d':d,'m':m,'group_size':len(gg),'symbols':len(ss),
                   'identity_count':cm,'cyclic_repeat_probability':str(exact_a),
                   'fixed_adjacent_repeat_probability':str(pair_prob),
                   'even_return_ratio':str(ratio),'factor_all_group_elements':True}
            if m>=2*d+6 or m==2:
                seeded=[]
                for seed in [1401,1402,1403]:
                    rng=random.Random(seed)
                    count=0
                    for _ in range(100):
                        word=sample(d,m,rng)
                        assert len(word)==m and evaluate(word,d)==identity(d)
                        assert cyclic_repeat(word)
                        count+=cyclic_repeat(ideal_sample(ss,rows,hist,m,rng))
                    seeded.append({'seed':seed,'candidate_n':100,'candidate_repeat':100,'ideal_repeat':count})
                rec['seeded']=seeded
            records.append(rec)
    for d in [2,3,4,8]:
        for m in [0,2,2*d+6,2*d*d+2*d+6]:
            for seed in [1401,1402,1403]:
                w=sample(d,m,random.Random(seed),strict=True)
                assert len(w)==m and evaluate(w,d)==identity(d)
                assert not m or cyclic_repeat(w)
        for m in [1,3]:
            try: sample(d,m,random.Random(1))
            except ValueError: pass
            else: raise AssertionError('length accepted unexpectedly')
    records.append({'kind':'boundary_strict_checks','dimensions':[2,3,4,8],'passed':True})
    return records


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',required=True)
    args=parser.parse_args()
    p=Path(args.out)
    assert not p.exists(),'immutable output already exists'
    records=check()
    data={'script':'check_v1.py','python':platform.python_version(),'dependencies':'standard library only',
          'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
          'command':['/usr/bin/python3','-B',__file__,'--out',str(p)],
          'candidate_sha256':hashlib.sha256(Path(__file__).with_name('candidate_v1.py').read_bytes()).hexdigest(),
          'records':records,'status':'complete'}
    temp=p.with_suffix(p.suffix+'.tmp')
    temp.write_text(json.dumps(data,indent=2)+'\n')
    os.replace(temp,p)
    print(json.dumps({'status':'complete','output':str(p),'records':len(records)}))

if __name__=='__main__': main()
