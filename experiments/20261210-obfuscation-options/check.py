"""Deterministic falsification checks for the conceptual report; stdlib only.

No sampler or security claim is validated. Products act rightmost first.
Run from the repository root with Python 3.9+.
"""
import hashlib
import itertools
import json
import platform
import subprocess
from collections import Counter
from pathlib import Path


def emit(**record):
    print(json.dumps(record, sort_keys=True))


def point_action(word, x):
    for a, b in reversed(word):
        if x == a:
            x = b
        elif x == b:
            x = a
    return x


def canonical(word):
    support = sorted({x for edge in word for x in edge})
    permutation = {x: point_action(word, x) for x in support}
    seen, answer = set(), []
    for start in support:
        if start in seen:
            continue
        cycle, x = [], start
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = permutation[x]
        answer.extend((start, y) for y in reversed(cycle[1:]))
    return tuple(answer)


def check_point_words():
    for degree, length, expected in (
        (2, 0, 1), (2, 1, 0), (2, 2, 1), (2, 4, 1),
        (3, 3, 0), (3, 4, 27), (4, 4, 120), (4, 6, 3936),
    ):
        gates = tuple(itertools.combinations(range(degree), 2))
        total, identities = 0, 0
        representatives = {}
        for word in itertools.product(gates, repeat=length):
            action = tuple(point_action(word, x) for x in range(degree))
            out = canonical(word)
            assert tuple(point_action(out, x) for x in range(degree)) == action
            assert len(out) <= length and (length - len(out)) % 2 == 0
            assert representatives.setdefault(action, out) == out
            padded = out + ((0, 1),) * (length - len(out))
            assert len(padded) == length
            assert tuple(point_action(padded, x) for x in range(degree)) == action
            total += 1
            identities += action == tuple(range(degree))
        assert identities == expected
        emit(check="point_canonicalization", degree=degree, length=length,
             words=total, identity_words=identities, all_pass=True)


def erase_palindrome(word):
    history = [word]
    while word:
        i = len(word) // 2 - 1
        assert word[i] == word[i + 1]
        word = word[:i] + word[i + 2:]
        history.append(word)
    return history


def check_root_reset():
    gates = tuple(itertools.combinations(range(3), 2))
    sources = [half + tuple(reversed(half))
               for half in itertools.product(gates, repeat=2)]
    expected = Counter(sources)
    paths = 0
    for source in sources:
        actual = Counter()
        for target in sources:
            history = erase_palindrome(source) + list(reversed(erase_palindrome(target)))[1:]
            assert history[0] == source and history[-1] == target
            for word in history:
                assert all(point_action(word, x) == x for x in range(3))
            assert all(abs(len(a) - len(b)) == 2 for a, b in zip(history, history[1:]))
            actual[target] += 1
            paths += 1
        assert actual == expected
    emit(check="common_root_exact_source_independence", sources=len(sources),
         fresh_outputs=len(sources), certified_paths=paths, all_pass=True)


def compose(p, q):
    return tuple(p[q[x]] for x in range(len(p)))


def inverse(p):
    result = [0] * len(p)
    for x, y in enumerate(p):
        result[y] = x
    return tuple(result)


def check_masks():
    # Literal-order word (P, P^{-1} F) has product F.
    group = tuple(itertools.permutations(range(3)))
    checked = 0
    for f in group:
        samples = [(p, compose(inverse(p), f)) for p in group]
        assert len(set(samples)) == len(group)
        assert all(compose(a, b) == f for a, b in samples)
        checked += len(samples)
    emit(check="direct_table_factorization", degree=3, products=len(group),
         factorizations=checked, all_pass=True)

    # Two equivalent identity branching programs: repeated input bit x.
    # A has I on both branches at both levels; B has I/S at both levels.
    identity, swap = (0, 1, 2), (1, 0, 2)
    checked = 0
    for mask in group:
        for planted in (False, True):
            branch = swap if planted else identity
            level1 = (mask, compose(branch, mask))
            level2 = (inverse(mask), compose(inverse(mask), branch))
            assert all(compose(level1[x], level2[x]) == identity for x in (0, 1))
            assert (level1[0] != level1[1]) == planted
            checked += 1
    emit(check="shared_branch_masks_leak_branch_equality", masked_programs=checked,
         perfect_source_classifier=True, all_pass=True)


def check_macro_freezing():
    # Two disjoint full-support 2-wire CNOT macros commute. With only adjacent
    # two-macro replacements and support budget b=2, both words are frozen.
    p = tuple(x ^ 2 if x & 1 else x for x in range(16))
    q = tuple(x ^ 8 if x & 4 else x for x in range(16))
    assert compose(p, q) == compose(q, p)
    assert len({0, 1} | {2, 3}) > 2
    emit(check="naive_pair_macro_kernel_frozen_equivalent_words", wires=4,
         support_budget=2, states_checked=16, all_pass=True)


if __name__ == "__main__":
    emit(check="metadata", python=platform.python_version(), dependencies="stdlib",
         command="python3 -B experiments/20261210-obfuscation-options/check.py",
         commit=subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
         seed=None, deterministic=True,
         script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    check_point_words()
    check_root_reset()
    check_masks()
    check_macro_freezing()
