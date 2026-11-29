"""Finite exact referee checks for the signed bridge lemma and K144 witnesses."""

import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

from k144_v1 import SYMBOLS, eval_word
from small_reference_v1 import point_from_seed


def compose(x, y):
    return tuple(x[b] for b in y)


def count_returns(gates, signs, maximum=32):
    identity = tuple(range(len(gates[0])))
    layer = {identity: 1}
    returns = [1]
    for _ in range(maximum):
        new = Counter()
        for g, count in layer.items():
            for a, sign in zip(gates, signs):
                new[compose(g, a)] += sign * count
        returns.append(new[identity])
        layer = new
    return returns


def sign_assignments(orbits):
    for bits in product((-1, 1), repeat=max(orbits) + 1):
        yield tuple(bits[orb] for orb in orbits)


def small_group(name, gates, orbits):
    d = len(gates)
    z = count_returns(gates, [1] * d)
    rows = 0
    negative = 0
    cases = []
    for sign in sign_assignments(orbits):
        signed = count_returns(gates, sign)
        qualifying = []
        for length in (2, 4, 6, 8):
            if abs(signed[length]) == z[length]:
                continue
            assert (z[length] + signed[length]) % 2 == 0
            for m in range(length, 33, 2):
                k = m // length
                if k % 2 == 0:
                    k -= 1
                assert abs(signed[m]) * (d ** length) ** k <= z[m] * (d ** length - 2) ** k
                rows += 1
                negative += signed[m] < 0
            qualifying.append(length)
        cases.append({"sign": sign, "opposite_return_lengths": qualifying})
    for m in range(6, 33, 2):
        # p_(m-5)^2 <= p_(m-6)*p_(m-4), denominators cancel.
        assert z[m - 5] ** 2 <= z[m - 6] * z[m - 4]
        for r in (2, 3):
            assert z[m] >= d ** r * z[m - 2*r]
        # d Z_(m-5)/Z_m <= d^(-3/2) after squaring.
        assert d ** 5 * z[m - 5] ** 2 <= z[m] ** 2
    return {"name": name, "alphabet": gates, "inverse_orbits": orbits,
            "return_counts": z, "allowed_signs": cases, "C1_comparisons": rows,
            "negative_signed_returns_in_comparisons": negative}


def witnesses(s):
    # Independently count each symbol as a literal and use the frozen action.
    points = [point_from_seed(s, j + 1000) for j in range(20)]
    k_side = 2 ** (3 * s) - 1
    points.extend([(1,) * 6, (k_side,) * 6, (0, 1, 1, 1, 1, 1)])
    for target in SYMBOLS:
        h, i, j, c = target
        k = 3 - i - j
        x = (h, i, k, c)
        y = (h, k, j, "I")
        word = (x, y, x, y, target)
        assert {a for a, val in Counter(word).items() if val % 2} == {target}
        assert all(eval_word(s, word, p) == p for p in points)
    return {"s": s, "relations_checked": len(SYMBOLS), "points_per_word": len(points)}


def execute():
    e = (0, 1)
    g = (1, 0)
    groups = [
        ("C2 duplicated identity and swap", [e, e, g, g], (0, 1, 2, 3)),
        ("C5 with inverse pairs", [tuple((x+a) % 5 for x in range(5)) for a in (1, -1, 2, -2)], (0, 0, 1, 1)),
        ("V4 regular", [tuple(x ^ a for x in range(4)) for a in range(4)], (0, 1, 2, 3)),
        ("S3 with identity and three transpositions", [(0,1,2),(1,0,2),(0,2,1),(2,1,0)], (0,1,2,3)),
    ]
    # C2 duplicate model, L=2,k=2,m=4,r=0: spectral weights at 1 and 0 each 1/2.
    c = Fraction(2, 16)
    rhs = (1-c) ** 2 / 2
    lhs = ((1-c) ** 2 + c ** 2) / 2
    assert lhs > rhs
    # CP-1: the pooled mass and conditional residual incidence on one branch.
    a = Fraction(21, 2000)
    b = Fraction(1, 20)
    gamma = Fraction(1, 10)
    assert 2*(a+b)+Fraction(879,1000) == 1
    assert a > gamma**2 and 2*b == gamma and a+b < gamma
    assert a / (a+2*b) == Fraction(21, 221) < gamma
    return {
        "groups": [small_group(*row) for row in groups],
        "model_witnesses": [witnesses(s) for s in (15, 16)],
        "even_k_spectral_step_counterexample": {
            "group": "C2 duplicated identity and swap", "c": str(c), "k": 2,
            "lhs_diagonal": str(lhs), "proposed_upper_bound": str(rhs),
        },
        "CP1": {"marginal_product": str(gamma**2), "event": str(a),
                "second_residual_incidence": "21/221"},
        "verdict": "passed",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    output = parser.parse_args().output
    if output.exists():
        raise FileExistsError(output)
    data = execute()
    temp = output.with_suffix(output.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2) + "\n")
    temp.replace(output)
    print(data["verdict"], sum(row["C1_comparisons"] for row in data["groups"]), "C1 inequalities")
