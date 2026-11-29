#!/usr/bin/python3
"""Independent GF(2) endpoint and restricted-language references; no project imports."""
import argparse
from collections import Counter, deque
from fractions import Fraction
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import subprocess
import time


def atomic_json(path, value):
    path = Path(path)
    tmp = path.with_name(path.name + '.tmp-' + str(os.getpid()))
    tmp.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')
    os.replace(tmp, path)


def parity(x):
    return x.bit_count() & 1


def identity(d):
    return tuple(1 << i for i in range(d))


def act(a, v):
    # Matrices are tuples of COLUMN vectors.
    z = 0
    for j, col in enumerate(a):
        if (v >> j) & 1:
            z ^= col
    return z


def mul(a, b):
    # a*b applies b first.
    return tuple(act(a, col) for col in b)


def rank(vectors, d):
    basis = [0] * d
    for v in vectors:
        while v:
            j = v.bit_length() - 1
            if basis[j]:
                v ^= basis[j]
            else:
                basis[j] = v
                break
    return sum(bool(x) for x in basis)


def transvection(d, u, c):
    assert u and c and parity(u & c) == 0
    return tuple((1 << j) ^ (u if ((c >> j) & 1) else 0) for j in range(d))


def build(d):
    ident = identity(d)
    labels = [(u,c) for u in range(1,1<<d) for c in range(1,1<<d) if not parity(u&c)]
    symbols = [transvection(d,u,c) for u,c in labels]
    assert len(symbols) == (2**d-1)*(2**(d-1)-1)
    assert len(set(symbols)) == len(symbols)
    assert all(mul(a,a) == ident and a != ident for a in symbols)
    # Enumerate invertible matrices independently of generator closure.
    group = [a for a in itertools.product(range(1<<d), repeat=d) if rank(a,d) == d]
    index = {a:i for i,a in enumerate(group)}
    eid = index[ident]
    transitions = [[index[mul(a,s)] for s in symbols] for a in group]
    reached = {eid}
    pending = deque([eid])
    while pending:
        i = pending.popleft()
        for j in transitions[i]:
            if j not in reached:
                reached.add(j)
                pending.append(j)
    assert len(reached) == len(group)
    for a in group:
        for b in symbols:
            for v in range(1<<d):
                assert act(mul(a,b),v) == act(a,act(b,v))
    inverse = [next(j for j,b in enumerate(group) if mul(a,b)==ident) for a in group]
    return labels, symbols, group, index, eid, transitions, inverse


def endpoint_dp(transitions, eid, steps, allowed=None):
    allowed = range(len(transitions[0])) if allowed is None else allowed
    result = [[0]*len(transitions)]
    result[0][eid] = 1
    for _ in range(steps):
        nxt = [0]*len(transitions)
        for i,n in enumerate(result[-1]):
            if n:
                for a in allowed:
                    nxt[transitions[i][a]] += n
        result.append(nxt)
    return result


def avoid_adjacent_dp(transitions,eid,steps):
    state = {(eid,-1):1}
    counts = [1]
    for _ in range(steps):
        nxt = Counter()
        for (i,last),n in state.items():
            for a,j in enumerate(transitions[i]):
                if a != last:
                    nxt[j,a] += n
        state = nxt
        counts.append(sum(n for (i,last),n in state.items() if i==eid))
    return counts


def ratio(n,d):
    return str(Fraction(n,d)) if d else None


def run(d,steps):
    labels,symbols,group,index,eid,tr,inv = build(d)
    dp = endpoint_dp(tr,eid,steps)
    s = len(symbols)
    counts = [row[eid] for row in dp]
    no_adj = avoid_adjacent_dp(tr,eid,steps)
    # Coordinate v=e_1 and hyperplane c_0=e_1* are fixed in advance.
    fixed_allowed = [a for a,(u,c) in enumerate(labels) if not parity(c&1)]
    image_allowed = [a for a,(u,c) in enumerate(labels) if not parity(u&1)]
    fixed_dp = endpoint_dp(tr,eid,steps,fixed_allowed)
    image_dp = endpoint_dp(tr,eid,steps,image_allowed)
    assert [r[eid] for r in fixed_dp] == [r[eid] for r in image_dp]
    rows = []
    for m,total in enumerate(counts):
        assert sum(dp[m]) == s**m
        record = {'m':m,'identity_word_count':total,'iid_return_probability':ratio(total,s**m),
                  'no_adjacent_equal_count':no_adj[m],
                  'has_adjacent_equal_probability':ratio(total-no_adj[m],total),
                  'fixed_vector_e1_count':fixed_dp[m][eid],
                  'image_hyperplane_e1_count':image_dp[m][eid],
                  'fixed_vector_e1_probability':ratio(fixed_dp[m][eid],total)}
        if m>=2:
            record['first_two_equal_count'] = s*counts[m-2]
            record['first_two_equal_probability'] = ratio(s*counts[m-2],total)
        if m%2==0:
            record['palindrome_count'] = s**(m//2)
            record['palindrome_probability'] = ratio(s**(m//2),total)
            record['adjacent_pair_word_probability'] = ratio(s**(m//2),total)
        split = m//2
        record['midpoint_identity_probability'] = ratio(counts[split]*counts[m-split],total)
        rank_hist = Counter()
        fixed_hist = Counter()
        for g,a in enumerate(group):
            mass = dp[split][g] * dp[m-split][inv[g]]
            r = rank([x^y for x,y in zip(a,identity(d))],d)
            rank_hist[r] += mass
            fixed_hist[2**(d-r)] += mass
        assert sum(rank_hist.values()) == total
        record['midpoint_rank_g_minus_I_counts'] = dict(rank_hist)
        record['midpoint_number_fixed_vectors_counts'] = dict(fixed_hist)
        record['expected_prefix_identity_returns_excluding_endpoints'] = ratio(sum(counts[l]*counts[m-l] for l in range(1,m)),total)
        rows.append(record)
    # GL2~S3 independent representation check and tiny exhaustive reference.
    tiny = None
    if d==2:
        permutations = {a:tuple(act(a,v) for v in (1,2,3)) for a in group}
        assert len(set(permutations.values())) == 6
        assert all(sum(act(a,v)!=v for v in (1,2,3))==2 for a in symbols)
        words = []
        for w in itertools.product(range(s),repeat=4):
            p = eid
            for a in w:
                p = tr[p][a]
            if p==eid:
                words.append(w)
        assert len(words)==counts[4]==27
        assert sum(all(w[j]!=w[j+1] for j in range(3)) for w in words)==no_adj[4]
        tiny = {'literal_word_total':81,'identity_count':len(words),'identity_words_symbol_indices':words}
    if d==3:
        assert counts[3] == 84
        assert all(counts[m]>0 for m in range(2,steps+1))
    assert counts[2] == s
    assert all(dp[m][g] == dp[m][inv[g]] for m in range(steps+1) for g in range(len(group)))
    return {'d':d,'library_size':s,'group_order':len(group),'steps':steps,
            'labels':labels,'group_matrices_columns':group,'endpoint_counts':dp,
            'identity_index':eid,'rows':rows,'tiny_crosscheck':tiny,
            'checks':{'symbol_involutions':True,'label_uniqueness':True,'generator_closure':True,
                      'composition_action':True,'total_count_normalization':True,'inverse_symmetry':True,
                      'prefix_normalization':True,'fixed_image_duality':True}}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    start=time.monotonic()
    payload={'schema':'r3-blind-reference-v1','target':'U_d,m exact uniform identity symbol words',
             'composition':'column matrices; a*b applies b first', 'seed':None,
             'python':platform.python_version(),'dependencies':'standard library only',
             'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
             'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'references':[run(2,12),run(3,12)]}
    payload['elapsed_seconds']=time.monotonic()-start
    atomic_json(args.output,payload)
    print(json.dumps({'complete':True,'output':args.output,'seconds':payload['elapsed_seconds'],
                     'counts':{x['d']:[r['identity_word_count'] for r in x['rows']] for x in payload['references']}}))

if __name__=='__main__':
    main()
