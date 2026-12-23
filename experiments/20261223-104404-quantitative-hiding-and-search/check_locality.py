"""Exact finite consistency checks for interval information and crossing records."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from math import exp, log, sqrt
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def configurations(initial, schedule, width=2):
    # A two-site version of the argument: independently choose a new binary
    # pair with the same sum modulo 2. A path has weight 2^(-len(schedule)).
    for bits in product(range(2), repeat=len(schedule)):
        x = list(initial)
        records = []
        for i, b in zip(schedule, bits):
            old = tuple(x[i:i+width])
            assert len(old) == 2
            x[i:i+2] = b, b ^ old[0] ^ old[1]
            records.append((old, tuple(x[i:i+width])))
        yield tuple(x), records


def factors():
    # Three disjoint pairs, with overlapping crossings on the two cuts.
    n = 6
    cuts = [{1}, {1, 3}, {3}]
    uniform = list(product(range(2), repeat=n))
    cases = local = 0
    without_crossing_failure = False
    for schedule in [(0, 1, 2, 3, 4), (1, 2, 3, 2, 1), (3, 2, 1, 2, 3),
                     (2, 1, 3, 0), (1, 3), (0, 2, 4)]:
        def prior(x):
            return tuple(x[2*j] ^ x[2*j+1] for j in range(3))
        def sites(seq, j):
            return tuple(el for a, el in zip(schedule, seq) if a in cuts[j])
        post = defaultdict(Counter)
        single = [defaultdict(Counter) for _ in range(3)]
        no_record = defaultdict(Counter)
        for x in uniform:
            for y, allrec in configurations(x, schedule):
                c = prior(x)
                rec = tuple(sites(allrec, j) for j in range(3))
                post[c, y, rec][x] += 1
                no_record[c, y][x] += 1
                for j in range(3):
                    single[j][c[j], y[2*j:2*j+2], rec[j]][x[2*j:2*j+2]] += 1
        for (c, y, rec), values in post.items():
            sizes = sum(values.values())
            support = 1
            for j in range(3):
                support *= len(single[j][c[j], y[2*j:2*j+2], rec[j]])
            assert support == len(values)
            for x, val in values.items():
                target = Q(val, sizes)
                combined = Q(1)
                for j in range(3):
                    p = single[j][c[j], y[2*j:2*j+2], rec[j]]
                    combined *= Q(p[x[2*j:2*j+2]], sum(p.values()))
                    local += 1
                assert combined == target
                cases += 1
        for values in no_record.values():
            support = 1
            for j in range(3):
                support *= len({x[2*j:2*j+2] for x in values})
            without_crossing_failure |= support != len(values)
    emit("Exact separation at two simultaneous cuts", posterior_atoms=cases,
         local_factors=local, no_crossing_counterexample=without_crossing_failure)



def group_check():
    # A two-site same-product process with noncommuting transpositions
    # on three symbols, and a fourth generator (the identity).
    from collections import defaultdict
    gates = [(0, 1, 2), (1, 0, 2), (0, 2, 1), (2, 1, 0)]
    def val(a, b):
        return tuple(gates[a][i] for i in gates[b])
    fibres = defaultdict(list)
    for a, b in product(range(len(gates)), repeat=2):
        fibres[val(a, b)].append((a, b))
    assert val(1, 2) != val(2, 1)
    def paths(x, seq):
        if not seq:
            yield x, (), Q(1)
            return
        i = seq[0]
        old = x[i:i+2]
        same = fibres[val(*old)]
        for new in same:
            for y, rec, mass in paths(x[:i]+new+x[i+2:], seq[1:]):
                yield y, (((old, new),) if i == 1 else ())+rec, mass/len(same)
    count = failures = 0
    for schedule in [(1,), (1, 0), (0, 1, 2), (1, 0, 2, 1)]:
        split = defaultdict(Counter)
        whole = defaultdict(Counter)
        marginal = [defaultdict(Counter) for _ in range(2)]
        for x in product(range(4), repeat=4):
            pairs = x[:2], x[2:]
            products = tuple(val(*pair) for pair in pairs)
            for y, rec, mass in paths(x, schedule):
                split[products, y, rec][pairs] += mass
                whole[products, y][pairs] += mass
                for j in range(2):
                    # Only the portions of the old and new crossing letters
                    # that are in THIS piece enter its posterior.
                    inside = tuple((p[j], q[j]) for p, q in rec)
                    marginal[j][products[j], y[2*j:2*j+2], inside][pairs[j]] += mass
        for (c, y, rec), row in split.items():
            total = sum(row.values())
            marg = []
            for j in range(2):
                inside = tuple((p[j], q[j]) for p, q in rec)
                marg.append(marginal[j][c[j], y[2*j:2*j+2], inside])
            assert len(row) == len(marg[0])*len(marg[1])
            for (p, q), a in row.items():
                assert a/total == marg[0][p]*marg[1][q]/(sum(marg[0].values())*sum(marg[1].values()))
                count += 1
        for row in whole.values():
            total = sum(row.values())
            left, right = Counter(), Counter()
            for (p, q), a in row.items():
                left[p] += a
                right[q] += a
            if any(row[p, q]*total != lp*rq for p, lp in left.items() for q, rq in right.items()):
                failures += 1
    assert failures
    emit("Noncommuting S3 pair heat bath", posterior_atoms=count,
         nonproduct_posteriors_without_crossings=failures, schedules=4)


def entropy(count):
    n = sum(count.values())
    return -sum((k/n)*log(k/n) for k in count.values())


def mutual(data, x, y):
    p, q, j = Counter(), Counter(), Counter()
    for z, k in data.items():
        p[x(z)] += k
        q[y(z)] += k
        j[x(z), y(z)] += k
    return entropy(p)+entropy(q)-entropy(j)


def mean():
    # All starts on four slots, including an interior, exterior and crossing.
    n = 4
    W = n-1
    J, D = [], []
    cases = 0
    for length in range(5):
        common = Counter()
        for seq in product(range(W), repeat=length):
            for x in product(range(2), repeat=n):
                for y, records in configurations(x, seq):
                    obs = (seq, y, tuple(e for i, e in zip(seq, records) if i == 1))
                    common[(x[:2], obs)] += 1
        # The single internal update replaces the pair uniformly at its xor.
        x = lambda z: z[0]
        c = lambda z: z[0][0] ^ z[0][1]
        y = lambda z: z[1]
        J.append(mutual(common, x, y))
        D.append(J[-1]-mutual(common, c, y))
        if length == 4:
            continue
        contrib = []
        for first in range(W):
            model = Counter()
            for seq in product(range(W), repeat=length):
                prefix = (first,)+seq
                for init in product(range(2), repeat=n):
                    for final, records in configurations(init, prefix):
                        obs = (prefix, final, tuple(z for i, z in zip(prefix, records) if i == 1))
                        model[(init[:2], obs)] += 1
            contrib.append(mutual(model, x, y))
        assert abs(contrib[0] - (J[-1]-D[-1])) < 1e-10
        assert abs(contrib[2] - J[-1]) < 1e-10
        assert contrib[1] <= J[-1]+8*log(2)
        cases += 3
    assert all(0 <= D[t]+1e-10 and D[t+1] <= D[t]+1e-10 for t in range(4))
    emit("Mean telescoping, all two-site starts", cases=cases, tol=1e-10,
         J_nats=[round(t, 9) for t in J], D_nats=[round(t, 9) for t in D])


def measure():
    # The joint true marginal is NOT the r-fold fresh null. Verify directly
    # the maximum-atom bound against that reference for a noisy binary input.
    count = different = 0
    for p in [Q(0), Q(1, 8), Q(1, 2), Q(7, 8), Q(1)]:
        for r in range(1, 6):
            null = Q(1, 2**r)
            prob = {}
            for v in product(range(2), repeat=r):
                for b in range(2):
                    k = v.count(b)
                    prob[b, v] = p**k*(1-p)**(r-k)
                if (prob[0, v]+prob[1, v])/2 != null:
                    different += 1
            for e in [1, 2, 3, 4]:
                kept = {key: mass/2 for key, mass in prob.items() if mass <= null*e}
                assert sum(max(kept.get((b, v), 0) for b in range(2))
                           for v in product(range(2), repeat=r)) <= Q(e, 2)
                count += 1
    assert different > 0
    emit("Reference change for repeated observations", tests=count, different_mass_atoms=different)


def constants():
    # Numerical controls for the slack in stated estimates. Asymptotic
    # validity uses the inequalities in the text, not this grid.
    cap = 10**14
    prod1 = (1+2*exp(12)/cap+2*exp(-12))**64
    assert prod1 < 1.01
    base = exp(8*64*10001/cap)
    assert base < 1.01
    assert 7*exp(1)*.000002*101 < .01
    for j in range(120, 400):
        v = j/10
        bound = 2*exp(v)*(2e-6*exp(4*v-32*(v-1))+2*exp(-4*v))
        assert bound < log(1.01)
        assert v-1 < sqrt(v*v-v-log(4))
        assert sqrt(v*v-v+log(2)) < v-1/3
    emit("Induction constants", grid=280, product=round(prod1, 9),
         strip=round(base, 9), cone_ratio=round(7*exp(1)*.000002*101, 9))


if __name__ == "__main__":
    factors()
    group_check()
    mean()
    measure()
    constants()
