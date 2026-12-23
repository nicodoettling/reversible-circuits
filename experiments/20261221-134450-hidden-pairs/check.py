"""Finite checks for the separated-pair argument. Completely deterministic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import cos, sin, pi
from cmath import exp
import json
import sys


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def apply(word, state):
    for i in reversed(word):
        j = 3*i
        if ((state >> j) & 3) == 3:
            state ^= 1 << (j+2)
    return state


def truths():
    orders = list(permutations(range(4)))
    repeated = {p for x in (2, 3) for p in permutations((0, 1, x, x))}
    seen = set()
    for i in range(1 << 12):
        y = apply(range(4), i)
        for word in orders:
            assert apply(word, i) == y
        z = apply((0, 1), i)
        for word in repeated:
            assert apply(word, i) == z
        for bit in range(12):
            if (y ^ apply(range(4), i ^ (1 << bit))) != (1 << bit):
                seen.add(bit)
    assert seen == {0, 1, 3, 4, 6, 7, 9, 10}
    report(test='truth', states=4096, permutations=len(orders), repeated=len(repeated),
           checks=(len(orders)+len(repeated))*4096)


def apply_shuffle(p, loc, order):
    return p[:loc] + tuple(p[loc+i] for i in order) + p[loc+4:]


def meet_trace():
    # Up to first meeting all tokens except a repeated pair have private wires.
    # After first meeting test independence of the input to the common fiber draw.
    m = 6
    base = tuple(range(m))
    events = list(product(range(m-3), permutations(range(4))))
    times = Counter()
    inversions = 0
    cases = 0
    for sequence in product(events, repeat=2):
        paths = [base]
        for j, p in sequence:
            paths.append(apply_shuffle(paths[-1], j, p))
        loc = {x:i for i,x in enumerate(paths[-1])}
        inv = [(x,y) for x,y in combinations(base,2) if loc[x] > loc[y]]
        for x in base:
            assert abs(loc[x]-x) <= sum(x in z for z in inv)
        for x, y in inv:
            if x+1 == y:
                continue
            inversions += 1
            erase = []
            for name in (11, 12, 13):
                state = tuple(name if token in (x,y) else token for token in base)
                for k, (j, p) in enumerate(sequence):
                    w = state[j:j+4]
                    if w.count(name) == 2:
                        # Product of disjoint toggles, with the repeat removed.
                        key = tuple(sorted(z for z in w if z != name))
                        erase.append((k, j, state[:j], key, state[j+4:]))
                        assert len(key)==2 and len(set(key))==2
                        times[k] += 1
                        break
                    assert len(set(w)) == 4
                    state = apply_shuffle(state, j, p)
                else:
                    raise AssertionError('inversion without a common window')
            assert len(set(erase)) == 1
        cases += 1
    assert times[0] and times[1]
    report(test='meeting', slots=m, paths=cases, nonadjacent_inversions=inversions,
           name_trials=3, by_time=times)


def displacement():
    for B in (8, 11, 16):
        law = Counter()
        for i,j in product(range(4), repeat=2):
            law[j-i] += 1
        law[0] += 4*(B-7)
        for x in range(3, B-3):
            exact = Counter()
            for j, p in product(range(B-3), permutations(range(4))):
                after = apply_shuffle(tuple(range(B)), j, p)
                exact[after.index(x)-x] += 1
            assert exact == Counter({a:6*m for a,m in law.items()})
        var = Q(sum(z*z*p for z,p in law.items()), sum(law.values()))
        assert var == Q(10,B-3)
        fourth = Q(sum(z**4*p for z,p in law.items()), sum(law.values()))
        assert fourth <= 9*var
        ans = Counter({0:1})
        for steps in range(1,8):
            nxt = Counter()
            for (x,a),(y,b) in product(ans.items(), law.items()):
                nxt[x+y] += a*b
            ans = nxt
            den = sum(ans.values())
            assert Q(sum(x*x*a for x,a in ans.items()), den) == steps*var
            assert Q(sum(x**4*a for x,a in ans.items()), den) == (
                steps*fourth + 3*steps*(steps-1)*var**2)
        report(test='displacement', B=B, cases=(B-6)*(B-3)*24, steps=7, var=var)

def masks():
    # Var(2 sum u_i) checked by independent enumeration and pair identities.
    masks = [(0,1,2), (0,1,3), (0,2,3), (1,2,3)]
    d = 4
    coverage = min(sum(i in a and j in a for a in masks)
                   for i,j in product(range(d), repeat=2))
    assert coverage == 2
    checks = 0
    for u in product(range(-2,3), repeat=d):
        vals = [2*sum(u[a] for a in names) for names in product(*masks)]
        mean = Q(sum(vals),len(vals))
        var = sum((x-mean)**2 for x in vals)/len(vals)
        total = sum(Q(2*(u[i]-u[j])**2, len(a)**2)
                    for a in masks for i,j in product(a, repeat=2))
        centered = [x-Q(sum(u),d) for x in u]
        assert var == total
        assert var >= Q(4*coverage,d)*sum(x*x for x in centered)
        checks += 1
    report(test='covariance', directions=checks, assignments=81, coverage=coverage)
    for q in (3,5,7,9):
        col = (0,1,1,2)
        probs = Counter(2*sum(col[i] for i in names) % q for names in product(*masks))
        total = sum(probs.values())
        maxerr = 0
        sumsq = 0
        mindist = 1
        for u in range(1, q):
            c = [u*a % q for a in col]
            z = [exp(2j*pi*(2*x % q)/q) for x in c]
            ans = 1
            dist = sum(c[i]!=c[j] for i,j in product(range(d),repeat=2))
            mindist = min(mindist,dist/d**2)
            for a in masks:
                mean = sum(z[i] for i in a)/len(a)
                count = sum(c[i]!=c[j] for i,j in product(a,repeat=2))
                assert 1-abs(mean)**2 >= 8*count/(q*d)**2 - 1e-12
                ans *= mean
            assert abs(ans) <= exp(-4*coverage*dist/(q*d)**2).real + 1e-12
            direct = sum(m*exp(2j*pi*(u*x%q)/q) for x,m in probs.items())/total
            sumsq += abs(direct)**2
            maxerr = max(maxerr,abs(direct-ans))
        lhs = sum((probs[x]/total-1/q)**2 for x in range(q))
        assert maxerr <= 1e-12 and abs(lhs-sumsq/q) <= 1e-12
        report(test='characters', q=q, assignments=total, distance=mindist,
               counts=[probs[x] for x in range(q)], tolerance=1e-12)


def relative():
    # Direct two-stage law. Compare conditional Jensen with an explicit latent index.
    checks = 0
    for q in (3,5):
        row = tuple([1]*q)
        laws = [row, (2,0)+row[2:], (0,2)+row[2:], (q,)+(0,)*(q-1)]
        for h in product(range(3), repeat=q):
            x = [v-Q(sum(h),q) for v in h]
            D = sum(v*v for v in x)/q
            for k in (64,128):
                # Event E excludes the last row. The others are mixtures with uniform.
                weights = [Q(k-3,k), Q(1,k), Q(1,k), Q(1,k)]
                cond = [[Q(a,q) if j==3 else Q(31+a,32*q) for a in row]
                        for j,row in enumerate(laws)]
                assert sum(weights)==1 and all(sum(a)==1 for a in cond)
                means = [sum(a*b for a,b in zip(row,x)) for row in cond]
                second = [sum(a*b*b for a,b in zip(row,x)) for row in cond]
                mean = sum(w*y for w,y in zip(weights,means))
                full = sum(w*y for w,y in zip(weights,second))-mean**2
                A = sum(w*(y-mean)**2 for w,y in zip(weights,means))
                omega = Q(1,32)+Q(q,k)
                assert full >= (1-omega)*D and A <= omega*D
                assert A <= 2*omega*full
                checks += 1
    report(test='relative', inputs=checks)


if __name__ == '__main__':
    report(test='metadata', version=sys.version.split()[0], seed=None,
           base_commit='2fd03c2d382715024983f6dbe1bc3a86f889259d')
    truths()
    meet_trace()
    displacement()
    masks()
    relative()
