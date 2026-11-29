"""Exact fixtures and deterministic-tape checks for the frozen K144 candidates."""

import argparse
from collections import Counter, deque
from fractions import Fraction
from itertools import product
import json
import os
from pathlib import Path
import platform
import random
import tempfile


COEFFICIENTS = ("I", "A", "B", "G")
LABELS = [(h, i, j, c) for h in range(6) for i in range(3)
          for j in range(3) if i != j for c in COEFFICIENTS]
INDEX = {a: n for n, a in enumerate(LABELS)}


def apply(label, point, s):
    h, i, j, c = label
    length = 3 * s
    field_mask = (1 << s) - 1
    base = (1 << length) - 1
    if any(x == 0 for x in point):
        return point
    source = (point[h] >> (j * s)) & field_mask
    if c == "I":
        update = source
    elif c == "A":
        update = (source & 1) << 1
    elif c == "B":
        update = (source >> 1) | ((source & 1) << (s - 1))
    else:
        rank = 0
        for t, x in enumerate(point):
            if t != h:
                rank = rank * base + x - 1
        update = sum((((rank >> (a * s)) & source).bit_count() & 1) << a
                     for a in range(s))
    result = list(point)
    result[h] ^= update << (i * s)
    return tuple(result)


def eval_word(word, point, s):
    for symbol in reversed(word):
        point = apply(LABELS[symbol], point, s)
    return point


def commute(a, b):
    h, i, j, c = LABELS[a]
    g, k, l, d = LABELS[b]
    if h == g:
        return i != l and k != j
    return c != "G" and d != "G"


def draw(rng, n):
    return rng.getrandbits((n - 1).bit_length()) % n


def candidate_one(m, rng):
    if m == 0:
        return []
    x = [draw(rng, len(LABELS)) for _ in range(m // 2)]
    y = x.copy()
    if len(y) >= 2:
        for _ in range(m * m):
            j = draw(rng, len(y) - 1)
            b = rng.getrandbits(1)
            if b and commute(y[j], y[j + 1]):
                y[j], y[j + 1] = y[j + 1], y[j]
    out = x + y[::-1]
    pos = draw(rng, m)
    out = out[pos:] + out[:pos]
    return out[::-1] if rng.getrandbits(1) else out


def gadget(a):
    h, i, j, c = LABELS[a]
    k = 3 - i - j
    x, y = INDEX[h, i, k, c], INDEX[h, k, j, "I"]
    return (x, y, x, y, a)


def syndrome(word):
    mask = 0
    for a in word:
        mask ^= 1 << a
    return mask


def candidate_two(m, rng):
    if m < 720:
        return candidate_one(m, rng), 0
    bits = [rng.getrandbits(1) for _ in range(143)]
    bits.append(sum(bits) % 2)
    construction = []
    mask = 0
    for a, b in enumerate(bits):
        if b:
            construction.extend(gadget(a))
            mask |= 1 << a
    return construction + candidate_one(m - len(construction), rng), mask


def exact_m2(s):
    # A label is witnessed inside its own axis by a context of rank 1, where
    # G=E00. Varying all binary basis vectors suffices to separate its maps.
    points = []
    for h in range(6):
        other = [j for j in range(6) if j != h]
        for bit in range(3 * s):
            p = [1] * 6
            p[other[-1]] = 2
            p[h] = 1 << bit
            points.append(tuple(p))
    signatures = {tuple(apply(a, p, s) for p in points) for a in LABELS}
    assert len(signatures) == 144
    assert tuple(points) not in signatures
    weights = Counter(x % 144 for x in range(256))
    tv = sum(abs(Fraction(weights[i], 256) - Fraction(1, 144))
             for i in range(144)) / 2
    assert tv == Fraction(7, 72)
    return {"s": s, "signature_points": len(points), "distinct_nonidentity": len(signatures),
            "m2_total_bridges": 144, "candidate_m2_symbol_masses":
            {"2/256": sum(n == 2 for n in weights.values()),
             "1/256": sum(n == 1 for n in weights.values())},
            "candidate_m2_tv": str(tv)}


def faithful_tapes(s, seeds):
    base = 2 ** (3 * s) - 1
    rows = []
    gadgets = {gadget(a) for a in range(144)}
    all_comm = [(a, b) for a in range(144) for b in range(144) if commute(a, b)]
    for seed in seeds:
        rng = random.Random(seed)
        points = [tuple(rng.randint(1, base) for _ in range(6)) for _ in range(3)]
        points.extend([(1,) * 6, (0, 1, 1, 1, 1, 1)])
        for a in range(144):
            assert syndrome(gadget(a)) == 1 << a
            assert all(eval_word(gadget(a), p, s) == p for p in points)
        # General commutation proof covers every point; this checks a fixed
        # reproducible probe per seed over all ordered admitted pairs.
        p0 = points[0]
        assert all(eval_word((a, b), p0, s) == eval_word((b, a), p0, s)
                   for a, b in all_comm)
        for index, candidate in enumerate((candidate_one, candidate_two), start=1):
            m = 36 * s
            if index == 1:
                word = candidate(m, rng)
                expected = 0
            else:
                word, expected = candidate(m, rng)
            observed = syndrome(word)
            assert len(word) == m and observed == expected
            assert all(eval_word(word, p, s) == p for p in points)
            rows.append({"s": s, "lambda": s * 18, "m": m, "seed": seed,
                         "candidate": index, "point_checks": len(points),
                         "charge_weight": observed.bit_count(),
                         "prefix_gadget": tuple(word[:5]) in gadgets})
    return {"admitted_ordered_commutations": len(all_comm), "runs": rows}


def exact_slice(maximum):
    # Conditional reference on a fixed h using only the six I symbols. The
    # action on each bit plane is GL3(2); its action on nonzero 3-bit points
    # is faithful. All 3-bit vectors can occur in a single bit plane.
    generators = [tuple(x ^ (((x >> j) & 1) << i) for x in range(8))
                  for i in range(3) for j in range(3) if i != j]
    identity = tuple(range(8))
    group = [identity]
    indices = {identity: 0}
    steps = []
    for g in group:
        row = []
        for a in generators:
            y = tuple(g[a[x]] for x in range(8))
            if y not in indices:
                indices[y] = len(group)
                group.append(y)
            row.append(indices[y])
        steps.append(row)
    assert len(group) == 168
    current = {(0, 0): 1}
    results = []
    z_by_m = []
    for m in range(maximum + 1):
        counts = [current.get((0, v), 0) for v in range(64)]
        total = sum(counts)
        z_by_m.append(total)
        if total:
            assert all(v.bit_count() % 2 == m % 2
                       for v, cnt in enumerate(counts) if cnt)
        if m in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 32, 40):
            rows = {"m": m, "returns": total, "counts_by_mask": counts}
            if m >= 10 and m % 2 == 0:
                k = m // 10
                k -= 1 - k % 2
                signed = [sum((-1 if (v & z).bit_count() % 2 else 1) * cnt
                              for v, cnt in enumerate(counts))
                          for z in range(1, 63)]
                max_abs = Fraction(max(map(abs, signed)), total)
                epsilon = (1 - Fraction(2, 6 ** 10)) ** k
                outside = 1 - Fraction(counts[0], total)
                assert max_abs <= epsilon
                assert outside >= Fraction(31, 32) * (1 - epsilon)
                rows.update(max_abs_nontrivial_character=str(max_abs),
                            epsilon=str(epsilon), mass_outside_zero=str(outside))
            results.append(rows)
        if m < maximum:
            nxt = {}
            for (g, mask), count in current.items():
                for i, h in enumerate(steps[g]):
                    key = h, mask ^ (1 << i)
                    nxt[key] = nxt.get(key, 0) + count
            current = nxt
    # Separate literal enumeration through m=5, with left application in
    # reverse order on points rather than the dictionary state transitions.
    for m in range(6):
        observed = Counter()
        for word in product(range(6), repeat=m):
            images = list(range(8))
            for i in reversed(word):
                images = [generators[i][v] for v in images]
            if tuple(images) == identity:
                observed[syndrome(word)] += 1
        stored = next(r["counts_by_mask"] for r in results if r["m"] == m)
        assert [observed[j] for j in range(64)] == stored
    return {"group_order": len(group), "literal_recheck_through": 5, "rows": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    seeds = (20261128, 918270123, 420011)
    out = {"python": platform.python_version(), "dependency": "standard library",
           "seeds": seeds, "reference": "all 144 K144 symbols at m=2; six-I conditional slice through m=40",
           "m2": exact_m2(15), "faithful": [faithful_tapes(s, seeds) for s in (15, 20)],
           "slice": exact_slice(40)}
    with tempfile.NamedTemporaryFile(mode="w", dir=args.output.parent, delete=False) as f:
        json.dump(out, f, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, args.output)
    print("PASS", args.output.name, "144 faithful gadgets, 12 candidate tapes, exact GL3(2) slice")


if __name__ == "__main__":
    main()
