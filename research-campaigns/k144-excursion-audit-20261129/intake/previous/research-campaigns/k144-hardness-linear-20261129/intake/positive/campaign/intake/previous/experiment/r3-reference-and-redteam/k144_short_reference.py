"""Independent certificate for K144 ordered identity words through length four."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import platform
import random
import time

S = 15
K = 2 ** (3 * S) - 1
BLOCK = 2**S - 1
LETTERS = [(h, i, j, c) for h, i, j, c in product(range(6), range(3), range(3), "IABG")
           if i != j]
Q = len(LETTERS)
SEEDS = (14428, 451144)


def act(letter, point):
    """Apply one shear to a valid ordered six-tuple of column encodings."""
    h, i, j, coeff = LETTERS[letter]
    v = (point[h] >> (S * j)) & BLOCK
    if coeff == "I":
        delta = v
    elif coeff == "A":
        delta = 2 * (v & 1)
    elif coeff == "B":
        delta = (v >> 1) | ((v & 1) << (S - 1))
    else:
        # Least significant digit is the last retained coordinate.
        digits = reversed(point[:h] + point[h + 1:])
        address = sum((x - 1) * K**d for d, x in enumerate(digits))
        delta = 0
        for row in range(S):
            dot = ((address >> (row * S)) & v).bit_count() % 2
            delta |= dot << row
    return point[:h] + (point[h] ^ (delta << (S * i)),) + point[h + 1:]


def commute(a, b, include_nilpotent):
    h, i, j, c = LETTERS[a]
    t, u, v, d = LETTERS[b]
    if h != t:
        return c != "G" and d != "G"
    if j != u and v != i:
        return True
    return include_nilpotent and c == d == "A"


def positive_key(word):
    if len(word) < 2:
        return word
    a, b = word
    if a == b:
        return ()
    if a > b and commute(a, b, include_nilpotent=True):
        return b, a
    return word


def check_separation(classes):
    rngs = [random.Random(seed) for seed in SEEDS]
    groups = [list(classes)]
    stages = []
    for idx in range(128):
        if not groups:
            break
        rng = rngs[idx % len(rngs)]
        point = tuple(rng.randrange(1, K + 1) for _ in range(6))
        one = [act(a, point) for a in range(Q)]

        def at(word):
            if len(word) == 2:
                return act(word[0], one[word[1]])
            return one[word[0]] if word else point

        if idx == 0:
            # Every asserted positive collision is also checked on this probe.
            for key, words in classes.items():
                expected = at(key)
                assert all(at(word) == expected for word in words)

        pending = []
        for block in groups:
            fibers = defaultdict(list)
            for word in block:
                fibers[at(word)].append(word)
            pending.extend(bag for bag in fibers.values() if len(bag) > 1)
        groups = pending
        stages.append({"point": point, "unresolved_classes": len(groups),
                       "unresolved_representatives": sum(map(len, groups))})
    if groups:
        raise RuntimeError(f"Separation incomplete: {groups[0][:4]}")
    return stages


def bridge_law(m, classes):
    """Match a prefix and the literal reversal of a suffix at one endpoint."""
    n = m // 2
    counts = Counter()
    for bucket in classes.values():
        left = [word for word in bucket if len(word) == n]
        right = [word for word in bucket if len(word) == m - n]
        for head in left:
            for tail in right:
                counts[head + tail[::-1]] += 1
    assert all(mass == 1 for mass in counts.values())
    return counts


def candidate_law(m):
    draw = [sum(bit % Q == a for bit in range(256)) for a in range(Q)]
    if m == 0:
        return Counter({(): 1})
    if m == 2:
        return Counter({(a, a): draw[a] for a in range(Q)})
    assert m == 4
    counts = Counter()
    for a, b in product(range(Q), repeat=2):
        # Sixteen independent fair swap offers on the same edge yield fair parity.
        for odd in (False, True):
            y = (b, a) if odd and commute(a, b, False) else (a, b)
            base = (a, b) + y[::-1]
            for offset in range(4):
                rot = base[offset:] + base[:offset]
                for word in (rot, rot[::-1]):
                    counts[word] += draw[a] * draw[b]
    assert sum(counts.values()) == 256**2 * 16
    return counts


def shape(word):
    if not word:
        return "empty"
    if len(set(word)) == 1:
        return "constant"
    if len(word) == 4 and word[0] == word[2] and word[1] == word[3]:
        return "alternating"
    return "paired_with_cyclic_repeat"


def stack(word):
    keep = {(0, 0, 1, "I"), (0, 1, 2, "I"), (0, 2, 0, "I")}
    reduced = []
    for a in word:
        if LETTERS[a] in keep:
            if reduced and reduced[-1] == a:
                reduced.pop()
            else:
                reduced.append(a)
    return reduced


def diagnostics(law):
    total = sum(law.values())
    m = len(next(iter(law)))
    shapes = Counter()
    marg = [[0] * Q for _ in range(m)]
    events = Counter()
    for word, mass in law.items():
        shapes[shape(word)] += mass
        for pos, letter in enumerate(word):
            marg[pos][letter] += mass
        if any(n % 2 for n in Counter(word).values()):
            events["nonzero_parity"] += mass
        if stack(word):
            events["nonempty_stack"] += mass
        if word and word[0] < 112:
            events["first_in_modulo_heavy_set"] += mass
        if word and any(word[i] == word[(i + 1) % m] for i in range(m)):
            events["cyclic_repeat"] += mass
    keys = ("nonzero_parity", "nonempty_stack", "first_in_modulo_heavy_set", "cyclic_repeat")
    return {"support": len(law), "total_mass_units": total, "shape_units": dict(shapes),
            "event_probability": {k: str(Fraction(events[k], total)) for k in keys},
            "equal_two_independent_outputs": str(Fraction(sum(v*v for v in law.values()),
                                                          total * total)),
            "position_marginal_units": marg}


def comparison(ideal, real):
    assert real.keys() <= ideal.keys()
    z = len(ideal)
    d = sum(real.values())
    hist = Counter(real[w] for w in ideal)
    one = sum(n * abs(weight * z - d) for weight, n in hist.items())
    two = sum(nx * ny * abs(x * y * z**2 - d**2) for x, nx in hist.items()
              for y, ny in hist.items())
    return {"ideal": diagnostics(ideal), "F-CP1": diagnostics(real),
            "TV_one_independent_output": str(Fraction(one, 2 * z * d)),
            "TV_two_independent_outputs": str(Fraction(two, 2 * (z * d)**2)),
            "F-CP1_mass_histogram_on_ideal_support": dict(sorted(hist.items()))}


def main():
    start = time.process_time()
    classes = defaultdict(list)
    for n in range(3):
        for w in product(range(Q), repeat=n):
            classes[positive_key(w)].append(w)
    stages = check_separation(classes)
    laws = {m: bridge_law(m, classes) for m in range(5)}
    assert not laws[1] and not laws[3]
    exact = {m: comparison(laws[m], candidate_law(m)) for m in (0, 2, 4)}
    report = {"source_head": "72ff6e626d0b10815459607c0e87a0bd163f15c9",
              "command": "python3 k144_short_reference.py",
              "s": S, "lambda": 18 * S, "python": platform.python_version(),
              "dependencies": "Python standard library", "seeds": SEEDS,
              "alphabet_size": Q, "all_representatives_count": len(classes),
              "class_size_histogram_through_length_two":
                  dict(sorted(Counter(map(len, classes.values())).items())),
              "separation_probes": stages, "Z_m": {m: len(law) for m, law in laws.items()},
              "comparison": exact, "cpu_seconds": time.process_time() - start}
    path = Path(__file__).with_name("short-results.json")
    temp = path.with_suffix(".json.tmp")
    temp.write_text(json.dumps(report, indent=2) + "\n")
    temp.replace(path)
    print(json.dumps({"Z_m": report["Z_m"], "probes": len(stages),
                      "elapsed_cpu": report["cpu_seconds"],
                      "TV_one": {m: a["TV_one_independent_output"] for m, a in exact.items()}}))


if __name__ == "__main__":
    main()
