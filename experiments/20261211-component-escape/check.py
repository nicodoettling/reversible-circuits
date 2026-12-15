"""Exact small checks for component-escape claims; standard library only."""

from collections import defaultdict, deque
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
import platform
import subprocess


def comp(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inv(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def perm_model(n, kind):
    ident = tuple(range(n))
    ts = []
    for i, j in combinations(range(n), 2):
        t = list(ident)
        t[i], t[j] = t[j], t[i]
        ts.append(tuple(t))
    alphabet = ts if kind == "T" else sorted({comp(a, b) for a in ts for b in ts})
    group = list(permutations(range(n)))
    index = {g: i for i, g in enumerate(group)}
    table = [[index[comp(g, s)] for s in alphabet] for g in group]
    inverse = [index[inv(g)] for g in group]
    return {
        "label": f"{kind}_{n}", "alphabet": alphabet,
        "group_size": len(group), "identity": index[ident],
        "table": table, "inverse": inverse,
        "symbols": {index[s]: j for j, s in enumerate(alphabet)},
    }


def cyclic_model(q):
    letters = (0, 1, -1)
    return {
        "label": f"C_{q}", "alphabet": letters, "group_size": q,
        "identity": 0,
        "table": [[(g + s) % q for s in letters] for g in range(q)],
        "inverse": [(-g) % q for g in range(q)],
        "symbols": {s % q: j for j, s in enumerate(letters)},
    }


def evaluate(model, word):
    g = model["identity"]
    for s in word:
        g = model["table"][g][s]
    return g


def identity_words(model, m):
    if m == 0:
        return [()]
    out = []
    for prefix in product(range(len(model["alphabet"])), repeat=m - 1):
        g = evaluate(model, prefix)
        last = model["symbols"].get(model["inverse"][g])
        if last is not None:
            out.append(prefix + (last,))
    return out


def fibers(model, b):
    result = {}
    for k in range(2, b + 1):
        f = defaultdict(list)
        for w in product(range(len(model["alphabet"])), repeat=k):
            f[evaluate(model, w)].append(w)
        result[k] = f
    return result


def components(model, m, b):
    states = identity_words(model, m)
    remaining = set(states)
    baths = fibers(model, min(b, m))
    sizes, labels = [], []
    while remaining:
        root = min(remaining)
        remaining.remove(root)
        queue = deque([root])
        size = 0
        component_labels = set()
        while queue:
            w = queue.popleft()
            size += 1
            assert evaluate(model, w) == model["identity"]
            if model["label"].startswith("C_"):
                component_labels.add(sum(model["alphabet"][i] for i in w))
            for k, f in baths.items():
                for i in range(m - k + 1):
                    for replacement in f[evaluate(model, w[i:i + k])]:
                        v = w[:i] + replacement + w[i + k:]
                        if v in remaining:
                            remaining.remove(v)
                            queue.append(v)
        sizes.append(size)
        if component_labels:
            labels.append(sorted(component_labels))
    return {"model": model["label"], "m": m, "b": b,
            "alphabet_size": len(model["alphabet"]),
            "states": len(states), "components": len(sizes),
            "component_sizes": sorted(sizes), "integer_labels": labels}


def sweep_checks(model, max_m):
    e = model["identity"]
    idle = model["symbols"][e]
    normal = {e: ()}
    queue = deque([e])
    while queue:
        g = queue.popleft()
        for s, h in enumerate(model["table"][g]):
            if h not in normal:
                normal[h] = normal[g] + (s,)
                queue.append(h)
    diameter = max(map(len, normal.values()))
    cases, moves = 0, 0
    for m in range(max_m + 1):
        for word in product(range(len(model["alphabet"])), repeat=m):
            w = list(word)
            endpoint = evaluate(model, w)
            frozen = 0
            while m - frozen > diameter + 1:
                old = w[frozen:frozen + diameter + 1]
                representative = normal[evaluate(model, old)]
                replacement = (idle,) + representative + (idle,) * (diameter - len(representative))
                assert len(replacement) == len(old)
                w[frozen:frozen + diameter + 1] = replacement
                assert evaluate(model, w) == endpoint
                frozen += 1
                moves += 1
            tail_length = m - frozen
            representative = normal[endpoint]
            assert len(representative) <= tail_length
            w[frozen:] = (idle,) * (tail_length - len(representative)) + representative
            assert len(w) == m and evaluate(model, w) == endpoint
            assert tuple(w) == (idle,) * (m - len(representative)) + representative
            cases += 1
    return {"model": model["label"], "diameter": diameter,
            "max_m": max_m, "all_endpoint_words_checked": cases,
            "intermediate_sweep_moves": moves}


def main():
    results = {"metadata": {
        "commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "python": platform.python_version(), "dependencies": "standard library",
        "command": "python3 -B experiments/20261211-component-escape/check.py",
        "seed": None, "method": "deterministic complete enumeration",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }}
    transposition_checks = []
    for n, m, expected in ((2, 0, 1), (2, 2, 1), (3, 3, 0), (3, 4, 27), (4, 4, 120), (4, 6, 3936)):
        r = components(perm_model(n, "T"), m, 2)
        assert r["states"] == expected
        assert r["components"] == (1 if expected else 0)
        transposition_checks.append(r)
    results["transposition_pair"] = transposition_checks
    b_checks = []
    for n, m in ((2, 0), (2, 3), (3, 1), (3, 3), (4, 3), (4, 4), (5, 3), (5, 4), (6, 3)):
        r = components(perm_model(n, "B"), m, 2)
        assert r["components"] == 1
        b_checks.append(r)
    results["two_transposition_alphabet"] = b_checks
    c5, c7 = cyclic_model(5), cyclic_model(7)
    old = components(c5, 10, 2)
    assert old["components"] == 5
    assert all(len(x) == 1 for x in old["integer_labels"])
    # Equal products at every allowed length have identical equality tables.
    for k in (1, 2):
        words = list(product(range(3), repeat=k))
        for u in words:
            for v in words:
                assert (evaluate(c5, u) == evaluate(c5, v)) == (evaluate(c7, u) == evaluate(c7, v))
    new = components(c5, 10, 3)
    assert new["components"] == 1
    sharp = components(c7, 7, 3)
    assert sharp["components"] > 1
    fixed = components(c7, 7, 4)
    assert fixed["components"] == 1
    results["short_relation_and_diameter"] = [old, new, sharp, fixed]
    results["diameter_sweep"] = [sweep_checks(c5, 7), sweep_checks(c7, 7)]
    # Distinct B gates have different numbers of two-transposition lifts.
    m = perm_model(5, "T")
    multiplicity = defaultdict(int)
    for a, b in product(range(len(m["alphabet"])), repeat=2):
        multiplicity[evaluate(m, (a, b))] += 1
    histogram = defaultdict(int)
    for count in multiplicity.values():
        histogram[count] += 1
    assert dict(histogram) == {10: 1, 3: 20, 2: 15}
    results["B5_lift_multiplicity_histogram"] = dict(histogram)
    target = Path(__file__).with_name("results.json")
    target.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "passed", "results": str(target),
                      "B5_m4_identity_words": b_checks[7]["states"],
                      "cyclic_before_after_components": [old["components"], new["components"]]}))


if __name__ == "__main__":
    main()
