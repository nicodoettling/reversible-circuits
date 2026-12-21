"""Q193. Exhaustive direction averaging and weighted counter arithmetic."""

import json
from itertools import product
from math import lcm
from random import Random

from check_word_frame import dot, walsh
from word_filter import alphabet, act


def directions(n):
    size = 1 << n
    for a in range(1, size):
        for b in range(1, size):
            if a == b:
                continue
            plane = [0, a, b, a ^ b]
            for c in range(1, size):
                if c in plane:
                    continue
                basis = plane+[u ^ c for u in plane]
                for i in range(n):
                    if 1 << i not in basis:
                        basis += [v ^ (1 << i) for v in basis]
                yield basis


def averaging():
    rows = []
    for n, seed in ((3, 10), (4, 15), (4, 24), (5, 37)):
        size = 1 << n
        rng = Random(seed)
        gates = rng.choices(alphabet(n), k=n*n)
        images = list(range(size))
        for gate in gates:
            images = [act(x, gate) for x in images]
        target = [1, -1]*(size//2)
        rng.shuffle(target)
        f = [0]*size
        for x, y in enumerate(images):
            f[y] = target[x]
        spectrum = walsh(f)
        terms = sorted(range(size), key=lambda i: -abs(spectrum[i]))[:size//4]
        mass = sum(spectrum[i]**2 for i in terms)
        sign = [[1-2*dot(b, v) for v in range(8)] for b in range(8)]
        score = [sum(spectrum[i]*(1-2*dot(i, y)) for i in terms) for y in range(size)]
        rho, threshold = max((sum(f[j]*(1 if s >= c else -1) for j, s in enumerate(score)), c)
                             for c in set(score) | {max(score)+1})
        assert rho*size >= mass
        g = [1 if s >= threshold else -1 for s in score]
        total = count = 0
        best = -size-1
        for basis in directions(n):
            # Low three bits index the changing part of each coset.
            blocks = [basis[j:j+8] for j in range(0, size, 8)]
            transformed = [walsh([f[i] for i in coset]) for coset in blocks]
            for b in range(1, 8):
                for pin in range(8):
                    weight = sign[b][pin]*sum(vec[b]*g[coset[pin]]
                                              for vec, coset in zip(transformed, blocks))
                    total += weight
                    count += 1
                    if weight > best:
                        best = weight
                        answer = [0]*size
                        for coset in blocks:
                            for z, i in enumerate(coset):
                                answer[i] = sign[b][z ^ pin]*g[coset[pin]]
                        assert sum(target[x]*answer[images[x]] for x in range(size)) == best
        assert total*8*(size-1) == count*rho*size
        assert best*count >= total
        rows.append({"n": n, "seed": seed, "cases": count, "size": size,
                     "test_sum": rho, "extracted_sum": best, "mass_numerator": mass})
    return rows


def cycle(n, *entries):
    g = list(range(n))
    for a, b in zip(entries, entries[1:]+entries[:1]):
        g[a] = b
    return g


def compose(left, right):
    return [left[y] for y in right]


def inv(g):
    return [g.index(i) for i in range(len(g))]


def counters():
    weights = (0, 7, 3, 25, 4)
    moduli = (8, 9, 5)
    big = lcm(*moduli)
    assert big > sum(weights)
    cases = comparisons = 0
    for values in product(range(2), repeat=len(weights)):
        raw = sum(v*a for v, a in zip(values, weights))
        lifted = 0
        for q in moduli:
            # One selector bit plus the three data bits; two disjoint output triples.
            n = 16
            p, p1 = q+3, q+4
            rho = cycle(n, *range(q))
            if q % 2 == 0:
                rho = compose(rho, cycle(n, p, p1))
            step = list(range(n))
            for v, a in zip(values, weights):
                for _ in range((v*a) % q):
                    step = compose(rho, step)
            assert step[0] == raw % q
            trans = compose(cycle(n, 0, q), cycle(n, p, p1))
            left = compose(step, compose(trans, inv(step)))
            for j in range(q):
                right = cycle(n, j, q+1, q+2)
                move = compose(left, compose(right, compose(inv(left), inv(right))))
                assert move == (cycle(n, q, q+1, j) if raw % q == j else list(range(n)))
                # Embed and compose the two completed words on the same bank.
                whole = list(range(n))
                for s in (0, 1):
                    output = [8*s+i for i in range(3)]
                    internal = [q, q+1, j]
                    names = internal+[x for x in range(n) if x not in internal]
                    labels = output+[x for x in range(n) if x not in output]
                    rename = [labels[names.index(x)] for x in range(n)]
                    whole = compose(compose(rename, compose(move, inv(rename))), whole)
                expected = compose(cycle(n, 0, 1, 2), cycle(n, 8, 9, 10))
                assert whole == (expected if move[q] != q else list(range(n)))
                if move[q] != q:
                    lifted += (j*pow(big//q, -1, q)*(big//q)) % big
                cases += 1
        for threshold in range(sum(weights)+2):
            predicted = any(k*big+threshold <= lifted < (k+1)*big
                            for k in range(len(moduli)))
            assert predicted == (raw >= threshold)
            comparisons += 1
    return {"residue_actions": cases, "thresholds": comparisons,
            "moduli": moduli, "weights": weights}


if __name__ == "__main__":
    print(json.dumps({"averaging": averaging(), "counter": counters()},
                     indent=2, sort_keys=True))
