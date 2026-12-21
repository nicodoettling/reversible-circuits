"""Finite rational checks of Q208. The examples here are vector laws."""
from fractions import Fraction as F
from itertools import combinations
from json import dumps
from math import factorial, prod

from check_corrected_tests import dot, extend, norm, residual


def moment(eigenvalues, k):
    return factorial(k) * sum(prod(v) for v in combinations(eigenvalues, k))


def rotated():
    # A rotated four-dimensional law. It has a duplicate and a zero column.
    signs = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]
    radii = [F(32), F(4), F(1, 2), F(1, 8)]
    xs = [[a*b for a, b in zip(row, radii)] for row in signs]
    law = [(F(1, 8), v) for v in xs[1:]]
    law += [(F(1, 32), xs[0]), (F(3, 32), xs[0]), (F(1, 2), [F(0)]*4)]
    eigenvalues = [r*r/2 for r in radii]
    for i in range(4):
        for j in range(4):
            value = sum(p*x[i]*x[j] for p, x in law)
            assert value == (eigenvalues[i] if i == j else 0)

    products = [F(0)] * 6
    counts = [0] * 6

    def visit(basis, probability, traces):
        i = len(basis)
        products[i] += probability * traces
        counts[i] += 1
        rows = [(p, residual(x, basis)) for p, x in law]
        d = sum(p*norm(w) for p, w in rows)
        assert d >= sum(eigenvalues[i:])
        if not d:
            assert i == 4
            return
        expected = sum(p*q*dot(w, v)**2 for p, w in rows for q, v in rows) / d
        total = drop = F(0)
        for (p, x), (_, w) in zip(law, rows):
            if not norm(w):
                continue
            mass = p * norm(w) / d
            total += mass
            enlarged = list(basis)
            extend(enlarged, x)
            after = sum(q*norm(residual(a, enlarged)) for q, a in law)
            assert d - after == sum(q*dot(w, v)**2 for q, v in rows)/norm(w)
            drop += mass * (d-after)
            visit(enlarged, probability * mass, traces * d)
        assert total == 1 and drop == expected

    visit([], F(1), F(1))
    assert products == [moment(eigenvalues, k) for k in range(6)]
    return dict(histories=counts, trace_products=list(map(str, products)))


def diagonal():
    # Exact recursion by symmetry on a diagonal spectrum, using y=1.
    high = [2**256, 2**128]
    small = F(1, 32)
    count = 16
    q = 3
    t = 2*q
    spectrum = high + [small]*count
    effective = sum(min(a, 1) for a in spectrum)
    assert effective <= q

    def trace(state):
        a, b, j = state
        return high[0]*a + high[1]*b + small*j

    initial = (1, 1, count)
    law = {initial: (F(1), F(1))}
    for i in range(t):
        new = {}
        for state, (mass, weighted) in law.items():
            d = trace(state)
            assert d >= sum(spectrum[i:])
            for k, size in enumerate(state):
                if not size:
                    continue
                child = list(state)
                child[k] -= 1
                child = tuple(child)
                weight = (d - trace(child)) * size
                a, b = new.get(child, (F(0), F(0)))
                new[child] = (a + mass*weight/d, b + weighted*weight)
        law = new
        assert sum(p for p, _ in law.values()) == 1
        assert sum(u for _, u in law.values()) == moment(spectrum, i+1)
    fail = sum(p for s, (p, _) in law.items() if trace(s) > 192*q*q)
    assert 0 < fail < F(1, 8)
    return dict(first_trace=str(trace(initial)), budget=q, effective=str(effective),
                steps=t, fail_probability=float(fail), final_states=len(law))


def cleanup():
    # Exercise the deterministic cleanup on a branch with high remaining trace.
    y = 1
    k = [F(70), F(30), F(8)] + [F(1, 8)] * 8
    q = 4
    assert sum(min(1, a/y) for a in k) <= q
    values = []
    while sum(k) > 2*q*y:
        d = sum(k)
        assert norm(k) >= (d-q*y)**2/q
        # The conditional ratio on a block of axes is sum l_i^2 / sum l_i.
        indices = list(range(len(k)))
        def ratio(chunk):
            vals = [k[i] for i in chunk]
            return norm(vals)/sum(vals)
        while len(indices) > 1:
            m = len(indices)//2
            indices = max((indices[:m], indices[m:]), key=ratio)
        loss = k.pop(indices[0])
        assert loss >= (d-q*y)**2 / (q*d) >= d/(4*q)
        values.append(str(loss))
    return dict(removed=values, remaining=str(sum(k)))


if __name__ == "__main__":
    print(dumps(dict(rotated=rotated(), diagonal=diagonal(), cleanup=cleanup()),
                sort_keys=True, indent=2))
