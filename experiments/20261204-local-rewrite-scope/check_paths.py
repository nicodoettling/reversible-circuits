"""Deterministic checks of the explicit palindrome-to-palindrome path."""

import itertools
import json
from pathlib import Path
import platform
import subprocess


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def evaluate(word, degree):
    out = tuple(range(degree))
    for gate in word:
        out = compose(out, gate)
    return out


def transpositions(degree):
    alphabet = []
    for i, j in itertools.combinations(range(degree), 2):
        gate = list(range(degree))
        gate[i], gate[j] = gate[j], gate[i]
        alphabet.append(tuple(gate))
    return alphabet


def extract(seed):
    word = list(seed + seed[::-1])
    history = []
    offset = 0
    remaining = len(seed)
    while remaining:
        start = offset + remaining - 1
        while start > offset:
            i = start - 1
            old = tuple(word[i:i+3])
            assert old[1] == old[2]
            new = (old[1], old[2], old[0])
            history.append((i, old, new))
            word[i:i+3] = new
            start -= 1
        offset += 2
        remaining -= 1
    return tuple(word), history


def check(degree, h):
    alphabet = transpositions(degree)
    seeds = list(itertools.product(alphabet, repeat=h))
    paths = {seed: extract(seed) for seed in seeds}
    updates = 0
    for source in seeds:
        pairs0, forward = paths[source]
        assert len(forward) == h * (h - 1) // 2
        for target in seeds:
            pairs1, backward = paths[target]
            refresh = [(2*j, pairs0[2*j:2*j+2], pairs1[2*j:2*j+2])
                       for j in range(h)]
            history = forward + refresh + [(i, new, old)
                                           for i, old, new in reversed(backward)]
            word = list(source + source[::-1])
            assert len(history) == h*h
            for i, old, new in history:
                assert 2 <= len(old) == len(new) <= 3
                assert tuple(word[i:i+len(old)]) == old
                assert evaluate(old, degree) == evaluate(new, degree)
                word[i:i+len(old)] = new
                assert evaluate(word, degree) == tuple(range(degree))
                updates += 1
            assert tuple(word) == target + target[::-1]
    return dict(N=degree, m=2*h, seeds=len(seeds),
                ordered_seed_pairs=len(seeds)**2, checked_updates=updates,
                path_length_bound=h*h, passed=True)


def main():
    cases = [(2, 0), (2, 1), (2, 3), (3, 1), (3, 2), (3, 3),
             (4, 2), (4, 3)]
    results = [check(n, h) for n, h in cases]
    output = dict(
        purpose="Finite verification of an algebraically proved connection; no mixing or security test",
        commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        command="python3 -B experiments/20261204-local-rewrite-scope/check_paths.py",
        python=platform.python_version(), dependencies="Python standard library only",
        randomness="none; exhaustive deterministic cases", results=results)
    Path(__file__).with_name("results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(results))


if __name__ == "__main__":
    main()
