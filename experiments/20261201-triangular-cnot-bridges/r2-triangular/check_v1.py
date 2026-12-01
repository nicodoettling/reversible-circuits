"""Finite exact references and adversarial checks for column lifts and switches."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from math import comb
from pathlib import Path
import platform
import random

from extension_v1 import ExplicitBridge, FixedBaseLifts, base_profile


def action_on_basis(n, word):
    images = []
    for i in range(n):
        point = 1 << i
        for gate in reversed(word):
            if point & (1 << gate):
                point ^= 1 << (gate - 1)
        images.append(point)
    return tuple(images)


def rank(vectors):
    basis = {}
    for value in vectors:
        while value:
            pivot = value.bit_length()
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def fixed_formula(n, base, extra):
    closed, vectors = base_profile(n, base)
    if not closed:
        return 0
    count = 0
    for marks in product((0, 1), repeat=len(vectors)):
        weight = sum(marks)
        if weight > extra or (extra - weight) % 2:
            continue
        vector = 0
        for mark, column in zip(marks, vectors):
            if mark:
                vector ^= column
        if not vector:
            count += comb(len(base) + (extra - weight) // 2, len(base))
    return count


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stats(n, words, length):
    middle = length // 2
    gate_pos = [[0] * (n - 1) for _ in range(length)]
    totals = [Counter() for _ in range(n - 1)]
    repeat_counts = Counter()
    middle_ranks = Counter()
    middle_columns = Counter()
    mixed_entries = 0
    for word in words:
        incidence = Counter(word)
        for i in range(n - 1):
            totals[i][incidence[i + 1]] += 1
        for t, gate in enumerate(word):
            gate_pos[t][gate - 1] += 1
        repeat_counts[sum(a == b for a, b in zip(word, word[1:]))] += 1
        columns = action_on_basis(n, word[:middle])
        middle_ranks[rank(image ^ (1 << j) for j, image in enumerate(columns))] += 1
        middle_columns[str(columns[-1])] += 1
        if n >= 3 and columns[-1] & 1 and columns[-2] & 1:
            mixed_entries += 1
    return dict(positional_symbol_numerators=gate_pos,
                gate_total_histograms=totals, adjacent_repeat_histogram=repeat_counts,
                midpoint_rank_of_A_minus_I=middle_ranks,
                midpoint_final_column_bits_le_first_row=middle_columns,
                midpoint_joint_entries_1n_and_1nminus1=mixed_entries)


def literal_case(n, length):
    identity = tuple(1 << i for i in range(n))
    refs = {w for w in product(range(1, n), repeat=length)
            if action_on_basis(n, w) == identity}
    bridge = ExplicitBridge(n, length)
    generated = [bridge.unrank(r) for r in range(bridge.count)]
    assert len(generated) == len(refs) and set(generated) == refs
    prefixes = Counter()
    reference_prefixes = Counter()
    for word in generated:
        prefixes.update(word[:k] for k in range(length + 1))
    for word in refs:
        reference_prefixes.update(word[:k] for k in range(length + 1))
    assert prefixes == reference_prefixes
    measured = stats(n, generated, length)
    assert measured == stats(n, refs, length)
    checked_bases = 0
    if n >= 2:
        by_base = Counter(tuple(s for s in w if s < n - 1) for w in refs)
        for h in range(length + 1):
            for base in product(range(1, n - 1), repeat=h):
                closed, _ = base_profile(n, base)
                if closed:
                    expected = by_base[base]
                    fiber = FixedBaseLifts(n, base, length - h)
                    assert fiber.count == fixed_formula(n, base, length - h) == expected
                    checked_bases += 1
    answer = dict(n=n, length=length, total_literal_words=(n - 1) ** length,
                  identity_words=len(refs), distinct_nonzero_prefixes=len(prefixes),
                  closed_base_words_checked=checked_bases)
    if (n, length) in {(2, 4), (3, 6), (4, 6), (5, 6)}:
        answer["diagnostics"] = measured
    if bridge.count:
        samples = []
        for seed in (3781, 5579, 9023):
            rng = random.Random(seed)
            for w in (bridge.sample(rng.getrandbits),
                      bridge.sample_dyadic(rng.getrandbits, 8)):
                assert w in refs
                samples.append(w)
        answer["seeded_outputs_sha256"] = hashlib.sha256(repr(samples).encode()).hexdigest()
    else:
        for draw in (lambda: bridge.unrank(0), lambda: bridge.sample(lambda k: 0)):
            try:
                draw()
            except ValueError:
                continue
            raise AssertionError("an empty bridge accepted a sampling request")
    return answer


def remote(a, j):
    if j == a + 1:
        return (a,)
    first = tuple(range(a, j - 1))
    second = tuple(range(a + 1, j - 1))
    return first + (j - 1,) + first[::-1] + second + (j - 1,) + second[::-1]


def switch_fixture(n):
    slots = []
    def put(word):
        slots.append((word, word))
    for j in range(1, n - 1):
        slots.append(((j,), (n - 1,)))
    slots.append(((1,), (n - 1,)))
    for i in reversed(range(1, n - 1)):
        q = i + 2
        slots.append(((i, i + 1), (i + 1, i)))
        for j in range(q + 1, n + 1):
            word = remote(q, j)
            put(word)
            slots.append(((i, i + 1), (i + 1, i)))
            put(word[::-1])
    slots.append(((1, 2), (2, 1)))
    length = sum(len(a) for a, _ in slots)
    if length % 2:
        put((1,))
        length += 1
    switches = sum(a != b for a, b in slots)
    images = Counter()
    for choices in product((0, 1), repeat=switches):
        choices = iter(choices)
        word = []
        for a, b in slots:
            word.extend((a, b)[next(choices)] if a != b else a)
        images[action_on_basis(n, word)] += 1
    dimension = n * (n - 1) // 2
    expected = 1 << (dimension - 1)
    assert len(images) == expected
    assert set(images.values()) == {2 ** switches // expected}
    identity = tuple(1 << i for i in range(n))
    assert images[identity] == 2 ** switches // expected
    return dict(n=n, length=length, switches=switches, endpoints=expected,
                multiplicity=images[identity], exhaustive_assignments=2 ** switches)


def remote_check():
    checked = 0
    for n in range(2, 11):
        for a in range(1, n):
            for j in range(a + 1, n + 1):
                images = list(1 << i for i in range(n))
                images[j-1] ^= 1 << (a-1)
                assert action_on_basis(n, remote(a, j)) == tuple(images)
                checked += 1
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    script = Path(__file__).resolve()
    cases = [literal_case(n, length) for n, cap in ((1, 4), (2, 8), (3, 8), (4, 8), (5, 6))
             for length in range(cap + 1)]
    examples = []
    for base in ((2, 2, 1, 1), (2, 1, 1, 2)):
        fiber = FixedBaseLifts(4, base, 2)
        examples.append(dict(base=base, gap_vectors=fiber.vectors,
                             span_rank=rank(fiber.vectors), extensions=fiber.count))
    assert [v["extensions"] for v in examples] == [11, 9]
    out = dict(status="pass", python=platform.python_version(), dependencies="standard library",
               source_commit=args.source_commit,
               source_sha256={p.name: digest(p) for p in (script, script.with_name("extension_v1.py"))},
               seeds=[3781, 5579, 9023], cases=cases, extension_obstruction=examples,
               literal_switch_fixtures=[switch_fixture(n) for n in (3, 4, 5)],
               remote_transvection_checks=remote_check())
    tmp = args.out.with_suffix(".tmp")
    with tmp.open("x") as stream:
        json.dump(out, stream, indent=2, sort_keys=True)
        stream.write("\n")
    tmp.replace(args.out)


if __name__ == "__main__":
    main()
