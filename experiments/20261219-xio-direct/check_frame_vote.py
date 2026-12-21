"""Q192. Exact projection, common pinning and weighted phase arithmetic only."""

from fractions import Fraction as Q
import json
from math import lcm
from random import Random

from check_word_frame import dot, walsh
from word_filter import act, alphabet


def check():
    n, r = 5, 2
    size, rows = 1 << n, 1 << (n-r)
    moduli = [16, 9, 5, 7, 11]
    big = lcm(*moduli)
    coeff = round(Q(-big, 4*size))
    residues = [pow(big//m, -1, m) for m in moduli]
    tests = pins = strict = incomparable = 0
    for seed in range(4):
        rng = Random(192+seed)
        gates = rng.choices(alphabet(n), k=12*seed)
        images = list(range(size))
        for g in gates:
            images = [act(x, g) for x in images]
        for mask in range(1 << rows):
            truth = [1-2*(mask >> u & 1) for u in range(rows)]
            transformed = [0]*size
            for z, y in enumerate(images):
                transformed[y] = truth[z % rows]*(1-2*(z >> (n-1)))
            c = walsh(transformed)
            rank = sorted(range(size), key=lambda a: -abs(c[a]))
            for k in (1, 4, 16, 32):
                active = rank[:k]
                mass = sum(c[a]**2 for a in active)
                # Arrays use units of 1/size; objective uses 1/(2*rows*size^2).
                candidates = []
                for t in range(1 << r):
                    y = [(1-2*(t >> (r-1))) *
                         sum(c[a]*(1-2*dot(a, images[t*rows+u])) for a in active)
                         for u in range(rows)]
                    obj = sum(2*size*f*b-b*b for f, b in zip(truth, y))
                    candidates.append((obj, t, y))
                    pins += 1
                assert sum(q for q, _, _ in candidates) == size*mass
                obj, _, chosen = max(candidates, key=lambda x: x[0])
                assert obj >= rows*mass
                strict += obj > rows*mass
                incomparable += candidates[0][0] < rows*mass
                score = 0
                for f, b in zip(truth, chosen):
                    turn = (size-b) % (4*size)
                    response = size - min(turn, 4*size-turn)
                    # Check the high-bit disagreement over a full dirty register.
                    disagreements = sum(((x+turn) % (4*size) < 2*size) != (x < 2*size)
                                        for x in range(4*size))
                    assert 4*response == 4*size-2*disagreements
                    score += response*f
                    phase = sum(coeff*e*(b % m)*(big//m)
                                for e, m in zip(residues, moduli))
                    assert (phase-coeff*b) % big == 0
                    assert abs(4*size*coeff*b+big*b) <= 2*size*abs(b)
                assert 2*size*score >= obj
                tests += 1
    return {"n": n, "r": r, "lengths": [0, 12, 24, 36], "seeds": list(range(192, 196)),
            "tested": tests, "pins": pins, "strict": strict,
            "first_pin_below_average": incomparable, "moduli": moduli}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
