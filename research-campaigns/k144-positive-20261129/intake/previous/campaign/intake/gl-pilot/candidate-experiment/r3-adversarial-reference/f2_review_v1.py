#!/usr/bin/python3
"""Exact matched diagnostics from frozen F2 data and fresh small path checks."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction
import hashlib
import importlib.util
import itertools
import json
import os
from pathlib import Path
import platform
import random
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
CAMPAIGN=ROOT.parent

def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

B=module('blind_ref',ROOT/'blind_reference_v1.py')
N=module('nonblind_helpers',ROOT/'nonblind_checks_v1.py')
F=N.F
sys.modules['candidate_v1']=F
F2=module('f2_frozen',CAMPAIGN/'r1-fixed-candidate/candidate_v2.py')


def ranks(dp,group,inv,eid,d,m,r):
    hist=Counter()
    for i,g in enumerate(group):
        k=B.rank([x^y for x,y in zip(g,B.identity(d))],d)
        hist[k]+=dp[r][i]*dp[m-r][inv[i]]
    assert sum(hist.values())==dp[m][eid]
    return hist


def subspaces(d):
    seen={frozenset([0])};todo=list(seen)
    for space in todo:
        for v in range(1,1<<d):
            nxt=frozenset(set(space)|{x^v for x in space})
            if nxt not in seen:seen.add(nxt);todo.append(nxt)
    return sorted(seen,key=lambda x:(len(x),sorted(x)))


def exact_reference(d,m):
    labels,syms,group,index,eid,tr,inv=B.build(d)
    dp=B.endpoint_dp(tr,eid,m);total=dp[m][eid];s=len(labels)
    pair=Fraction(s*dp[m-2][eid],total)
    first=tr[eid][0]
    state={(first,0):1}
    for _ in range(m-1):
        nxt=Counter()
        for (g,last),count in state.items():
            for a,h in enumerate(tr[g]):
                if a!=last:nxt[h,a]+=count
        state=nxt
    avoid=s*sum(count for (g,last),count in state.items() if g==eid and last!=0)
    means={'cyclic_repeat':Fraction(total-avoid,total),
           'cyclic_equal_count':m*pair,
           'all_pair_label_collisions':Fraction(m*(m-1),2)*pair}
    for coord,name in [(0,'cyclic_equal_u'),(1,'cyclic_equal_c')]:
        count=0
        for a,la in enumerate(labels):
            for b,lb in enumerate(labels):
                if la[coord]==lb[coord]:
                    h=tr[tr[eid][a]][b]
                    count+=dp[m-2][inv[h]]
        means[name]=m*Fraction(count,total)
    distributions={}
    for r in set([m//2,2,3,4]):
        hist=ranks(dp,group,inv,eid,d,m,r)
        mean=Fraction(sum(k*v for k,v in hist.items()),total)
        distributions['product_rank_length_'+str(r)]=dict(hist)
        if r==m//2:means['midpoint_rank']=mean
        if r in (2,3,4):means['window_rank_'+str(r)]=mean
    spaces=subspaces(d)
    for coord,name in [(0,'u_span_rank'),(1,'c_span_rank')]:
        exact={};hist=Counter()
        for space in spaces:
            allowed=[a for a,label in enumerate(labels) if label[coord] in space]
            count=B.endpoint_dp(tr,eid,m,allowed)[m][eid]
            count-=sum(v for smaller,v in exact.items() if smaller<space)
            assert count>=0
            exact[space]=count
            hist[len(space).bit_length()-1]+=count
        assert sum(hist.values())==total
        distributions[name]=dict(hist)
        means[name]=Fraction(sum(k*v for k,v in hist.items()),total)
    assert means['u_span_rank']==means['c_span_rank']
    return {'d':d,'m':m,'identity_count':total,'library_size':s,
            'means':{k:str(v) for k,v in means.items()},'counts':distributions,
            'cyclic_no_equal_count':avoid,'specified_two_positions_equal_probability':str(pair),
            'subspace_count':len(spaces),'labels':labels}


def feature_mean(records,name):
    if name.startswith('window_rank_'):
        key=name.rsplit('_',1)[1]
        return sum(Fraction(sum(r['window_ranks'][key]),len(r['window_ranks'][key])) for r in records)/len(records)
    return Fraction(sum(r[name] for r in records),len(records))


def aggregate(source,references):
    out=[]
    for record in source['records']:
        if record['kind']!='seeded_diagnostics':continue
        d,m,n=record['d'],record['m'],record['n']
        row={'d':d,'m':m,'seed':record['seed'],'n':n,'steps':record['steps'],
             'whole_word_repeats':record['whole_word_repeats'],'identity_and_length':record['identity_and_length']}
        if d>3:
            row['scope']='correctness only; no matched reference'
            row['candidate_means']={name:str(feature_mean(record['candidate'],name)) for name in ['cyclic_repeat','cyclic_equal_count','all_pair_label_collisions','midpoint_rank','u_span_rank','c_span_rank']}
        else:
            ref=references[(d,m)];stats={}
            for name,q in ref['means'].items():
                exact=Fraction(q);obs=feature_mean(record['candidate'],name);ide=feature_mean(record['ideal_reference'],name)
                stats[name]={'exact_target_mean':str(exact),'candidate_mean':str(obs),'candidate_minus_target':str(obs-exact),
                             'ideal_empirical_mean':str(ide),'ideal_empirical_minus_target':str(ide-exact)}
            row['matched_statistics']=stats
            row['maximum_label_multiplicity_unreferenced']={'candidate_mean':str(feature_mean(record['candidate'],'maximum_label_multiplicity')),
                'ideal_empirical_mean':str(feature_mean(record['ideal_reference'],'maximum_label_multiplicity'))}
            first=Counter(tuple(r['first_label']) for r in record['candidate'])
            row['first_label_counts']={str(label):first[tuple(label)] for label in ref['labels']}
            row['first_label_L1_empirical_deviation_from_uniform']=str(sum(abs(Fraction(first[tuple(label)],n)-Fraction(1,ref['library_size'])) for label in ref['labels']))
            C=ref['identity_count']
            row['target_expected_whole_word_repeats']=str(Fraction(n)-C*(1-(1-Fraction(1,C))**n))
        out.append(row)
    return out


def pair_checks():
    out=[]
    for d in (3,4,5):
        labels=[(u,c) for u in range(1,1<<d) for c in range(1,1<<d) if not B.parity(u&c)]
        mats={label:B.transvection(d,*label) for label in labels}
        lookup={g:label for label,g in mats.items()}
        pairs=[((1,2),(1,2)),((1,2),(1,4)),((1,2),(2,1)),((1,2),(2,4)),((2,4),(1,2))]
        if d>=4:pairs.append(((1,4),(2,8)))
        for a,b in pairs:
            h=B.mul(mats[a],mats[b])
            expected=[]
            for x in labels:
                y=lookup.get(B.mul(mats[x],h))
                if y is not None:expected.append((x,y))
            kind,data=F2.pair_fiber_description(N.transpose(h))
            if kind=='identity':actual=[(x,x) for x in labels]
            elif kind=='rank_two':actual=data
            elif kind=='transvection':
                w,f=data
                actual=[((w,c),(w,c^f)) for c in range(1,1<<d) if c!=f and not B.parity(w&c)]
                actual += [((u,f),(u^w,f)) for u in range(1,1<<d) if u!=w and not B.parity(f&u)]
            else:actual=[]
            assert set(expected)==set(actual) and len(actual)==len(set(actual))
            out.append({'d':d,'input_pair':[a,b],'kind':kind,'fiber_count':len(actual),'library_count':len(labels)})
    return out


def transport_checks():
    out=[]
    for seed in (1403,1417,1429):
        rng=random.Random(seed)
        d=4;m=9
        labels=[(u,c) for u in range(1,16) for c in range(1,16) if not B.parity(u&c)]
        mats={x:B.transvection(d,*x) for x in labels};by_matrix={g:x for x,g in mats.items()}
        word=[rng.choice(labels) for _ in range(m)]
        for i,j in [(0,8),(1,7),(7,8)]:
            own=list(word)
            for k in range(j-1,i,-1):
                a,b=own[k:k+2]
                own[k:k+2]=[b,by_matrix[B.mul(B.mul(mats[b],mats[a]),mats[b])]]
            actual=F2.transport(word,i,j)
            assert actual==own and F2.inverse_transport(actual,i,j)==word
            assert N.evaluate(d,actual)==N.evaluate(d,word)
        out.append({'seed':seed,'d':d,'m':m,'position_pairs':[[0,8],[1,7],[7,8]],'original_product_is_identity':N.evaluate(d,word)==B.identity(d)})
    # F1 initialization completes, then the very first nonlazy F2 position draw exhausts.
    tape=N.Tape([0]*12+[1,2,4,0]+[1],tail='max')
    word=F2.sample(3,12,tape,True)
    assert word==[(1,2)]*12 and N.evaluate(3,word)==B.identity(3)
    out.append({'forced_path':'strict_first_step_index_exhaustion','getrandbits_calls':tape.pos,'head':tape.head,'tail':tape.tail,'word':word})
    tape=N.Tape([0]+[2]*9)
    try:F2.refresh_pair((1,2),(1,4),3,tape,cap=9)
    except F.RandomnessExhausted:pass
    else:raise AssertionError('rank-one exclusion cap did not fire')
    out.append({'forced_path':'rank_one_exclusion_exhaustion','getrandbits_calls':tape.pos,'head':tape.head})
    tape=N.Tape(tail='max')
    try:F2.refresh_pair((1,2),(2,1),3,tape,cap=9)
    except F.RandomnessExhausted:pass
    else:raise AssertionError('rank-two integer cap did not fire')
    out.append({'forced_path':'rank_two_integer_exhaustion','getrandbits_calls':tape.pos,'tail':tape.tail})
    return out


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    expected='eb7659eca38610035c1edc59ac96b7cca00b185d540e3100f45b1ae29d9749f1'
    path=CAMPAIGN/'r1-fixed-candidate/candidate_v2.py'
    assert N.sha(path)==expected
    start=time.monotonic();source_path=CAMPAIGN/'r1-fixed-candidate/results-v2.json'
    source=json.loads(source_path.read_text())
    refs={(d,m):exact_reference(d,m) for d,m in [(2,10),(3,12)]}
    data={'schema':'r3-f2-review-v1','candidate_sha256':expected,'source_results_sha256':N.sha(source_path),
      'script_sha256':N.sha(__file__),'python':platform.python_version(),'dependencies':'standard library only',
      'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
      'scope':'exact small references, raw per-seed effect sizes and fresh correctness checks; no security or mixing inference',
      'references':list(refs.values()),'per_seed_effects':aggregate(source,refs),
      'fresh_pair_fibers':pair_checks(),'fresh_transport_and_fallback':transport_checks()}
    assert N.sha(path)==expected
    data['elapsed_seconds']=time.monotonic()-start
    N.atomic(args.output,data)
    print(json.dumps({'complete':True,'elapsed_seconds':data['elapsed_seconds'],'output':args.output,'matched_seed_rows':6,'unreferenced_d4_seed_rows':3,'fresh_pair_cases':len(data['fresh_pair_fibers'])}))

if __name__=='__main__':main()
