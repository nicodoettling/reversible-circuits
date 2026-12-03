"""Exact random-square coupling diagnostics; not an asymptotic proof."""
import argparse
from collections import Counter
from fractions import Fraction
import itertools
import json
import platform
import subprocess


def swap(p, a):
    q = list(p)
    i, j = a
    q[i], q[j] = q[j], q[i]
    return tuple(q)


def partition(n, lower=1):
    if n == 0:
        yield ()
    for k in range(lower, n + 1):
        for rest in partition(n-k, k):
            yield (k,) + rest


def representative(parts):
    q = []
    start = 0
    for k in parts:
        q.extend(range(start+1, start+k))
        q.append(start)
        start += k
    return tuple(q)


def cycle_type(q):
    seen = set()
    cycles = []
    for i in range(len(q)):
        if i not in seen:
            k, j = 0, i
            while j not in seen:
                seen.add(j)
                k += 1
                j = q[j]
            cycles.append(k)
    return tuple(sorted(cycles))


def outcomes(p, q, a, transpositions):
    """Integer multiplicities among the N^2 reference-compatible triples."""
    n, d = len(p), len(transpositions)
    out = Counter()
    for u, v in (a, a[::-1]):
        label = p[u]
        pos = q.index(label)
        if pos == v:
            for eta in transpositions:
                out[swap(q, eta)] += 1
        else:
            out[swap(q, (pos, v))] += d
    for j in range(n):
        pos = q.index(p[j])
        out[swap(q, a if pos == j else (pos, j))] += 1
    assert sum(out.values()) == n*n
    return out


def run(n, full):
    e = tuple(range(n))
    ts = list(itertools.combinations(range(n), 2))
    cases = [parts for parts in partition(n) if (n-len(parts)) % 2 == 0 and n-len(parts)>0]
    for parts in cases:
        q = representative(parts)
        dist = n-len(parts)
        moved = sum(k for k in parts if k>1)
        counts = Counter()
        worst = None
        event_count = 0
        for a in ts:
            pa = swap(e, a)
            sub = Counter()
            for q1, w1 in outcomes(e, q, a, ts).items():
                for q2, w2 in outcomes(pa, q1, a, ts).items():
                    sub[cycle_type(q2)] += w1*w2
            assert sum(sub.values()) == n**4
            assert all(n-len(t)<=dist for t in sub)
            progress = sum(v for t, v in sub.items() if n-len(t)<dist)
            worst = progress if worst is None else min(worst, progress)
            counts.update(sub)
            # A separate, explicitly successful instruction event:
            # first reference fallback at a misplaced label; second ordinary
            # correction at an endpoint of a still misplaced in the other deck.
            for i in range(n):
                pos = q.index(i)
                if pos == i:
                    continue
                q1 = swap(q, (pos, i))
                assert n-len(cycle_type(q1)) == dist-1
                for j in a:
                    pos2 = q1.index(j)
                    if pos2 != j:
                        q2 = swap(q1, (pos2,j))
                        assert n-len(cycle_type(q2)) == dist-2
                        event_count += len(ts)
        den = len(ts)*n**4
        expected_event = Fraction((n-1)*(moved*(moved-1)-2*parts.count(2)), n**4)
        assert Fraction(event_count,den) == expected_event
        actual_progress = Fraction(sum(v for t,v in counts.items() if n-len(t)<dist),den)
        assert actual_progress >= expected_event >= Fraction(dist*dist,2*n**3)
        h_drift = sum(v*(moved-sum(k for k in t if k>1)) for t,v in counts.items())
        d_drift = sum(v*(dist-(n-len(t))) for t,v in counts.items())
        row = dict(check="random_square", N=n, cycle_type=parts,
                   min_prescribed_progress=str(Fraction(worst,n**4)),
                   hamming_drift=str(Fraction(h_drift,den)),
                   distance_drift=str(Fraction(d_drift,den)),
                   averaged_progress=str(actual_progress),
                   explicit_event_probability=str(expected_event),
                   scaled_hamming_contraction=str(Fraction(h_drift*n*n,den*moved)))
        if full:
            row['transitions'] = {','.join(map(str,t)):str(Fraction(v,den)) for t,v in sorted(counts.items())}
        print(json.dumps(row,sort_keys=True), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-n',type=int,default=8)
    ap.add_argument('--full',action='store_true')
    args = ap.parse_args()
    print(json.dumps(dict(check="environment",python=platform.python_version(),
                         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
                         command=f"python3 -B experiments/20261203-dense-threshold/square_probe.py --max-n {args.max_n}" + (' --full' if args.full else ''),
                         seed=None,dependencies="standard library only")),flush=True)
    for n in range(3,args.max_n+1):
        run(n,args.full)
