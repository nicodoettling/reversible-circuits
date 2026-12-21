"""Q196 exact signed-flow examples. Directions live on eight physical inputs."""

from fractions import Fraction as Q
import json
from itertools import product

from word_filter import act

G = [None, (2, 1), (2, 2)]
B = tuple(1-2*(x >> 2) for x in range(8))


def move(v, g):
    return tuple(v[act(i, G[g])] for i in range(len(v)))


def dot(a, b):
    return Q(sum(x*y for x, y in zip(a, b)), len(a))


def mix(a, b, t):
    return tuple(x+t*y for x, y in zip(a, b))


def residual(menus, edges):
    out = [{j: (0,)*len(B) for j in range(len(vs))} for vs in menus[:-1]]
    out[0][0] = menus[0][0]
    for i, stage in enumerate(edges):
        for (a, g, j, sign), val in stage.items():
            w = menus[i+1][j]
            out[i][a] = mix(out[i][a], move(w, g), -sign*val)
            if i+1 < len(out):
                out[i+1][j] = mix(out[i+1][j], w, val)
    return out


def price(menus, z):
    maximizing = []
    for i, left in enumerate(menus[:-1]):
        best, key = 0, None
        for a, g, j, sign in product(range(len(left)), range(len(G)),
                                      range(len(menus[i+1])), (-1, 1)):
            v = menus[i+1][j]
            gain = sign*dot(z[i][a], move(v, g))
            if i+1 < len(z):
                gain -= dot(z[i+1][j], v)
            if gain > best:
                best, key = gain, (a, g, j, sign)
        maximizing.append((best, key))
    return maximizing


def fit(menus, budget):
    edges = [{} for _ in menus[:-1]]
    for t in range(2000):
        z = residual(menus, edges)
        cost = sum(dot(v, v) for stage in z for v in stage.values())
        if cost*sum(map(len, menus[:-1])) <= Q(1, 64):
            return "supply", edges, t
        replies = price(menus, z)
        rho = dot(z[0][0], menus[0][0])
        if rho-budget*sum(x for x, _ in replies) >= cost/2:
            return "separation", z, t
        rate = Q(2, t+2)
        for stage, (_, key) in zip(edges, replies):
            for e in stage:
                stage[e] *= 1-rate
            if key is not None:
                stage[key] = stage.get(key, 0) + rate*budget
    raise AssertionError("bounded example did not reach either branch")


def unfold(menus, edges):
    flows = [{0: Q(1)}]
    for stage in edges:
        flows.append({j: sum(val for key, val in stage.items() if key[2] == j)
                      for j in range(len(menus[len(flows)]))})
    current = [((), 0, 1, Q(1))]
    for i, stage in enumerate(edges):
        nxt = []
        for path, a, polarity, mass in current:
            for (p, g, b, s), v in stage.items():
                if p == a and v:
                    nxt.append((path+(g,), b, polarity*s, mass*v/flows[i][a]))
        current = nxt
    value = (0,)*len(B)
    for path, _, polarity, mass in current:
        vector = B
        for g in reversed(path):
            vector = move(vector, g)
        value = mix(value, vector, polarity*mass)
    total = sum(v for _, _, _, v in current)
    delta = mix(value, menus[0][0], -1)
    assert dot(delta, delta) <= Q(1, 64)
    assert total <= sum(flows[-1].values())
    return len(current), str(total), str(dot(delta, delta))


def check():
    f = move(move(B, 1), 2)
    menus = [[f], [B], [B]]
    flag, z, t = fit(menus, 8)
    assert flag == "separation"
    rho = dot(f, z[0][0])
    # Here every second-cut price vector is zero. Insert all nonzero
    # directions with the prescribed gap, without learning a spelling.
    assert not any(z[1][0])
    missed = []
    for g in range(len(G)):
        v = move(z[0][0], g)
        if dot(v, v) >= rho/8:
            menus[1].append(v)
    for a, b in product(range(len(G)), repeat=2):
        if move(move(B, b), a) == f:
            assert move(f, a) in menus[1][1:]
            missed.append((a, b))
    flag, fit_edges, steps = fit(menus, 8)
    assert flag == "supply"
    generated = unfold(menus, fit_edges)

    other = move(B, 1)
    directions = [tuple(Q(x+s*y, 2) for x, y in zip(B, other)) for s in (1, -1)]
    menus = [[B], directions, [B]]
    edges = [{(0, 0, j, 1): Q(1) for j in (0, 1)},
             {(j, g, 0, 1-2*j*g): Q(1, 2) for j, g in product((0, 1), repeat=2)}]
    assert all(not any(x) for stage in residual(menus, edges) for x in stage.values())
    cancel = unfold(menus, edges)
    assert cancel == (4, "2", "0")
    return {"first_step": t, "separated_true_paths": missed, "new_fit_steps": steps,
            "paths_mass_mse": generated, "cancelling_paths_mass_mse": cancel}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
