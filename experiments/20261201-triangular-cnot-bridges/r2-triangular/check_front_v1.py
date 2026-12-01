"""Exact small substochastic fronts, skeleton moments and end-to-end F1 checks."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
import random

from front_v1 import Layout, front_layout, sample_front


def rightmost_basis(n, word):
    cols = []
    for j in range(n):
        point = 1 << j
        for gate in reversed(word):
            if (point >> (gate + 1)) & 1:
                point ^= 1 << gate
        cols.append(point)
    return tuple(cols)


def rank(vectors):
    all_sums = {0}
    for v in vectors:
        all_sums |= {x ^ v for x in all_sums}
    return len(all_sums).bit_length() - 1


def update(y, gate, q):
    j = gate - q
    if j >= 0 and y & (2 << j):
        return y ^ (1 << j)
    return y


def front_case(n, i):
    k = n - 1
    q = i + 2
    dimension = n - q
    width = 1 << dimension
    def potential(y):
        distance = (y & -y).bit_length() - 1
        return 3 * distance + ((y >> (distance + 1)) & 1)
    pairs = list(product(range(k), repeat=2))
    transitions = [Counter() for _ in range(width)]
    drifts = Counter()
    for y in range(1, width):
        if not y & 1:
            change = sum(potential(update(y, gate, q)) - potential(y)
                         for gate in range(k))
            assert change in (-2, -1)
            drifts[change] += 1
        for a, b in pairs:
            if y & 1 and (a, b) in ((i, i+1), (i+1, i)):
                continue
            transitions[y][update(update(y, a, q), b, q)] += 1
    remaining = [1] * width
    for _ in range(20*k*k):
        remaining = [sum(count * remaining[z] for z, count in jumps.items())
                     for jumps in transitions]
    denominator = k ** (40*k*k)
    worst = max(remaining[1:])
    assert 2*worst <= denominator
    return dict(n=n, row=i+1, nonzero_duals=width-1, integer_drift_histogram=drifts,
                letters=40*k*k, worst_miss_numerator_hex=hex(worst),
                denominator_hex=hex(denominator))


def skeleton(n, word, layout):
    data = list(word)
    start = 0
    deficits = []
    for j, width in enumerate(layout.singles):
        positions = [t for t in range(start, start+width) if word[t] in (j, n-2)]
        for t in positions:
            data[t] = -1
        deficits.append(int(not positions))
        start += width
    for i, (windows, gap) in enumerate(layout.windows):
        assert gap == 0
        directions = []
        end = start + 2*windows
        for t in range(start, end, 2):
            if tuple(word[t:t+2]) in ((i, i+1), (i+1, i)):
                data[t:t+2] = [-1, -2]
                # Apply the suffix columns independently to the row functional.
                columns = rightmost_basis(n, word[t+2:end])
                vector = sum(((column >> (i+2)) & 1) << j
                             for j, column in enumerate(columns))
                directions.append(vector)
        deficits.append(n-i-2-rank(directions))
        start = end
    return tuple(data), tuple(deficits)


def finite_moments(n, layout):
    k = n-1
    N = n*k//2
    c = Fraction(1, 2**(N-1))
    identity = tuple(1 << j for j in range(n))
    population = k**layout.length
    fibers = defaultdict(Counter)
    deficits_by_key = {}
    counts = Counter()
    marginal = [Counter() for _ in range(len(layout.singles) + len(layout.windows))]
    for word in product(range(k), repeat=layout.length):
        key, deficits = skeleton(n, word, layout)
        if key in deficits_by_key:
            assert deficits_by_key[key] == deficits
        else:
            deficits_by_key[key] = deficits
        fibers[key][rightmost_basis(n, word)] += 1
        counts[sum(deficits)] += 1
        for counter, value in zip(marginal, deficits):
            counter[value] += 1
    direct = Fraction(sum(2**d * m for d,m in counts.items()), population)
    factored = Fraction(1)
    for counter in marginal:
        factored *= Fraction(sum(2**d * m for d,m in counter.items()), population)
    assert direct == factored
    bad_id = all_id = good_keys = 0
    for key, endpoints in fibers.items():
        D = sum(deficits_by_key[key])
        size = endpoints.total()
        cap = c * 2**D * size
        assert max(endpoints.values()) <= cap
        if not D:
            good_keys += 1
            assert len(endpoints) == 1/c
            assert set(endpoints.values()) == {c * size}
        else:
            bad_id += endpoints[identity]
        all_id += endpoints[identity]
    ideal_bad = Fraction(bad_id, all_id)
    iid_bad = 1 - Fraction(counts[0], population)
    assert ideal_bad <= 2*(direct - 1 + iid_bad)
    return dict(n=n, length=layout.length, all_words=population, skeletons=len(fibers),
                good_skeletons=good_keys, D_histogram=counts, moment=str(direct),
                ideal_bad=str(ideal_bad), iid_bad=str(iid_bad), identities=all_id)


def production(n, precision):
    F = front_layout(n, precision).length
    length = F + F % 2
    identity = tuple(1 << j for j in range(n))
    samples = []
    for seed in (211, 1763, 5059):
        rng = random.Random(seed)
        word = sample_front(n, length, precision, rng.getrandbits)
        assert len(word) == length and rightmost_basis(n, word) == identity
        samples.append(hashlib.sha256(bytes(word)).hexdigest())
    fallback = sample_front(n, length, precision, lambda width: 0)
    assert fallback == (0,) * length
    return dict(n=n, precision=precision, threshold=F, tested_length=length,
                seeds=[211, 1763, 5059], sha256_zero_based_output=samples,
                zero_tape_identity=True)


def controls():
    assert sample_front(1, 0, 1) == ()
    assert sample_front(2, 4, 1) == (0,0,0,0)
    assert sample_front(4, 2, 1, lambda width: (1 << width)-1) == (2,2)
    for n,length in ((1,1),(1,2),(2,1),(3,3),(4,4)):
        try:
            sample_front(n, length, 1)
        except ValueError:
            continue
        raise AssertionError("an unsupported call succeeded")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    controls()
    script = Path(__file__).resolve()
    sources = (script, script.with_name("front_v1.py"),
               script.parents[1] / "coordinator" / "triangular_dense_v1.py")
    out = dict(status="pass", python=platform.python_version(), dependencies="standard library",
               source_commit=args.source_commit,
               source_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
               fronts=[front_case(n, i) for n in range(3,8) for i in range(n-2)],
               moments=[finite_moments(3, Layout((2,), ((2,0),))),
                        finite_moments(4, Layout((1,1), ((3,0),(1,0))))],
               production=[production(n, 3) for n in (3,4,5,6)])
    temp = args.out.with_suffix(".tmp")
    with temp.open("x") as stream:
        json.dump(out, stream, sort_keys=True, indent=2)
        stream.write("\n")
    temp.replace(args.out)


if __name__ == "__main__":
    main()
