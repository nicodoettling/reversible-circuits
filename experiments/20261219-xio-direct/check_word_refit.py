"""Q189 finite arithmetic. Deterministic, no security experiment."""

import json
from fractions import Fraction as Q
from itertools import product

from check_word_filter import score_direct, table
from check_word_marginals import prob
from word_filter import act
from word_marginals import aggregate, contract, fitted, pair_data, uniform
from word_refit import extract, refit, rounded, search

GATES = [None, (2, 0), (2, 1), (2, 2), (2, 3)]
D, H = len(GATES), 4
TARGET = Q(3, 5)
STEPS = 21
BITS = 15


def mixture(data, k):
    laws = [uniform(H, k, D)]
    for j in range(STEPS):
        _, score, records = aggregate(data, laws, k)
        if score >= TARGET**2:
            return j+1
        laws.append(fitted(records, laws[0], D))
    return None


def runs():
    paths = list(product(range(D), repeat=H))
    exits = [[], [], []]
    old = [[], [], []]
    count = compared = drops = 0
    for m in range(16):
        truth = table(m)
        data = pair_data(3, truth, GATES)
        scores = {w: score_direct([GATES[i] for i in reversed(w)], truth)**2
                  for w in paths}
        for k in range(3):
            old[k].append(mixture(data, k))
            law = uniform(H, k, D)
            first = None
            for j in range(STEPS):
                _, score, records = contract(data, law, k)
                if score >= TARGET**2:
                    first = j+1
                    assert scores[extract(data, law, k)] >= score
                    break
                fitted_law = refit(law, records)
                after = rounded(data, fitted_law, k, BITS)
                mu = contract(data, fitted_law, k)[1]
                next_mu = contract(data, after, k)[1]
                assert next_mu >= mu >= score > 0
                count += 1
                if j == 0:
                    for current, value in ((fitted_law, mu), (after, next_mu)):
                        assert sum(prob(current, w, k)*scores[w] for w in paths) == value
                        compared += len(paths)
                    # Coarse grids may erase even perfect paths.
                    coarse = rounded(data, fitted_law, k, 1)
                    assert contract(data, coarse, k)[1] >= mu
                    drops += sum(scores[w] == 1 and not prob(coarse, w, k)
                                 for w in paths)
                law = after
            answer = search(3, truth, H, k, TARGET/4, gates=GATES, rounds=STEPS)
            assert (first is not None) == (answer is not None)
            if answer is not None:
                assert abs(score_direct(answer, truth)) >= TARGET
            exits[k].append(first)
    assert drops > 0
    return {"first_test": exits, "first_test_mixture": old, "bits": BITS,
            "cap": STEPS, "score_threshold": str(TARGET),
            "updates": count, "direct_comparisons": compared,
            "removed_exact_paths_one_bit": drops}


def moment_boundary():
    # Chronological algebraic normal form in four slots.
    words = []
    for m in range(16):
        a, b, c, d = (m >> i & 1 for i in range(4))
        terms = (a, a ^ b, a ^ c, a ^ b ^ c ^ d)
        w = [GATES[i+1] if bit else None for i, bit in enumerate(terms)]
        dest = []
        for x in range(8):
            y = x
            for g in w:
                y = act(y, g)
            assert y == x ^ (4*((m >> (x & 3)) & 1))
            dest.append(y)
        words.append((m.bit_count() % 2, dest, score_direct(w[::-1], table(0))**2))

    def moments(parity):
        selected = [(v, s) for p, v, s in words if p == parity]
        counts = [0]*8**4
        for perm, _ in selected:
            for x, y in product(range(8), repeat=2):
                counts[((x*8+y)*8+perm[x])*8+perm[y]] += 1
        mu = sum(s for _, s in selected)/len(selected)
        future = sum(s**2 for _, s in selected)/len(selected)/mu
        return counts, [str(mu), str(future), sum(s == 1 for _, s in selected)]

    ev, a = moments(0)
    od, b = moments(1)
    assert ev == od and a == ["1/4", "1", 2] and b == ["1/4", "1/4", 0]
    return {"equal_pair_entries": len(ev),
            "current_next_exact_count_even": a, "current_next_exact_count_odd": b}


if __name__ == "__main__":
    print(json.dumps({"runs": runs(), "boundary": moment_boundary()},
                     indent=2, sort_keys=True))
