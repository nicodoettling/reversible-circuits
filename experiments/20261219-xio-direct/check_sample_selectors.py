"""Finite check of Q202's signed panel estimates, on four sites."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import prod
import json

N = 4
VS = list(product((-1, 0, 1), repeat=N))
Z = [VS[i] for i in [40, 4, 27, 55, 62, 70]]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def panels(s, k, cap):
    # Uniform ordered samples without replacement: only two-site
    # marginals are used in (202.1).
    sites = list(permutations(range(N), k))
    for xs in sites:
        for eps in product((-1, 1), repeat=k):
            p = prod((1+e*N*s[x]/cap)/2 for x, e in zip(xs, eps))/len(sites)
            if p:
                estimate = [Q(0)]*N
                for x, e in zip(xs, eps):
                    estimate[x] = cap*e/k
                yield p, tuple(estimate)


def check(s, k):
    cap = N*max(map(abs, s))
    draws = list(panels(s, k, cap))
    assert sum(p for p, _ in draws) == 1
    assert tuple(sum(p*x[i] for p, x in draws) for i in range(N)) == s
    cov = [[sum(p*(x[i]-s[i])*(x[j]-s[j]) for p, x in draws)
            for i in range(N)] for j in range(N)]

    def variance(v):
        return dot(v, [dot(row, v) for row in cov])

    for v in VS:
        assert 0 <= variance(v) <= cap**2*dot(v, v)/(N*k)
    winner = max(Z, key=lambda a: dot(a, s))
    gap = {z: dot(winner, s)-dot(z, s) for z in Z}
    loss = sum(p*gap[max(Z, key=lambda z: dot(z, x))] for p, x in draws)
    pair_bound = sum(variance(tuple(i-j for i, j in zip(z, winner)))/gap[z]
                     for z in Z if gap[z])
    assert loss <= pair_bound
    assert loss**2 <= 4*cap**2*N/k  # G=N I
    return {"k": k, "positive_draws": len(draws), "loss": str(loss),
            "pair_bound": str(pair_bound)}


if __name__ == "__main__":
    cases = {"uniform": (1, -1, 1, -1), "weighted": (4, -3, 2, -1)}
    report = {name: [check(tuple(Q(x, sum(map(abs, vs))) for x in vs), k)
                     for k in range(1, N+1)] for name, vs in cases.items()}
    print(json.dumps(report, indent=2, sort_keys=True))
