"""Deterministic controls for the native counting reduction. Standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, lcm, prod
import json
import sys


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def skeleton(k):
    # Compile a fixed list of exact-one constraints with activation and output pins.
    clauses = list(product([i for j in range(1, k+1) for i in (j, -j)], repeat=3))
    gates, rows, pin = [], [], []
    names = {}

    def new():
        names[len(names)] = len(names)
        return len(names)-1

    comp = {}
    def complement(bit):
        if bit not in comp:
            b = new()
            rows.append((bit, b))
            comp[b] = bit
            comp[bit] = b
        return comp[bit]

    def AND(x, y):
        z, a, b, t = new(), new(), new(), new()
        rows.extend([(complement(x), z, a), (complement(y), z, b), (a, b, t)])
        gates.append((x, y, z))
        return z

    inputs = [new() for _ in range(k)]
    for clause in clauses:
        flag = new()
        z = flag
        for ell in clause:
            x = inputs[abs(ell)-1]
            z = AND(z, complement(x) if ell > 0 else x)
        pin.append((flag, z))

    copies = defaultdict(list)
    result = []
    top = 0
    for row in rows:
        newrow = []
        for v in row:
            copies[v].append(top)
            newrow.append(top)
            top += 1
        result.append(tuple(newrow))
    for v in range(len(names)):
        assert copies[v]
        for x,y in zip(copies[v], copies[v][1:]):
            result.extend([(x,top),(top,y)])
            top += 1
    counts = Counter(j for row in result for j in row)
    assert len(counts)==top and max(counts.values())==3
    assert all(len(set(r))==len(r) for r in result)
    pins = [(copies[a][0], copies[b][0]) for a,b in pin]
    return clauses, result, pins, top


def count_extensions(rows, pins, n):
    # Solve the compiled equations by unit propagation and branch on the first unset bit.
    incident = [[] for _ in range(n)]
    for j,row in enumerate(rows):
        for v in row:
            incident[v].append(j)

    def visit(assign, pending):
        while pending:
            x, bit = pending.pop()
            if assign[x] != -1:
                if assign[x] != bit:
                    return 0
                continue
            assign[x] = bit
            for j in incident[x]:
                row = rows[j]
                ones = sum(assign[v]==1 for v in row)
                rest = [v for v in row if assign[v]==-1]
                if ones > 1 or (not rest and not ones):
                    return 0
                if ones or len(rest)==1:
                    pending.extend((v,1-ones) for v in rest)
        if -1 not in assign:
            return 1
        i = assign.index(-1)
        return visit(assign[:], [(i,0)]) + visit(assign[:], [(i,1)])

    return visit([-1]*n, list(pins))


def check_counts():
    for k in (1, 2):
        clauses, rows, pins, n = skeleton(k)
        if k==1:
            flags = list(product(range(2),repeat=8))
        else:
            flags = [[int(i%p==j) for i in range(len(clauses))]
                     for p,j in [(1,0),(2,0),(3,2),(4,1),(5,0),(6,2),(7,4),(17,5),(100,90)]]
        profile = Counter()
        for active in flags:
            fixed = [(a, v) for (a,b),v in zip(pins,active)] + [(b,0) for a,b in pins]
            got = count_extensions(rows,fixed,n)
            exp = sum(all(not yes or any(x[abs(i)-1]==int(i>0) for i in clause)
                          for clause,yes in zip(clauses,active))
                      for x in product(range(2),repeat=k))
            assert got==exp
            profile[got] += 1
        report(test='skeleton', bits=k, constraints=len(rows), variables=n,
               formulas=len(flags), counts=dict(profile))


def mask(word):
    # Five gates use disjoint wire triples. Their action is determined by toggle parity.
    z = 0
    for a in word:
        z ^= 1 << a
    return z


def products():
    words = list(product(range(5), repeat=4))
    targets = [(3,1,0,2),(4,1,0,2)]
    for target in targets:
        assert [x for x in words if mask(x)==mask(target)] == sorted(permutations(target))
    cases = 0
    for bits in product(range(2), repeat=3):
        ways = list(product(*[(1,) if b else (0,2) for b in bits], (3,)))
        hits = [x for x in ways if mask(x)==mask(targets[0])]
        assert len(hits)==2*int(sum(bits)==1)
        cases += len(ways)
    for bits in product(range(2), repeat=2):
        assert (mask(bits+(2,3))==mask(targets[0]))==(sum(bits)==1)
        cases += 1
    forbidden = 0
    for bit in (0,1):
        for old0 in product(range(3),repeat=3):
            for old1 in product(range(3),repeat=3):
                orig = old0+(3+bit,)+old1+(4-bit,)
                new = targets[bit]+targets[1-bit]
                for j in (1,2,3):
                    assert mask(orig[j:j+4]) != mask(new[j:j+4])
                    forbidden += 1
    report(test='marker', quadruples=len(words), cases=cases, forced=forbidden)

def last_probability(r):
    # Uniform order on r+3 starts. Append in increasing priority.
    size = r+3
    required = list(range(0,r,4))
    needs = {i:sum(1<<j for j in range(size) if j!=i and abs(i-j)<=3) for i in required}
    @lru_cache(None)
    def count(used):
        if used==(1<<size)-1:
            return 1
        return sum(count(used | 1<<i) for i in range(size)
                   if not (used>>i)&1 and used & needs.get(i,0)==needs.get(i,0))
    return Q(count(0), factorial(size))


def priorities():
    assert last_probability(4)==Q(1,4)
    for r in (4,8,12):
        # Independent recurrence. Highest priority must be a required start
        # whenever its neighborhood still has a constraint to satisfy.
        size = r+3
        @lru_cache(None)
        def remove(remaining):
            if not remaining:
                return Q(1)
            total = Q(0)
            for x in remaining:
                if all(x==i or i%4 or i>=r or abs(x-i)>3 for i in remaining):
                    total += remove(tuple(i for i in remaining if i!=x))
            return total / len(remaining)
        exact = remove(tuple(range(size)))
        assert exact == last_probability(r)
        report(test='priority', prefix=r, orders=factorial(size), chance=exact)


def apply3(word):
    def act(s):
        for j in reversed(word):
            if s | (1 << j) == 7:
                s ^= 1 << j
        return s
    return tuple(map(act,range(8)))


def lattice():
    # r=1, n=3, w>=4. Enumerate U and the priority at 1.
    cells = defaultdict(list)
    for word in product(range(3),repeat=4):
        cells[apply3(word)].append(word)
    C = lcm(*(len(g) for g in cells.values()))
    L = 1024
    B = (3**4)*24*C*L**2
    checks = 0
    for i,j in product(range(3),repeat=2):
        f = [Q(L-23-a-5*int(i==a),L) for a in range(3)]
        h = [Q(L-19-3*a-7*int(j==a),L) for a in range(3)]
        J = sum(f[x[0]]*(h[x[0]]-h[y[0]]) / len(cell)
                for cell in cells.values() for x,y in product(cell,repeat=2)) / (4*3**4)
        assert (B*J).denominator==1
        t,w = 1024, 4
        actual = J*(1-(1-Q(2,w))**t)
        approx = actual+Q(1,2**100)
        assert Q(round(approx*B),B)==J
        checks += 1
    report(test='lattice', n=3, r=1, inputs=checks, t=t, w=w, lcm=C, lattice=B)


def posterior():
    # Prefix of length one. Exact two-entry grid and all report pairs.
    cells = defaultdict(list)
    for word in product(range(3),repeat=4):
        cells[apply3(word)].append(word)
    weights = (Q(14,16),Q(15,16))
    bar = sum(weights)/2
    grid = list(product(weights, repeat=3))
    total = delta = 0
    for f,h in product(grid, repeat=2):
        A = sum(f[i]*h[i] for i in range(3))/3
        refresh = sum(f[x[0]]*h[y[0]]/len(g) for g in cells.values()
                      for x,y in product(g,repeat=2)) / 3**4
        B = (3*A+refresh)/4
        density = (A+B)/(2*bar**2)
        total += density
        p = A/(A+B)
        assert density>=Q(3,4) and Q(3,7)<=p<=Q(4,7)
        assert A*(2-1/p)==A-B
        delta += int(A!=B)
    assert total == len(grid)**2
    report(test='posterior',pairs=len(grid)**2, nonzero=delta, normalization='1')


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross_fit():
    # Features of two positive semidefinite covariance forms.
    cols = list(combinations_with_replacement(range(4),2))
    def form(rows):
        return [Q(dot(rows[i], rows[j]), 512) for i,j in cols]
    A = form([(3,0,0,0),(0,11,0,0),(1,3,4,0),(2,-1,1,1)])
    D = form([(8,0,0,0),(0,1,0,0),(0,2,1,0),(1,3,0,2)])
    B = [x+y for x,y in zip(A,D)]
    assert A[0]/B[0] <= Q(1,3) and A[4]/B[4] >= Q(9,10)
    ids = list(product((1,4,7,10,13,16), repeat=3))
    facts = []
    for coeff in ids:
        v = [Q(1)]+[Q(x,4096) for x in coeff]
        terms = [(1+(i!=j))*v[i]*v[j] for i,j in cols]
        facts.append((terms,dot(terms,A)/dot(terms,B)))
    for prec in (None, 160):
        # Test stability on an overdetermined system. Drop a known quarter of the
        # coefficients here. The proof uses feasibility on an unknown subset.
        design = []
        for terms, ratio in facts[len(facts)//4:]:
            r = ratio if prec is None else Q(round(ratio*2**prec),2**prec)
            design.append(terms[1:] + [-r*s for s in terms]+[-A[0]])
        cols_of_system = list(zip(*design))
        normal = [[dot(a,b) for b in cols_of_system] for a in cols_of_system[:-1]]
        pivots = {}
        for row in normal:
            for k,previous in sorted(pivots.items()):
                if row[k]:
                    row = [a-row[k]*b for a,b in zip(row,previous)]
            k = next((i for i in range(19) if row[i]), None)
            if k is None:
                continue
            pivots[k] = [s/row[k] for s in row]
            if len(pivots)==19:
                break
        assert len(pivots)==19
        sol = [Q(0)]*19
        for k,row in sorted(pivots.items(),reverse=True):
            sol[k] = row[-1]-dot(row[:-1],sol)
        true = A[1:]+B
        err = max(abs(a-b) for a,b in zip(sol,true))
        residual = max(abs(dot(row[:-1],sol)-row[-1]) for row in design)
        if prec is None:
            assert err == residual == 0
        else:
            assert err < Q(1,2**100) and residual <= Q(4,2**prec)
        report(test='fit', precision=prec, rank=len(pivots), max_error=float(err),
               equations=len(design), residual=float(residual), actual_cross=str(A[cols.index((2,3))]))

def native_lines():
    # Finite alternate alphabet: five commuting involutions on disjoint wire triples.
    # This is a reduced model for checking the marker count and interpolation.
    cells = defaultdict(list)
    for x in product(range(5),repeat=4):
        cells[mask(x)].append(x)
    C = lcm(*(len(g) for g in cells.values()))
    den = 5**7 * factorial(7) * C**4
    def scaled(v):
        # For prefix of length 4 at most one overlapping last center touches it.
        # Integrate over the left exterior and the redraw fiber separately.
        f, h = v[:4], v[4:]
        result = Q(0)
        left = 1
        for j in range(4):
            q = Q(0)
            for cell in cells.values():
                fv = [prod(f[a+j][x[a]] for a in range(4-j)) for x in cell]
                hv = [prod(h[a+j][x[a]] for a in range(4-j)) for x in cell]
                q += dot(fv,hv) - Q(sum(fv)*sum(hv),len(cell))
            result += Q(left,5**(4+j)*(4+j))*q
            left *= dot(f[j],h[j])
        assert (den*result).denominator==1
        return int(den*result)

    base = [[1000-3*i-j for j in range(5)] for i in range(8)]
    def indicator(t):
        return [int(j in t) for j in range(5)]
    reference = None
    for target in (3,1,0):
        v = [indicator([0,1,2]) for _ in range(3)] + [indicator([3])]
        v.extend(indicator([j]) for j in [3,1,0,2])
        if target!=3:
            v[0] = indicator([1])
        if target==0:
            v[1] = indicator([1])
        expected = -Q(2*target,5**4*4*24)
        assert Q(scaled(v),den)==expected
        vals = []
        for j in range(1,14):
            line = [[a+j*b for a,b in zip(w,e)] for w,e in zip(base,v)]
            vals.append(scaled(line) if j not in (2,11) else -47)
        # Interpolate through the first correct 9 rows on each guessed error set.
        def fit(pts, x):
            return sum(Q(y)*prod(Q(x-t,s-t) for t,z in pts if s!=t) for s,y in pts)
        for omit in combinations(range(1,14),2):
            pts = [(i,y) for i,y in enumerate(vals,1) if i not in omit]
            if all(fit(pts[:9],x)==y for x,y in pts[9:]):
                lead = sum(Q(y)*prod(Q(1,s-t) for t,z in pts[:9] if s!=t) for s,y in pts[:9])
                assert Q(lead,den)==expected
                break
        else:
            raise AssertionError('no matching degree-eight polynomial')
        if reference is None:
            reference = lead
        assert 3*lead/reference == target
        report(test='line', alphabet=5, model='disjoint', degree=8, samples=13,
               errors=2, count=target, cross=expected)


def transfer_check():
    # Abstract finite probability space for the overview's transfer inequalities.
    # z = root bit, p = retained bit, a = count observation, b = positional bit.
    inputs = list(product(range(2),repeat=4))
    law = {(z,p,a,b):Q((13+int(a==z)+int(p==a))*(9+int(b==p)),1)
           for z,p,a,b in inputs}
    den = sum(law.values())
    law = {x:y/den for x,y in law.items()}
    ideal = {(z,p,a,b):sum(law[z,p,a,t] for t in (0,1))/2 for z,p,a,b in inputs}
    eta = sum(abs(law[x]-ideal[x]) for x in inputs)/2
    def variance(measure, f, length):
        mean = Counter()
        mass = Counter()
        second = Q(0)
        for u,w in measure.items():
            y = f(*u)
            mean[u[:length]] += w*y
            mass[u[:length]] += w
            second += w*y*y
        return second-sum(x*x/mass[k] for k,x in mean.items())
    for mask in range(256):
        def f(z,p,a,b):
            return (mask>>(4*z+2*a+b))&1
        def g(z,p,a,b):
            return Q(f(z,p,a,0)+f(z,p,a,1),2)
        R = sum(ideal[u]*(f(*u)-g(*u))**2 for u in inputs)
        for length in (1,2):
            target = variance(ideal,f,length)
            assert target==variance(law,g,length)+R
            assert abs(variance(law,f,length)-target)<=eta
    public = [sum(w for (z,p,a,b),w in law.items() if z==j) for j in (0,1)]
    eps = sum(abs(sum(w for (z,p,a,b),w in law.items() if z==j and a==v)-public[j]/2)
              for j,v in product(range(2),repeat=2))/2
    for mask in range(16):
        joint = Counter()
        for (z,p,a,b),w in law.items():
            joint[z,b,a^((mask>>(2*z+b))&1)] += w
        assert sum(abs(w-public[z]/4) for (z,b,c),w in joint.items())/2<=eta+eps
    report(test='transfer', scores=256, adaptive_rules=16, information_sets=2,
           eta=eta, eps=eps)


if __name__ == '__main__':
    report(test='metadata', version=sys.version.split()[0], seed=None,
           base_commit='2fd03c2d382715024983f6dbe1bc3a86f889259d')
    check_counts()
    products()
    priorities()
    lattice()
    posterior()
    cross_fit()
    native_lines()
    transfer_check()
