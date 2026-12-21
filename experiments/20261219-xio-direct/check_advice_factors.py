"""Exact Q200 check: chain bags, adaptive choices, and explicit replay."""

from fractions import Fraction as Q
from itertools import product
import json

H = 6
G = tuple(range(3))
ETA = Q(1, 16)
COLS = 4
TAPES = list(product(G, repeat=H))
PAIRS = list(product(G, repeat=2))


def marginal(factors, fixed, col):
    msg = [Q(int(fixed.get(0, x) == x)) for x in G]
    for j in range(1, H):
        msg = [sum(msg[x]*factors[j-1][x, y][col] for x in G)
               if fixed.get(j, y) == y else Q(0) for y in G]
    return sum(msg)/len(TAPES)


def restrict(tape, scope):
    return tuple(tape[j] for j in scope)


def update_for(row, label, trial):
    # A reply selected after inspecting the direction of this marginal.
    low = min(range(COLS), key=lambda k: (row[k], (k+trial+label[0]) % COLS))
    high = max(range(COLS), key=lambda k: (row[k], (k+trial+label[0]) % COLS))
    value = Q(1+label[1], 4)
    delta = [value*((k == low)-(k == high)) for k in range(COLS)]
    assert sum(x*d for x, d in zip(row, delta)) <= 0
    return tuple(1+ETA*d for d in delta)


def check():
    factors = [{p: (Q(1),)*COLS for p in PAIRS} for _ in range(H-1)]
    brute = {tape: (Q(1, len(TAPES)),)*COLS for tape in TAPES}
    checks = 0
    choices = []
    order = [0, 3, 1, 4, 2, 0, 3, 1, 4, 2, 2, 1, 3, 0, 4]
    for t, j in enumerate(order):
        # The nonlocal proposal (0,H-1) does not lie in a past bag.
        scopes = [(j, j+1), (0, H-1), ((j+1) % (H-1), (j+1) % (H-1)+1)]
        responses = {}
        for scope in scopes:
            table = {p: [Q(0)]*COLS for p in PAIRS}
            for tape, row in brute.items():
                dest = table[restrict(tape, scope)]
                for k, x in enumerate(row):
                    dest[k] += x
            for p in PAIRS:
                values = [marginal(factors, dict(zip(scope, p)), k) for k in range(COLS)]
                assert values == table[p]
                checks += COLS
            responses[scope] = {p: update_for(row, p, t) for p, row in table.items()}
        # Revisit the same blocks exactly, then choose from both legal
        # scopes by a deterministic function of the current responses.
        scope = scopes[0] if t < 10 else max(
            (scopes[0], scopes[2]), key=lambda s: responses[s][1, 0])
        choices.append(scope[0])
        reply = responses[scope]
        for tape in TAPES:
            fac = reply[restrict(tape, scope)]
            brute[tape] = tuple(x*y for x, y in zip(brute[tape], fac))
        old = factors[scope[0]]
        for p in PAIRS:
            old[p] = tuple(x*y for x, y in zip(old[p], reply[p]))
        total = sum(marginal(factors, {}, k) for k in range(COLS))
        assert total == sum(sum(row) for row in brute.values()) <= COLS
    assert len(set(brute.values())) > 1 and choices[:5] == choices[5:10]
    return {"tapes": len(TAPES), "bag_size": 2, "trials": len(order),
            "compared_entries": checks, "selected_bag_indices": choices,
            "different_final_rows": len(set(brute.values()))}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
