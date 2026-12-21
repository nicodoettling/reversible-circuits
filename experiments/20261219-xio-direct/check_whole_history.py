"""Exact checks for Q198. The full asymptotic solver is not exercised."""

from fractions import Fraction as Q
from itertools import product
import json

from word_filter import act

N = 8
I = tuple(range(N))
G = [tuple(act(x, g) for x in I) for g in (None, (2, 1), (0, 4))]
A, B = G[1:]


def compose(a, b):
    return tuple(a[b[x]] for x in I)


def inverse(a):
    return tuple(a.index(x) for x in I)


P = compose(A, B)
PAIRS = [(x, y) for x in I for y in I if y != P[x]]


def graph(p):
    return tuple(int(p[x] == y) for x, y in product(I, repeat=2))


def move(v, g):
    return tuple(v[N*x + g[y]] for x, y in product(I, repeat=2))


def mix(a, b, t):
    return tuple(x+t*y for x, y in zip(a, b))


def delta(w, x, y):
    return int(w[x] == P[x]) - int(w[x] == y)


def votes():
    # Postcompose P by swaps on three disjoint pairs. These swaps are
    # translations of a Toffoli by NOT gates; P itself is not a voter.
    voters = []
    for z in (0, 2, 4):
        t = tuple(x ^ int((x & 6) == z) for x in I)
        voters.append(compose(t, P))
    weights = {p: Q(1) for p in PAIRS}
    tally = dict.fromkeys(PAIRS, 0)
    margins = []
    for _ in range(12):
        def score(v):
            return sum(weights[p]*delta(v, *p) for p in PAIRS) / sum(weights.values())
        winner = max(voters, key=score)
        margins.append(score(winner))
        assert winner != P and min(margins) >= Q(1, 64)
        for p in PAIRS:
            value = delta(winner, *p)
            weights[p] *= 1 - Q(value, 256)
            tally[p] += value
    assert min(tally.values()) > 0
    return {"rivals": len(tally), "rounds": len(margins),
            "minimum_votes_ahead": min(tally.values()),
            "all_rounds_above_threshold": True}


def check():
    assert inverse(P) != P and compose(B, compose(A, P)) == I
    raw = {(x, y): (1+x)*(1+(y ^ x)) for x, y in PAIRS}
    mass = sum(raw.values())
    w = [Q(sum(raw.get((x, z), 0) for z in I), mass) for x in I]
    assert len(set(w)) > 1
    d = tuple(Q(raw.get((x, y), 0), mass)/w[x] for x, y in product(I, repeat=2))
    f, b = graph(P), graph(I)
    c = tuple((v-u)/2 for v, u in zip(f, d))

    def dot(u, v):
        return sum(w[x]*u[N*x+z]*v[N*x+z] for x, z in product(I, repeat=2))

    assert dot(c, f) == Q(1, 2) and dot(c, c) <= Q(1, 2)
    assert move(move(f, A), B) == b
    for g, j in product(G, repeat=2):
        word = inverse(compose(j, g))
        assert graph(word) == move(move(b, j), g)
        assert 2*dot(c, graph(word)) == Q(sum(
            raw[p]*delta(word, *p) for p in PAIRS), mass)

    # Incoming and outgoing totals need not agree. At zero incoming
    # mass, even positive outgoing mass has no reached paths.
    count = 0
    best = None
    for v, g, j in product((b, f, graph(B)), G, G):
        for a, l in product((Q(0), Q(1, 3), Q(1)), repeat=2):
            r0 = mix(f, move(v, g), -a)
            r1 = mix(tuple(a*x for x in v), move(b, j), -l)
            graph_mass = l if a else Q(0)
            path_value = graph_mass*dot(c, move(move(b, j), g))
            missing = Q(1, 2)-path_value-dot(c, r0)
            assert missing <= 0 or missing**2 <= dot(r1, r1)
            if not any(r1):
                best = max(best or Q(0), path_value)
            count += 1
    assert best == Q(1, 2)

    # For one intermediate menu entry, exhaust all vertices of the
    # two independent simplices and check the fixed root objective.
    z0 = (0,) * len(f)
    dual = 0
    for v, z in product((b, f, graph(B)), (z0, c, graph(B))):
        sigma1 = max([0] + [dot(move(c, g), v)-dot(z, v) for g in G])
        sigma2 = max([0] + [dot(move(z, j), b) for j in G])
        values = []
        for g, j in product([None]+G, repeat=2):
            r0 = f if g is None else mix(f, move(v, g), -1)
            r1 = z0 if g is None else v
            if j is not None:
                r1 = mix(r1, move(b, j), -1)
            values.append(dot(c, r0) + dot(z, r1))
        assert min(values) == Q(1, 2)-sigma1-sigma2
        dual += len(values)
    return {"unfoldings": count, "dual_vertices": dual,
            "noncommuting_gates": True, "vote": votes()}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
