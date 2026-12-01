"""Independent literal checks and normal-entry-point exercises, pure Python."""
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
from random import Random
import subprocess
import sys
import tempfile

import triangular_dense_v1 as dense
import triangular_exact_v1 as exact

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "r1-star"))
from star_v1 import StarBridge


def action(family, dimension, word):
    size = 1 << (dimension if family == "triangular" else dimension + 1)
    result = []
    for initial in range(size):
        x = initial
        for g in reversed(word):
            if family == "triangular":
                x ^= ((x >> (g + 1)) & 1) << g
            elif g < dimension:
                x ^= 1 << g
            elif x & (1 << (g - dimension)):
                x ^= 1 << dimension
        result.append(x)
    return tuple(result)


def state_space(family, dimension):
    """Enumerate by closure, then compute completions on full function tables."""
    k = dimension - 1 if family == "triangular" else 2 * dimension
    start = action(family, dimension, ())
    generators = [action(family, dimension, [s]) for s in range(k)]
    states = [start]
    index = {start: 0}
    next_states = []
    for perm in states:
        outgoing = []
        for generator in generators:
            successor = tuple(perm[x] for x in generator)
            if successor not in index:
                index[successor] = len(states)
                states.append(successor)
            outgoing.append(index[successor])
        next_states.append(outgoing)
    return next_states


def exact_cases(family, dimension, last):
    transitions = state_space(family, dimension)
    k = len(transitions[0])
    size = len(transitions)
    expected = (1 << (dimension * (dimension - 1) // 2)
                if family == "triangular" else (1 << (2 * dimension + 1) if dimension else 1))
    assert size == expected
    initial = action(family, dimension, ())
    layers = [[1] + [0] * (size - 1)]
    for _ in range(last):
        layers.append([sum(layers[-1][y] for y in row) for row in transitions])
    cases = []
    for length in range(last + 1):
        bridges = [w for w in product(range(k), repeat=length)
                   if action(family, dimension, w) == initial]
        assert layers[length][0] == len(bridges)
        if family == "star":
            sampler = StarBridge(dimension, length)
            assert sampler.total == len(bridges)
            assert all(sampler.unrank(j) == w for j, w in enumerate(bridges))
        prefix = Counter()
        for w in bridges:
            prefix.update(w[:j] for j in range(length + 1))
        tested = 0
        for j in range(length + 1):
            for w in product(range(k), repeat=j):
                state = 0
                for s in w:
                    state = transitions[state][s]
                assert prefix[w] == layers[length - j][state]
                tested += 1
        cases.append(dict(length=length, bridge_size=len(bridges), all_prefixes=tested,
                          per_first_label=[prefix[(s,)] for s in range(k)] if length else []))
    return dict(family=family, dimension=dimension, group_size=size, cases=cases)


def production():
    rows = []
    for n, length, kind in ((3, 0, "strict"), (4, 2, "strict"),
                             (3, dense.certified_layout(3, 4).length, "strict"),
                             (4, dense.certified_layout(4, 4).length + 8, "strict"),
                             (3, 4096, "exact")):
        for seed in (227, 941, 3011):
            rng = Random(seed)
            word = (exact.sample_exact(n, length, rng.getrandbits) if kind == "exact"
                    else dense.sample_dense_epsilon(n, length, "0001", rng.getrandbits))
            assert len(word) == length and all(0 <= g < n - 1 for g in word)
            assert action("triangular", n, word) == tuple(range(1 << n))
            rows.append(dict(n=n, length=length, kind=kind, seed=seed,
                             repetitions=sum(a == b for a, b in zip(word, word[1:])),
                             counts=[word.count(s) for s in range(n - 1)],
                             midpoint_images=action("triangular", n, word[:length // 2]),
                             word_sha256=hashlib.sha256(bytes(word)).hexdigest()))
    return rows


def main():
    out = Path(sys.argv[1])
    if out.exists():
        raise FileExistsError(out)
    result = dict(
        python=platform.python_version(), dependencies="standard library", argv=sys.argv,
        source_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        scope="complete direct actions, exact endpoint DP and every prefix on the stated ranges",
        versions={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in (
            "coordinator/check_coordinator_v1.py", "coordinator/triangular_dense_v1.py",
            "coordinator/triangular_exact_v1.py", "r1-star/star_v1.py")},
        cases=[exact_cases("triangular", n, 6) for n in (1, 2, 3, 4, 5)] +
              [exact_cases("star", d, 4 if d == 3 else 6) for d in (0, 1, 2, 3)],
        production=production())
    with tempfile.NamedTemporaryFile(mode="w", dir=out.parent, delete=False) as handle:
        json.dump(result, handle, sort_keys=True, indent=2)
        handle.write("\n")
    Path(handle.name).replace(out)
    print("All coordinator literal, full-state, prefix and production checks passed.")


if __name__ == "__main__":
    main()
