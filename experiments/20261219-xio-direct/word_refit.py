"""Q189: exact refit followed by score-preserving dyadic rounding."""

from fractions import Fraction as Q
from math import lcm

from word_marginals import alphabet, contract, pair_data, uniform


def refit(law, records):
    """Integer counts, with a common denominator for all rows in a layer."""
    result = []
    for j, layer in enumerate(law):
        rows = {}
        for state, old in layer.items():
            raw = [records.get((j, state, i), 0) for i in range(len(old))]
            if not sum(raw):
                raw = old
            total = sum(raw)
            rows[state] = [Q(x, total) for x in raw]
        scale = lcm(*(x.denominator for row in rows.values() for x in row))
        result.append({s: [int(x*scale) for x in row] for s, row in rows.items()})
    return result


def rounded(data, fitted, k, bits):
    """Round a time layer at a time; rows at the same time are disjoint."""
    out = list(fitted)
    grid = 1 << bits
    for j, layer in enumerate(fitted):
        _, _, records = contract(data, out, k)
        now = {}
        for state, row in layer.items():
            denom = sum(row)
            counts = [x*grid//denom for x in row]
            # Dividing the joint score by the transition count removes
            # just this edge weight, up to a common positive factor.
            best = max((i for i, x in enumerate(row) if x),
                       key=lambda i: Q(records.get((j, state, i), 0), row[i]))
            counts[best] += grid - sum(counts)
            now[state] = counts
        out[j] = now
    return out


def extract(data, law, k):
    d = len(data[2])
    path = ()
    for _ in law:
        best = -1
        for i in range(d):
            mass, score, _ = contract(data, law, k, path+(i,))
            if mass and score/mass > best:
                best, choice = score/mass, i
        assert best >= 0
        path += (choice,)
    return path


def search(n, truth, h, k, p, *, gates=None, rounds=None, bits=None):
    if gates is None:
        gates = alphabet(n)
    assert h >= 1 and k >= 0 and 0 < p < Q(1, 4)
    degree = len(gates)
    data = pair_data(n, truth, gates)
    law = uniform(h, k, degree)
    if rounds is None:
        rounds = h*(degree-1).bit_length()+n*n
    if bits is None:
        bits = n*n+(2*h*degree-1).bit_length()
    for _ in range(rounds):
        _, score, records = contract(data, law, k)
        if score >= 16*p*p:
            path = extract(data, law, k)
            return [gates[i] for i in reversed(path) if gates[i] is not None]
        if not score:
            return None
        law = rounded(data, refit(law, records), k, bits)
    return None
