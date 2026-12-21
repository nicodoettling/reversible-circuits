"""Exact finite checks of Q197; no security or timing claims."""

from fractions import Fraction as Q
from itertools import product
import json

from check_direction_flow import B, G, dot, fit, mix, move, unfold

ZERO = (0,) * len(B)
SIGNS = list(product((-1, 1), repeat=len(B)))


def scale(v, s):
    return tuple(s*x for x in v)


def normalize(v):
    sq = dot(v, v)
    if not sq:
        return v
    c = Q(1)
    while c*c < sq:
        c *= 2
    while c*c >= 4*sq:
        c /= 2
    return scale(v, 1/c)


def sym(vs):
    return [scale(v, sign) for v in vs for sign in (-1, 1)]


def choose(vs, s):
    return max(vs, key=lambda x: dot(x, s))


def support(vs, s):
    return dot(choose(vs, s), s)


def first_example():
    f = move(move(B, 1), 2)
    menus = [[f], [B], [B]]
    flag, z, _ = fit(menus, 8)
    assert flag == "separation" and z[0][0] == f and z[1][0] == ZERO
    recommendations = []
    for g in range(len(G)):
        acc = mix(move(z[0][0], g), z[1][0], -1)
        recommendations.append(normalize(acc))
    menus[1].extend(recommendations)
    flag, supply, _ = fit(menus, 8)
    assert flag == "supply"
    return unfold(menus, supply)


def adaptive():
    # Mix orthogonal fresh directions with jumps back toward the accumulated
    # state. Every price set is selected *after* seeing the proposed direction.
    acc = ZERO
    vectors = [tuple(1 - 2*((i & j).bit_count() % 2) for i in range(8))
               for j in range(8)]
    history = []
    for t in range(64):
        v = normalize(acc)
        g = 2
        u = move(vectors[t % 8], g)
        y = move(u, g)
        if dot(v, y):
            targets = sym([y])
        else:
            targets = [ZERO]
        q = choose(targets, acc)
        assert abs(dot(y, v)) <= support(targets, v)
        nxt = mix(acc, mix(y, q, -1), 1)
        assert dot(nxt, nxt) <= dot(acc, acc) + 4
        acc = nxt
        history.append((y, targets))
    worst = max(sum(dot(v, s) - support(z, s) for v, z in history) for s in SIGNS)
    assert worst**2 <= 4*len(history) and worst >= 0
    return {"rounds": len(history), "accumulator_sq": str(dot(acc, acc)),
            "worst_sum": str(worst), "signs": len(SIGNS)}


def grid_test():
    # All coefficient labels are fixed retrospectively, but the selector
    # uses only the currently available part of the prefix basis.
    x, y = move(B, 1), move(B, 2)
    prices = [sym([x]), sym([scale(x, Q(17, 50)), y]),
              sym([scale(mix(x, y, 1), Q(1, 2)), scale(y, Q(4, 5))]),
              sym([mix(scale(x, Q(2, 3)), y, Q(-1, 3)), y])]
    basis, stages = [], []
    for vs in prices:
        for v in vs:
            w = v
            for e in basis:
                w = mix(w, e, -dot(e, w)/dot(e, e))
            if dot(w, w):
                basis.append(normalize(w))
        stages.append(tuple(basis))
    assert list(map(len, stages)) == [1, 2, 2, 2]
    grid = 19  # deliberately coarse to make rounding visible
    worst = Q(0)
    for s in SIGNS:
        coeff = [Q(round(grid*dot(s, e)/dot(e, e)), grid) for e in basis]
        for es, vs in zip(stages, prices):
            guess = ZERO
            for c, e in zip(coeff, es):
                guess = mix(guess, e, c)
            loss = support(vs, s) - dot(s, choose(vs, guess))
            assert 0 <= loss <= Q(2*len(es), grid)
            worst = max(worst, loss)
    return {"dimensions": list(map(len, stages)), "grid_denominator": grid,
            "worst_loss": str(worst), "checks": len(SIGNS)*len(stages)}


if __name__ == "__main__":
    print(json.dumps({"two_step_fit": first_example(), "adaptive": adaptive(),
                      "moving_span": grid_test()}, indent=2, sort_keys=True))
