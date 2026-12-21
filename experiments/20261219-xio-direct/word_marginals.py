"""Q188 reference filter with last-k-symbol memory, using integer pair transfers."""

from fractions import Fraction as Q
from itertools import product

from word_filter import act, alphabet


def next_state(state, i, k):
    return state[1:] + (i,) if k and len(state) == k else (state + (i,) if k else ())


def pair_data(n, truth, gates):
    size = 1 << n
    assert len(truth) == size and all(x in (-1, 1) for x in truth)
    start = [x*y for x in truth for y in truth]
    signs = [1-2*(x >> (n-1)) for x in range(size)]
    end = [x*y for x in signs for y in signs]
    move = [[act(x, g)*size+act(y, g) for x in range(size) for y in range(size)]
            for g in gates]
    return start, end, move


def uniform(h, k, degree):
    return [{s: [1]*degree for s in product(range(degree), repeat=min(j, k))}
            for j in range(h)]


def contract(data, law, k, prefix=()):
    """Return P(prefix), E[1_prefix S^2], and the state-letter breakdown."""
    start, end, move = data
    h = len(law)
    size = len(start)
    scale = 1
    mass = 1
    state = ()
    # Unnormalized integers. Each step has one denominator for all states.
    forward = [{(): start}]
    for j, layer in enumerate(law):
        denom = sum(next(iter(layer.values())))
        scale *= denom
        if j < len(prefix):
            i = prefix[j]
            mass *= Q(layer[state][i], denom)
            state = next_state(state, i, k)
        now = {}
        for s, vec in forward[-1].items():
            for i, count in enumerate(layer[s]):
                if not count or (j < len(prefix) and i != prefix[j]):
                    continue
                new = next_state(s, i, k)
                target = now.setdefault(new, [0]*size)
                for pos, index in enumerate(move[i]):
                    target[index] += count*vec[pos]
        forward.append(now)

    scale *= size
    score2 = Q(sum(x*y for v in forward[h].values() for x, y in zip(v, end)), scale)
    if prefix:
        return mass, score2, None
    back = {s: end for s in forward[h]}
    records = {}
    for j in reversed(range(h)):
        before = {}
        for s, vec in forward[j].items():
            acc = [0]*size
            for i, count in enumerate(law[j][s]):
                if not count:
                    continue
                suffix = back[next_state(s, i, k)]
                total = 0
                for pos, index in enumerate(move[i]):
                    v = count*suffix[index]
                    acc[pos] += v
                    total += v*vec[pos]
                assert total >= 0
                records[j, s, i] = Q(total, scale)
            before[s] = acc
        back = before
    return mass, score2, records


def aggregate(data, laws, k, prefix=()):
    mass = score2 = 0
    totals = {}
    for j, law in enumerate(laws):
        m, s, table = contract(data, law, k, prefix)
        if j:
            mass /= 2
            score2 /= 2
        weight = Q(1, 2 if j else 1)
        mass += weight*m
        score2 += weight*s
        if not prefix:
            for index in table:
                totals[index] = (totals.get(index, 0) + table[index])*weight
    return mass, score2, totals


def fitted(raw, template, degree, rounding=True):
    size = 1 << (2*len(template)*degree-1).bit_length()
    laws = []
    for j, layer in enumerate(template):
        out = {}
        for s in layer:
            weights = [raw.get((j, s, i), 0) for i in range(degree)]
            if not sum(weights):
                weights = [1]*degree
            total = sum(weights)
            probs = [Q(x, total) for x in weights]
            if rounding:
                counts = [int(x*(size-degree))+1 for x in probs]
                counts[0] += size-sum(counts)
                out[s] = counts
            else:
                out[s] = probs
        laws.append(out)
    return laws


def search(n, truth, h, k, p, *, gates=None, rounds=None):
    if gates is None:
        gates = alphabet(n)
    assert h >= 1 and k >= 0 and 0 < p < Q(1, 4)
    degree = len(gates)
    data = pair_data(n, truth, gates)
    laws = [uniform(h, k, degree)]
    if rounds is None:
        rounds = h*(degree-1).bit_length()+n*n
    for _ in range(rounds):
        _, score2, records = aggregate(data, laws, k)
        if score2 >= 16*p*p:
            path = ()
            for j in range(h):
                best = -1
                for i in range(degree):
                    m, s, _ = aggregate(data, laws, k, path+(i,))
                    if m and s/m > best:
                        best, winner = s/m, i
                assert best >= 16*p*p
                path += (winner,)
            return [gates[i] for i in reversed(path) if gates[i] is not None]
        if not score2:
            return None
        laws.append(fitted(records, laws[0], degree))
    return None
