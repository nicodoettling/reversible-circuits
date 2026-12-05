"""Exact null law for odd gate multiplicities, independent of sampler code."""
import itertools
import json
import math
from collections import Counter
from pathlib import Path
import platform

from audit import alphabet, evaluate

HERE = Path(__file__).resolve().parent


def null_counts(d, m):
    # Number of d-ary words having j odd symbol counts. Each extension toggles
    # one of the j odd labels or one of the d-j even labels.
    counts = [1] + [0]*d
    for _ in range(m):
        new = [0]*(d+1)
        for j, count in enumerate(counts):
            if j:
                new[j-1] += j*count
            if j < d:
                new[j+1] += (d-j)*count
        counts = new
    assert sum(counts) == d**m
    return counts


def moments(d, m):
    q = (1-2/d)**m
    mean = d*(1-q)/2
    variance = d*(1-q*q)/4 + d*(d-1)*((1-4/d)**m-q*q)/4
    return mean, max(0, variance)


def wilson(hits, total):
    z = 1.959963984540054
    p = hits/total
    den = 1+z*z/total
    center = (p+z*z/(2*total))/den
    radius = z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
    return [center-radius, center+radius]


def scalar_zero_law(n, m):
    # Independent full-state recurrence, rather than the theory role's
    # Hamming-weight reduction. Used only at the small diagnostic dimensions.
    gates=alphabet(n)
    transitions=[[evaluate(gates,[g],x) for g in range(len(gates))]
                 for x in range(1<<n)]
    counts=[1]+[0]*((1<<n)-1)
    for _ in range(m):
        after=[0]*(1<<n)
        for x,count in enumerate(counts):
            for y in transitions[x]:
                after[y]+=count
        counts=after
    assert sum(counts)==len(gates)**m
    return counts[0]/len(gates)**m


def main():
    exhaustive = 0
    for d in (2,3,4):
        for m in range(7):
            actual = Counter(sum(v%2 for v in Counter(w).values())
                             for w in itertools.product(range(d), repeat=m))
            expected = null_counts(d,m)
            assert all(actual[j] == c for j,c in enumerate(expected))
            exhaustive += d**m
            mean, variance = moments(d,m)
            exact_mean = sum(j*c for j,c in enumerate(expected))/d**m
            exact_var = sum((j-exact_mean)**2*c for j,c in enumerate(expected))/d**m
            assert abs(mean-exact_mean)<1e-10 and abs(variance-exact_var)<1e-10
    output = dict(python=platform.python_version(), dependencies='standard library',
                  command='python3 -B experiments/20261205-public-rewrite-code-attack/null_statistics.py',
                  exact_small_words=exhaustive, records=[])
    theory=json.loads((HERE/'roles/theory/null-odd-count.json').read_text())
    # Each cutoff is fixed by the corresponding separate training set; n6
    # uses pilot-n6-models.json, frozen before its heldout examples.
    for n, cutoff in ((4,10),(5,16),(6,22)):
        m=2*n*n
        d=(n**3-n**2+2*n)//2
        counts=null_counts(d,m)
        numerator=sum(counts[:cutoff+1])
        denominator=d**m
        mean,variance=moments(d,m)
        row=dict(n=n,m=m,d=d,threshold=cutoff,
                 null_mean=mean,null_variance=variance,
                 null_acceptance=numerator/denominator,
                 null_acceptance_numerator=str(numerator),
                 null_acceptance_denominator=str(denominator))
        row['scalar_zero_fixed_probability']=scalar_zero_law(n,m)
        theory_zero=next(r['zero_fixed_probability'] for r in theory['rows'] if r['n']==n)
        assert abs(row['scalar_zero_fixed_probability']-theory_zero)<1e-14
        for run in ('main','confirm','pilot'):
            p=HERE/f'roles/empirical/{run}-n{n}.jsonl'
            if not p.exists():continue
            raw=[json.loads(line) for line in p.read_text().splitlines()]
            planted=[r for r in raw if r['label']==1 and r['split']!='train']
            if not planted:continue
            # Recompute the public statistic directly from the saved gate list.
            hits=sum(sum(v%2 for v in Counter(r['word']).values())<=cutoff for r in planted)
            interval=wilson(hits,len(planted))
            row[run]=dict(planted_hits=hits,planted_total=len(planted),
                          planted_acceptance=hits/len(planted),
                          planted_wilson95=interval,
                          acceptance_gap=hits/len(planted)-row['null_acceptance'],
                          balanced_accuracy=(hits/len(planted)+1-row['null_acceptance'])/2,
                          balanced_accuracy_interval=[(v+1-row['null_acceptance'])/2 for v in interval])
        output['records'].append(row)
    (HERE/'null-results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({**output,'records':[{k:v for k,v in r.items() if not k.endswith(('numerator','denominator'))} for r in output['records']]}))


if __name__=='__main__':main()
