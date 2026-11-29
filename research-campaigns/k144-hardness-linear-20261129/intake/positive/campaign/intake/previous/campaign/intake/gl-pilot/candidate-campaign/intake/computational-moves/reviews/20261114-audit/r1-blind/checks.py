"""Independent exact checks of the frozen statement-only T1-T8 input."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
import hashlib
import json
from pathlib import Path
import platform
import sys


HERE = Path(__file__).resolve().parent
INPUT_HASH = "042e4784afbf07fd5259ae815e1b557d8cb571eaccf242117bdccb9052c59c4e"
COUNTS = Counter()


def tv(p, q):
    return sum((abs(p.get(x, 0) - q.get(x, 0)) for x in p.keys() | q.keys()), F(0)) / 2


def law(xs):
    counts = Counter(xs)
    return {x: F(v, len(xs)) for x, v in counts.items()}


class Group:
    def __init__(self, elements, mul, identity):
        self.elements = tuple(elements)
        self.mul = mul
        self.e = identity
        self.inv = {g: next(h for h in elements if mul(g, h) == identity) for g in elements}

    def evaluate(self, symbols, word):
        g = self.e
        for i in word:
            g = self.mul(g, symbols[i])
        return g


def cyclic(n):
    return Group(tuple(range(n)), lambda a, b: (a + b) % n, 0)


def symmetric(n):
    return Group(tuple(permutations(range(n))), lambda a, b: tuple(a[b[i]] for i in range(n)), tuple(range(n)))


def models():
    for n in range(1, 6):
        group = cyclic(n)
        for size in range(1, 4):
            for symbols in combinations_with_replacement(group.elements, size):
                for hsize in range(1, n + 1):
                    if n % hsize == 0:
                        subgroup = tuple(range(0, n, n // hsize))
                        coset = {group.mul(symbols[0], h) for h in subgroup}
                        if set(symbols) <= coset:
                            yield f"C{n}:{symbols}:H{hsize}", group, symbols, subgroup, 4
    group = symmetric(3)
    alternating = tuple(g for g in group.elements if sum(g[i] > g[j] for i in range(3) for j in range(i + 1, 3)) % 2 == 0)
    for size in range(1, 4):
        for symbols in combinations_with_replacement(group.elements, size):
            for subgroup in ((group.e,), alternating, group.elements):
                if set(symbols) <= {group.mul(symbols[0], h) for h in subgroup}:
                    yield f"S3:{symbols}:H{len(subgroup)}", group, symbols, subgroup, 4
    for n in (3, 4):
        group = symmetric(n)
        symbols = tuple(g for g in group.elements if sum(g[i] != i for i in range(n)) == 2)
        alternating = tuple(g for g in group.elements if sum(g[i] > g[j] for i in range(n) for j in range(i + 1, n)) % 2 == 0)
        yield f"S{n}:all-transpositions", group, symbols, alternating, 6


def check_groups():
    failures = []
    selected = []
    for name, group, symbols, subgroup, enum_max in models():
        COUNTS["group_models"] += 1
        n, size = len(subgroup), len(symbols)
        p = [{group.e: F(1)}]
        cosets, chisq, epsinf, distance = [], [], [], []
        apower = group.e
        for j in range(9):
            if j:
                nxt = defaultdict(F)
                for g, weight in p[-1].items():
                    for s in symbols:
                        nxt[group.mul(g, s)] += weight / size
                p.append(dict(nxt))
                apower = group.mul(apower, symbols[0])
            coset = {group.mul(apower, h) for h in subgroup}
            assert p[j].keys() <= coset
            cosets.append(coset)
            chisq.append(n * sum((v * v for v in p[j].values()), F(0)) - 1)
            epsinf.append(max(abs(n * p[j].get(g, 0) - 1) for g in coset))
            distance.append(sum((abs(n * p[j].get(g, 0) - 1) for g in coset), F(0)) / (2 * n))
            assert size**j * (1 + chisq[j]) >= n
            if j:
                assert chisq[j] <= chisq[j - 1]
            COUNTS["T3_T4_norm_support_checks"] += 1
        symmetric_law = Counter(symbols) == Counter(group.inv[s] for s in symbols)
        for j1 in range(5):
            for j2 in range(5):
                assert epsinf[j1 + j2] ** 2 <= chisq[j1] * chisq[j2]
                COUNTS["T3_convolution_checks"] += 1
        if symmetric_law:
            for j in range(5):
                assert n * p[2 * j].get(group.e, 0) - 1 == chisq[j]
                COUNTS["T3_return_checks"] += 1
        words = {}
        fibers = {}
        for j in range(enum_max + 1):
            words[j] = list(product(range(size), repeat=j))
            fibers[j] = defaultdict(list)
            for w in words[j]:
                fibers[j][group.evaluate(symbols, w)].append(w)
        for m in range(1, enum_max + 1):
            bridge_words = fibers[m].get(group.e, [])
            if not bridge_words:
                COUNTS["infeasible_bridge_cases"] += 1
                continue
            u = law(bridge_words)
            for r in range(m + 1):
                k = m - r
                q = defaultdict(F)
                for w in words[k]:
                    completions = fibers[r].get(group.inv[group.evaluate(symbols, w)], [])
                    if completions:
                        for b in completions:
                            q[w + b] += F(1, size**k * len(completions))
                    else:
                        q["FAIL"] += F(1, size**k)
                actual = tv(u, dict(q))
                prefix = law([w[:k] for w in bridge_words])
                assert actual == tv(prefix, law(words[k]))
                pm = p[m][group.e]
                formula = sum((pg * abs(p[r].get(group.inv[g], 0) / pm - 1) for g, pg in p[k].items()), F(0)) / 2
                assert actual == formula
                COUNTS["T1_exact_word_checks"] += 1
                if q.get("FAIL", 0):
                    COUNTS["T1_failure_atom_cases"] += 1
                    if len(failures) < 4:
                        failures.append({"model": name, "m": m, "r": r, "failure_mass": str(q["FAIL"]), "tv": str(actual)})
                if epsinf[r] < 1:
                    epsilon = epsinf[r]
                    assert not q.get("FAIL", 0)
                    assert actual <= epsilon / (1 - epsilon)
                    for w, pu in u.items():
                        ratio = pu / q[w]
                        assert (1 - epsilon) / (1 + epsilon) <= ratio <= (1 + epsilon) / (1 - epsilon)
                    COUNTS["T2_epsilon_checks"] += 1
                eta_squared = chisq[k] * chisq[r]
                if eta_squared < 1:
                    # Squaring only nonnegative sides checks the irrational bound exactly.
                    left = actual - distance[r]
                    if left > 0:
                        assert left**2 <= eta_squared * (actual + 1 + distance[k]) ** 2
                        assert left**2 <= eta_squared * (actual + 1) ** 2
                    COUNTS["T2_chi_checks"] += 1
                for start in range(m):
                    window = law([tuple(w[(start + i) % m] for i in range(k)) for w in bridge_words])
                    assert tv(window, law(words[k])) == actual
                if k:
                    shorter = law([w[:k - 1] for w in bridge_words])
                    assert tv(shorter, law(words[k - 1])) <= actual
                COUNTS["T4_window_checks"] += 1
                if symmetric_law and 2 * r <= m and chisq[r] < 1:
                    c = chisq[r]
                    left = actual * (1 - c) - 2 * c
                    if left > 0:
                        assert (2 * left) ** 2 <= c
                    COUNTS["T3_final_bound_checks"] += 1
            if name.startswith("S4:all") or name.startswith("S3:all"):
                selected.append({"model": name, "m": m, "identity_words": len(bridge_words), "identity_ok": True})
    return {"failure_atom_examples": failures, "transposition_bridge_counts": selected}


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, parts - 1):
                yield (first,) + tail


def row_laws(n, denominator):
    return [tuple(F(x, denominator) for x in v) for v in compositions(denominator, n)]


def partitions(n):
    def recurse(prefix):
        if len(prefix) == n:
            yield prefix
        else:
            for x in range(max(prefix, default=-1) + 2):
                yield from recurse(prefix + (x,))
    yield from recurse(())


def check_security():
    for n in range(1, 5):
        for labels in partitions(n):
            fibers = [[i for i in range(n) if labels[i] == h] for h in range(max(labels) + 1)]
            for denominator in (2, 3):
                choices = [row_laws(len(fiber), denominator) for fiber in fibers]
                for rows in product(*choices):
                    f = {}
                    iid_pair, hybrid, factors = defaultdict(F), defaultdict(F), defaultdict(F)
                    for fiber, row in zip(fibers, rows):
                        for i, x in enumerate(fiber):
                            f[x] = F(len(fiber), n) * row[i]
                            for j, y in enumerate(fiber):
                                iid_pair[x, y] = F(1, n * len(fiber))
                                hybrid[x, y] = F(1, n) * row[j]
                                factors[x, y] = F(len(fiber), n) * row[i] * row[j]
                    e0 = tv(f, {x: F(1, n) for x in range(n)})
                    e1 = tv(dict(hybrid), dict(iid_pair))
                    e2 = tv(dict(factors), dict(iid_pair))
                    assert e1 <= e0 + e2
                    assert e0 <= e1
                    assert e2 <= 2 * e1
                    assert e0 <= e2
                    COUNTS["T6_conditional_models"] += 1
    for n in range(1, 4):
        choices = row_laws(n, 2)
        u = {i: F(1, n) for i in range(n)}
        for rows in product(choices, repeat=n):
            distributions = [dict(enumerate(row)) for row in rows]
            averaged = {i: sum((row[i] for row in rows), F(0)) / n for i in range(n)}
            stat = tv(averaged, u)
            forget = max(tv(p, q) for p in distributions for q in distributions)
            hb = max(tv(p, u) for p in distributions)
            assert hb <= stat + forget and stat <= hb and forget <= 2 * hb
            COUNTS["T7_refresh_kernels"] += 1
    u = {(a, b): F(1, 4) for a, b in product(range(2), repeat=2)}
    row = {(0, 0): F(1, 2), (1, 0): F(1, 2)}
    expectation = lambda p, d: sum((p[x] * d(x) for x in p), F(0))
    for test in (lambda w: 0, lambda w: 1, lambda w: w[0], lambda w: 1 - w[0]):
        assert expectation(u, test) == expectation(row, test)
    assert tv(u, row) == F(1, 2)
    # One rare fiber has two words; the other fourteen-word fiber is uniform.
    rho = F(1, 8)
    rare_f, rare_p, rare_h, rare_r = defaultdict(F), defaultdict(F), defaultdict(F), defaultdict(F)
    for fiber in (tuple(range(14)), (14, 15)):
        conditional_f = {x: F(1, 14) if len(fiber) == 14 else F(int(x == 14)) for x in fiber}
        for x in fiber:
            rare_f[x] = F(len(fiber), 16) * conditional_f[x]
            for y in fiber:
                rare_p[x, y] = F(1, 16 * len(fiber))
                rare_h[x, y] = F(1, 16) * conditional_f[y]
                rare_r[x, y] = F(len(fiber), 16) * conditional_f[x] * conditional_f[y]
    rare_e0 = tv(dict(rare_f), {x: F(1, 16) for x in range(16)})
    rare_e1 = tv(dict(rare_h), dict(rare_p))
    rare_e2 = tv(dict(rare_r), dict(rare_p))
    assert (rare_e0, rare_e1, rare_e2) == (rho / 2, rho / 2, 3 * rho / 4)
    rare = {"endpoint_mass": str(rho), "PF0": str(rare_e0), "PF1": str(rare_e1), "PU2": str(rare_e2), "bad_fiber_HB": "1/2"}
    return {"finite_class_perfect_nonuniform": {"class": ["constant 0", "constant 1", "first coordinate", "complement first coordinate"], "Stat": "0", "Forget": "0", "class_HB": "0", "TV_HB": "1/2"}, "rare_fiber": rare}


def evolve(mu, rows):
    return tuple(sum((mu[i] * rows[i][j] for i in range(len(mu))), F(0)) for j in range(len(mu)))


def check_markov():
    for n in range(1, 4):
        choices = row_laws(n, 2)
        for rows in product(choices, repeat=n):
            if any(sum((row[j] for row in rows), F(0)) != 1 for j in range(n)):
                continue
            COUNTS["T8_stationary_kernels"] += 1
            for mask in range(1, 2**n):
                a = [i for i in range(n) if mask & (1 << i)]
                phi = sum((rows[i][j] for i in a for j in range(n) if j not in a), F(0)) / len(a)
                starts = [(tuple(F(int(i in a), len(a)) for i in range(n)), F(1))]
                starts += [(tuple(F(int(i == x)) for i in range(n)), F(len(a))) for x in a]
                for mu, c in starts:
                    current = mu
                    for t in range(6):
                        outside = sum((current[j] for j in range(n) if j not in a), F(0))
                        assert outside <= c * t * phi
                        assert 1 - outside - F(len(a), n) >= F(n - len(a), n) - c * t * phi
                        current = evolve(current, rows)
                        COUNTS["T8_exit_time_checks"] += 1
    # Nonuniform stationary model, including a zero-stationary-mass state.
    pi = (F(1, 4), F(3, 4), F(0))
    rows = ((F(1, 2), F(1, 2), F(0)), (F(1, 6), F(5, 6), F(0)), (F(0), F(0), F(1)))
    assert evolve(pi, rows) == pi
    mu = (F(1), F(0), F(0))
    for t in range(6):
        assert mu[1] + mu[2] <= t * F(1, 2)
        mu = evolve(mu, rows)
    reset = ((F(1, 2), F(1, 2)),) * 2
    identity = ((F(1), F(0)), (F(0), F(1)))
    assert evolve((F(1), F(0)), reset) == (F(1, 2), F(1, 2))
    assert evolve((F(1), F(0)), identity) == (F(1), F(0))
    # Invariant label classes, each internally refreshed.
    blocks = ((F(1, 2), F(1, 2), F(0), F(0)),) * 2 + ((F(0), F(0), F(1, 2), F(1, 2)),) * 2
    mu = (F(1), F(0), F(0), F(0))
    for _ in range(6):
        assert sum(mu[:2]) == 1
        mu = evolve(mu, blocks)
    # T5's reverse triangle, exhaustive scalar test expectations on a rational grid.
    for a, b, c in product((F(i, 8) for i in range(9)), repeat=3):
        assert abs(abs(a - b) - abs(a - c)) <= abs(b - c)
        COUNTS["T5_scalar_checks"] += 1
    return {"reset_kernel_stationary_and_erases_delta": True, "identity_stationary_without_mixing": True, "invariant_block_mass_preserved": True}


def main():
    digest = hashlib.sha256((HERE / "input.md").read_bytes()).hexdigest()
    assert digest == INPUT_HASH
    results = {"input_sha256": digest, "repository_commit": "733b2649eabe9a59af5a000a614245023680a704", "python": platform.python_version(), "command": "python3 experiments/20261113-computational-moves/reviews/20261114-audit/r1-blind/checks.py", "dependencies": "Python standard library", "randomness": "none; exhaustive deterministic checks; seed not applicable"}
    results["groups"] = check_groups()
    results["security"] = check_security()
    results["markov"] = check_markov()
    # If epsilon in T3 is not declared nonnegative, its stated bound can be negative.
    negative_epsilon = F(-1, 10)
    negative_bound = (negative_epsilon / 2 + 2 * negative_epsilon**2) / (1 - negative_epsilon**2)
    assert negative_bound == F(-1, 33)
    results["literal_signed_epsilon_counterexample"] = {"group": "trivial", "S": "one symbol evaluating to e", "m": 1, "m0": 0, "TV": "0", "epsilon": "-1/10", "claimed_bound": str(negative_bound), "repair": "declare epsilon >= 0"}
    results["length_zero_extension"] = {"m": 0, "r": 0, "unique_empty_word": True, "TV": "0", "note": "outside declared m>=1 bridge statements; consistent natural extension"}
    results["counts"] = dict(COUNTS)
    results["status"] = "all exact assertions passed; finite checks are not a universal proof"
    (HERE / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="ascii")
    print(json.dumps({"status": results["status"], "counts": results["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
