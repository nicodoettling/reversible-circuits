"""Independent finite checks of the array, tour and cycle calculations."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
import json

P = 1009


def report(**data):
    print(json.dumps(data, sort_keys=True), flush=True)


def swap(w, edge):
    a, b = edge
    t = list(w)
    t[a], t[b] = w[b], w[a]
    return tuple(t)


def cycles(p):
    seen = set()
    sizes = []
    for i in range(len(p)):
        if i not in seen:
            before = len(seen)
            while i not in seen:
                seen.add(i)
                i = p[i]
            sizes.append(len(seen) - before)
    return sizes


def coefficient(p):
    """Expand first and then divide by 1-z by partial sums."""
    a = [1] + [0] * len(p)
    for k in cycles(p):
        for i in range(len(p), k - 1, -1):
            a[i] -= a[i - k]
    for i in range(1, len(a)):
        a[i] += a[i - 1]
    assert a[-1] == 0
    return a[:-1]


def walks(n):
    states = list(permutations(range(n)))
    index = {x: i for i, x in enumerate(states)}
    edges = list(combinations(range(n), 2))
    d = len(edges)
    rows = [[index[swap(x, t)] for t in edges] for x in states]
    sign = [(n - len(cycles(x))) % 2 for x in states]
    a = [coefficient(x) for x in states]
    for i, row in enumerate(rows):
        for j in range(n):
            assert sum(a[t][j] for t in row) == (d - n*j)*a[i][j]
        assert sum(a[i]) == n*(len(cycles(states[i])) == 1)
    counts = [1] + [0] * (len(states)-1)
    for b in range(1, 61):
        counts = [sum(counts[y] for y in row) for row in rows]
        assert sum(counts) == d**b
        assert all(c == 0 for i,c in enumerate(counts) if sign[i] != b % 2)
        err = max(abs(factorial(n)*c - 2*d**b)
                  for i,c in enumerate(counts) if sign[i] == b % 2)
        coarse = sum(comb(n,j)**2 * factorial(j) * (n-1-j)**b
                     for j in range(1,n))
        fine = sum(comb(n,j)**2 * comb(j,k)**2 * factorial(j-k)
                   * ((n-j)**2 + j*k)**b
                   for j in range(1,n) for k in range(1,min(j,n-j)+1))
        assert err*(n-1)**b <= 2*d**b*coarse
        assert err*n**(2*b) <= 2*d**b*fine
    subsets = [frozenset(c) for i in range(n+1) for c in combinations(range(n),i)]
    labels = tuple(range(n))
    checks = 0
    for A in subsets:
        i = len(A)
        moved = [frozenset(swap(labels, t)[p] for p in A) for t in edges]
        for J in subsets:
            j = len(J)
            if j <= i:
                a = sum(J <= B for B in moved)
                low = sum(J-{q} <= A for q in J)
                assert a == (d-j*(n-j+1))*(J <= A) + (i-j+1)*low
                checks += 1
    report(test="swap", n=n, permutations=len(states), clocks=60, subsets=checks)


def tours(lists):
    advance = {x: y for row in lists for x,y in zip(row, row[1:] + row[:1])}
    result = []
    seen = set()
    for x in advance:
        if x not in seen:
            row = []
            while x not in seen:
                seen.add(x)
                row.append(x)
                x = advance[x ^ 1]
            assert x == row[0]
            result.append(row)
    return result


def test_tours(n, m):
    labels = tuple(range(n))
    words = 0
    components = 0
    deleted = 0
    for w in product(combinations(labels, 2), repeat=m):
        endpoint = labels
        for edge in w:
            endpoint = swap(endpoint, edge)
        if endpoint != labels:
            continue
        words += 1
        used = set().union(*w)
        while used:
            comp = {min(used)}
            for _ in range(n):
                for a,b in w:
                    if a in comp or b in comp:
                        comp.update((a,b))
            used -= comp
            components += 1
            base = [[2*i+s for i,edge in enumerate(w)
                     for s,v in enumerate(edge) if v == x] for x in sorted(comp)]
            rows = [r[:] for r in base]
            for k in range(len(comp), 0, -1):
                paths = tours(rows)
                assert len(paths) == k and all(rows)
                if k == 1:
                    break
                pid = {h:i for i,t in enumerate(paths) for h in t}
                d = min(h for h in pid if pid[h] != pid[h^1])
                for r in rows:
                    if d in r:
                        r.remove(d)
                    if d^1 in r:
                        r.remove(d^1)
                deleted += 1
            successor = {x:y for row in base for x,y in zip(row,row[1:]+row[:1])}
            kept = set(paths[0])
            stack = []
            for x in paths[0]:
                u = successor[x^1]
                while u not in kept:
                    if u^1 in stack:
                        assert stack.pop() == u^1
                    else:
                        stack.append(u)
                    u = successor[u]
            assert not stack
    report(test="tours", n=n, m=m, words=words, components=components, deletions=deleted)


def add_row(basis, row):
    """Incremental rank certificate over the field of order 1009."""
    for k in range(len(row)):
        x = row[k]
        if x:
            if k not in basis:
                a = pow(x, -1, P)
                basis[k] = [(a*v) % P for v in row]
                return True
            r = basis[k]
            row = [(u-x*v) % P for u,v in zip(row,r)]
    return False


def arrangements(n,j):
    """Check centered slot functions and the evaluation on full arrays."""
    z = list(permutations(range(n), j))
    order = list(permutations(range(j)))
    idx = {t:i for i,t in enumerate(z)}
    centering = {}
    for q in range(j):
        for y in permutations(range(n),j-1):
            add_row(centering, [int(t[:q]+t[q+1:] == y) for t in z])
    h = len(z)-len(centering)
    basis = {}
    diff = []
    for vals in permutations(range(n), 2*j):
        v = {}
        for bits in product(range(2),repeat=j):
            a = tuple(vals[2*i+b] for i,b in enumerate(bits))
            v[idx[a]] = (-1)**sum(bits)
        if add_row(basis,[v.get(i,0) for i in range(len(z))]):
            diff.append(v)
        if len(basis) == h:
            break
    assert len(diff) == h
    assert all(sum(a*r[i] for i,a in v.items()) % P == 0
               for v in diff for r in centering.values())
    # Exact trace of a slot permutation on the centered space.
    # All tuple indicators minus the lower-slot contributions in (FR.b).
    def tr(p):
        fixed = {i for i,a in enumerate(p) if i == a}
        return sum((-1)**(len(p)-k)*comb(len(fixed),k)*factorial(n)//factorial(n-k)
                   for k in range(len(fixed)+1)) * (
                   -1 if (len(p)-len(cycles(p))) % 2 else 1)
    trace = []
    for perm in order:
        move = [idx[tuple(t[k] for k in perm)] for t in z]
        total = 0
        for k,r in basis.items():
            row = [r[u] for u in move]
            for c,b in sorted(basis.items()):
                if c == k:
                    total += row[c]
                v = row[c]
                row = [(a-v*t) % P for a,t in zip(row,b)]
            assert not any(row)
        total %= P
        if total > P//2:
            total -= P
        assert total == tr(perm)
        trace.append(total)
    expected, rem = divmod(sum(t*t for t in trace), factorial(j))
    assert not rem
    # For rank, simultaneous averaging of a pair of difference functions
    # does not change its sum over tuples. Test all arrays and all basis pairs.
    matrices = {}
    trans = [[v.get(i,0) for v in diff] for i in range(len(z))]
    for a in permutations(range(n)):
        moved = [trans[idx[tuple(a[t] for t in v)]] for v in z]
        row = []
        for v in diff:
            parts = [moved[i] if c == 1 else [-x for x in moved[i]]
                     for i,c in v.items()]
            row.extend(sum(t) % P for t in zip(*parts))
        add_row(matrices,row)
        if len(matrices) == expected:
            break
    assert len(matrices) == expected
    # Direct averaging on all completions, for a product of two fixed
    # difference functions averaged over simultaneous slot permutations.
    def delta(t):
        return diff[0].get(idx[t],0)
    def reorder(t,p):
        return tuple(t[i] for i in p)
    def kernel(a,b):
        return sum(delta(reorder(a,p))*delta(reorder(b,p)) for p in order)
    out = Counter()
    for p in permutations(range(n)):
        images = [tuple(p[i] for i in a) for a in z]
        val = sum(delta(a)*delta(b) for a,b in zip(z,images))*factorial(j)
        for a,b in zip(z,images):
            out[(a,b)] += val
    for a,b in product(z,repeat=2):
        target = 0
        for t in range(j+1):
            for slots in combinations(range(j), t):
                restricted = [p for p in order if all(p[i]==i or i in slots for i in range(j))]
                target += (factorial(j)//factorial(t))*factorial(n-j-t)*sum(
                    kernel(reorder(a,p),reorder(b,q))
                    for p in restricted for q in restricted)
        assert out[(a,b)] == target
    report(test="center",n=n,j=j,h=h,ranks=len(matrices),
           fixed_pairs=len(z)**2,slot_traces=trace)


if __name__ == "__main__":
    for size in (2,3,4):
        for length in (0,2,4,6):
            test_tours(size,length)
    for size in range(2,8):
        walks(size)
    for size in range(2,7):
        for slots in range(size//2+1):
            arrangements(size, slots)
