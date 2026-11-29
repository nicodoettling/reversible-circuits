"""Exact transport and rank-score controls on an actual M1 subgroup slice."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
import platform

import temporal_v1 as t


def summarize():
    s,m = 15,6
    a,b,c = (t.lit.ID[0,i,j,"I"] for i,j in ((0,1),(1,2),(0,2)))
    table = t.Hecke(s,(c,),(a,b,c))
    d = ((a,a),(b,b),(c,c),(a,b,a,b,c),(c,b,a,b,a))
    histories = t.Histories(table,d,m)
    ideal = defaultdict(list)
    for w in product((a,b,c),repeat=m):
        g = next((j for j,rep in enumerate(table.reps) if t.c.short.identity(s,w+rep[::-1])),None)
        if g is not None:
            row,k = table.encode(w)
            assert table.multiply[table.reference_product(row)][k]==g
            ideal[g,row].append(w)
    for (g,row),words in ideal.items():
        recovered = [table.fiber(row,g,rank=ix) for ix in range(len(words))]
        assert all(total==len(words) for _,total in recovered)
        assert {w for w,_ in recovered}==set(words)
    proposed = Counter()
    word_hist = Counter()
    for rank in range(histories.open[m]):
        w,g = histories.unrank(rank)
        row,k = table.encode(w)
        assert w in ideal[g,row]
        proposed[g,row] += 1
        word_hist[w] += 1
    assert max(word_hist.values())>1

    # Each 2-row configuration's probability is proportional to the product
    # of counts; both endpoint rows must have the same offset in C2.
    qweights,pweights = {},{}
    for h in range(2):
        rows = [r for g,r in ideal if g==h]
        for r1,r2 in product(rows,repeat=2):
            key = (h,r1,r2)
            qweights[key] = len(ideal[h,r1])*len(ideal[h,r2])
            pweights[key] = proposed[h,r1]*proposed[h,r2]
    zq,zp=sum(qweights.values()),sum(pweights.values())
    q={i:Fraction(n,zq) for i,n in qweights.items()}
    p={i:Fraction(n,zp) for i,n in pweights.items()}
    tv = sum(abs(q[i]-p[i]) for i in q)/2
    score_mass = defaultdict(lambda:[Fraction(),Fraction()])
    for i in q:
        r=Fraction(pweights[i],qweights[i])
        score_mass[r][0] += p[i]
        score_mass[r][1] += q[i]
    gap,below = Fraction(-1,2),Fraction()
    for r,(pm,qm) in sorted(score_mass.items()):
        gap += pm*(below+qm/2)
        below += qm
    assert gap>=tv/2 and below==1
    return dict(s=s,m=m,python=platform.python_version(),alphabet=[a,b,c],
                J_order=len(table.reps),group="actual UT3(F2) constant I slice",
                q_return_to_J_words=sum(len(x) for x in ideal.values()),
                q_return_to_identity_words=sum(len(x) for (h,r),x in ideal.items() if h==0),
                true_temporal_fibers=len(ideal),distinct_planted_words=len(word_hist),
                open_polygon_histories=histories.open[m],peak_history_word_multiplicity=max(word_hist.values()),
                joint_bulk_configurations=zq,joint_real_histories=zp,
                bulk_fixed_matching_probability=str(sum(v for key,v in q.items() if key[0]==0)),
                real_fixed_matching_probability=str(sum(v for key,v in p.items() if key[0]==0)),
                total_variation=str(tv),score_test_advantage=str(gap),score_levels=len(score_mass))

if __name__=="__main__":
    print(json.dumps(summarize(),indent=2,sort_keys=True))
