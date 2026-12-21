"""Q191. Discover hidden six-bit blocks, then print and verify a parity reader."""

import json
from random import Random

from check_word_frame import walsh
from word_filter import act


def linear_gate_list(columns):
    """Row reduce a square binary basis; same operations on x give coordinates."""
    n = len(columns)
    rows = [sum(((v >> i) & 1) << j for j, v in enumerate(columns)) for i in range(n)]
    gates = []

    def add(i, j):
        rows[i] ^= rows[j]
        gates.append((i, 1 << j))

    for j in range(n):
        if not (rows[j] >> j & 1):
            pivot = next(i for i in range(j+1, n) if rows[i] >> j & 1)
            add(j, pivot)
        for i in range(n):
            if i != j and rows[i] >> j & 1:
                add(i, j)
    assert rows == [1 << i for i in range(n)]
    return gates


def controlled(n, target, wires):
    if len(wires) <= 2:
        return [(target, sum(1 << x for x in wires))]
    temp = next(i for i in range(n) if i not in wires and i != target)
    cut = (len(wires)+1)//2
    a = controlled(n, temp, wires[:cut])
    b = controlled(n, target, [temp]+wires[cut:])
    return (a+b)*2


def combinations_of(vectors):
    sums = [0]
    for v in vectors:
        sums += [u ^ v for u in sums]
    return sums


def recover(f):
    n = len(f).bit_length()-1
    total = 1 << n
    assert len(f) == total
    corr = [x//total for x in walsh([x*x for x in walsh(f)])]
    radical = [i for i, x in enumerate(corr) if abs(x) == total]
    flip = next(i for i in radical if corr[i] < 0)
    singles = {i for i, x in enumerate(corr) if abs(x)*16 == total*15}
    columns = []
    span = {0}

    def extend(u):
        if u not in span:
            columns.append(u)
            span.update([v ^ u for v in span])

    while singles:
        head = min(singles)
        group = {v for v in singles if abs(corr[v ^ head])*16 >= total*15}
        before = len(columns)
        for v in sorted(group):
            if all(abs(corr[v ^ z]) != total for z in span):
                extend(v if corr[v] > 0 else v ^ flip)
        assert len(columns) == before+6
        singles -= group
    blocks = len(columns)//6
    for v in radical:
        if corr[v] > 0:
            extend(v)
    extend(flip)
    assert len(columns) == n and columns[-1] == flip
    gates = linear_gate_list(columns)
    const = f[0]
    for i in range(blocks):
        wires = list(range(6*i, 6*i+6))
        values = [f[u] for u in combinations_of(columns[6*i:6*i+6])]
        exceptional = next(j for j, s in enumerate(values) if values.count(s) == 1)
        if exceptional == 0:
            const *= -1
        neg = [(wire, 0) for j, wire in enumerate(wires) if not exceptional >> j & 1]
        gates += neg + controlled(n, n-1, wires) + neg[::-1]
    if const < 0:
        gates.append((n-1, 0))
    return list(reversed(gates)), blocks


def cases():
    seed = 191
    answer = []
    for n, blocks in ((9, 1), (14, 2), (15, 2)):
        for trial in range(3):
            rng = Random(seed*n+trial)
            gates = []
            if trial:
                for _ in range(5*n):
                    i, j = rng.sample(range(n), 2)
                    gates.append((i, 1 << j))
                # Include both an exceptional block at zero and shifted blocks.
                bias = rng.randrange(1 << n) if trial == 1 else (1 << n)-64
                gates += [(i, 0) for i in range(n) if bias >> i & 1]
            f = []
            for x in range(1 << n):
                y = x
                for g in gates:
                    y = act(y, g)
                bit = (y >> (n-1)) + sum(not ((y >> (6*i)) & 63) for i in range(blocks))
                f.append(1-2*(bit % 2))
            word, found = recover(f)
            assert found == blocks
            assert all(mask.bit_count() <= 2 and not mask >> j & 1 for j, mask in word)
            for x, sign in enumerate(f):
                y = x
                for g in reversed(word):
                    y = act(y, g)
                assert sign == 1-2*(y >> (n-1))
            answer.append([n, blocks, trial, len(word)])
    return {"seed": seed, "inputs": sum(1 << row[0] for row in answer),
            "n_blocks_trial_gates": answer}


if __name__ == "__main__":
    print(json.dumps(cases(), indent=2, sort_keys=True))
