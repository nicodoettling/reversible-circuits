"""Polynomial local proof recovery for literal point-transposition identities.

Products act rightmost first. Normalization uses labels, never an ambient
permutation table. Small exhaustive tests use tables only for independent checks.
"""
import hashlib
import itertools
import json
import platform
import random
from pathlib import Path


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def act(t, x):
    return t[1] if x == t[0] else t[0] if x == t[1] else x


def conjugate(a, b):
    """b a b."""
    return edge(act(b, a[0]), act(b, a[1]))


def eval_at(word, x):
    for t in reversed(word):
        x = act(t, x)
    return x


def normalize(word):
    """Return local r=2 proof to a constant palindrome; O(m^2) moves."""
    w = list(word)
    m = len(w)
    assert m % 2 == 0
    if not m:
        return [], []
    fixed = w[0]
    history = []

    def replace(i, new):
        old = w[i:i + 2]
        vertices = set(itertools.chain.from_iterable(old + list(new)))
        assert all(eval_at(old, x) == eval_at(new, x) for x in vertices)
        if list(new) != old:
            history.append((i, old, list(new)))
            w[i:i + 2] = new

    for length in range(m, 0, -2):
        v = w[0][0]
        i = 0
        while True:
            assert i + 1 < length, "nonidentity input: no square found"
            a, b = w[i:i + 2]
            assert v in a
            if a == b:
                break
            if v not in b:
                replace(i, [b, conjugate(a, b)])
            else:
                replace(i, [conjugate(b, a), a])
            assert v not in w[i]
            i += 1
        # Move the square right: a a b -> a b (b a b) -> b (b a b) (b a b).
        for j in range(i, length - 2):
            a, aa, b = w[j:j + 3]
            assert a == aa
            c = conjugate(a, b)
            replace(j + 1, [b, c])
            replace(j, [b, c])
        replace(length - 2, [fixed, fixed])
    assert w == [fixed] * m
    assert len(history) <= (m * m - m) // 2
    return w, history


def test():
    rows = []
    for n, m in [(2, 0), (2, 2), (2, 8), (3, 4), (4, 4), (4, 6), (3, 3)]:
        alphabet = list(itertools.combinations(range(n), 2))
        count = maximum = checks = 0
        for word in itertools.product(alphabet, repeat=m):
            if any(eval_at(word, x) != x for x in range(n)):
                continue
            result, history = normalize(word)
            count += 1
            maximum = max(maximum, len(history))
            current = list(word)
            for i, old, new in history:
                assert current[i:i + 2] == old
                assert all(eval_at(old, x) == eval_at(new, x) for x in range(n))
                current[i:i + 2] = new
                checks += n
            assert current == result == result[::-1]
        rows.append(dict(kind="exhaustive", n=n, m=m, identities=count,
                         max_route=maximum, local_input_checks=checks))
    for seed in [107, 211, 307]:
        rng = random.Random(seed)
        # Labels have 128 bits, and no 2^128-size object is ever allocated.
        labels = rng.sample(range(1 << 60), 64)
        labels = [(1 << 127) + x for x in labels]
        alphabet = list(itertools.combinations(labels, 2))
        half = [edge(*rng.choice(alphabet)) for _ in range(64)]
        word = half + half[::-1]
        for _ in range(4096):
            i = rng.randrange(len(word) - 1)
            a, b = word[i:i + 2]
            if a == b and rng.randrange(2):
                c = edge(*rng.choice(alphabet))
                word[i:i + 2] = [c, c]
            elif rng.randrange(2):
                word[i:i + 2] = [b, conjugate(a, b)]
            else:
                word[i:i + 2] = [conjugate(b, a), a]
        assert all(eval_at(word, x) == x for x in labels)
        result, history = normalize(word)
        assert result == result[::-1]
        rows.append(dict(kind="large_labels", bit_length=128, m=len(word), seed=seed,
                         distinct_public_labels=len(labels), route_length=len(history),
                         bound=(len(word) ** 2 - len(word)) // 2))
    output = dict(status="passed", convention="rightmost-first", rows=rows,
                  python=platform.python_version(), dependencies="standard library only",
                  start_commit="b96b214f636af3e865bf3eb3bbf44859205d1a13",
                  command="python3 -B experiments/20261204-computational-local-mixing/roles/search/point_normalize.py",
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    Path(__file__).with_name("point-results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    test()
