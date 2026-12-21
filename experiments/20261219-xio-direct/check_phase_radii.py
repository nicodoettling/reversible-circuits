"""Finite graph and analytic profile checks of Q176."""

import json
from itertools import permutations, product
from math import ceil, exp, log


def has_cycle(graph):
    live = set(graph)
    while live:
        free = {v for v in live if not live.intersection(graph[v])}
        if not free:
            return True
        live -= free
    return False


def check_graph():
    count = genuine = cyclic = 0
    for n in (2, 3):
        group = list(permutations(range(n)))
        for p, a, b, c in product(group, repeat=4):
            graph = {(t, i): set() for t in range(3) for i in range(n)}
            for i in range(n):
                graph[0, i].add((1, a[i]))
                graph[1, i].add((2, b[i]))
                for j in range(p.index(c[i])+1, n):
                    graph[2, i].add((0, j))
            real = all(c[b[a[i]]] == p[i] for i in range(n))
            cycle = has_cycle(graph)
            # If P^-1 Q is a different permutation it decreases somewhere,
            # giving a cycle already through that one index.
            assert cycle != real
            count += 1
            genuine += real
            cyclic += cycle
    return count, genuine, cyclic


def check_interval():
    # Separate output coordinates exp(x+i theta) and sqrt(3) exp(-x-i theta).
    # Three unit multiples realize the second squared component.
    def value(x):
        return log(exp(2*x)+3*exp(-2*x))

    delta, w, box = .5, 2, 1
    sigma = delta/(64*w)
    h = delta/(8*(w+1)**2)
    diameter = 2*box
    steps = ceil(4*diameter**2/(h*delta))+1
    x = 0.
    total = grad = 0.
    best = value(x)
    for _ in range(steps):
        v = value(x)
        g = (value(x+sigma)-value(x-sigma))/(2*sigma)
        assert abs(g) <= w+1e-10
        best = min(v, best)
        total += v-g*x
        grad += g
        x = max(-box, min(box, round((x-h*g)*2**24)/2**24))
    lower = total/steps-box*abs(grad/steps)-delta/8
    upper = best+delta/16
    optimum = log(2*3**.5)
    assert lower <= optimum <= upper and upper-lower < delta
    assert abs(best-optimum) < 1e-8
    return {"steps": steps, "optimum_rounded": round(optimum, 7),
            "lower_rounded": round(lower, 7), "upper_rounded": round(upper, 7)}


if __name__ == "__main__":
    graph, good, bad = check_graph()
    print(json.dumps({"graphs": graph, "genuine_acyclic": good,
                      "other_cyclic": bad, "analytic_profile": check_interval()}, indent=2))
