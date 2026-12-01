"""Exact finite checks of the canonical pair repair against a literal action.

Deterministic. Execute only through a coordinator-reserved bounded job.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import sys

from reference import endpoint as literal_action

ROLE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROLE.parent / "coordinator"))
import triangular_dense_v1 as canonical


def target_rows(n, word):
    images = literal_action("A", n, word)
    rows = []
    for row in range(n):
        rows.append(sum(
            (bool(images[1 << col] & (1 << row)) << col) for col in range(n)
        ))
    return tuple(rows)


def skeleton(word, n, layout):
    # Each entry is an independent list of possible literal substrings.
    # This representation needs neither the repair's bitlinear directions
    # nor its implementation of product or parity.
    parts = []
    offset = 0
    for j, width in enumerate(layout.singles):
        for x in word[offset:offset + width]:
            if x in (j, n - 2):
                parts.append(((j,), (n - 2,)))
            else:
                parts.append(((x,),))
        offset += width
    for i, (windows, gap) in enumerate(layout.windows):
        for _ in range(windows):
            pair = tuple(word[offset:offset + 2])
            if sorted(pair) == [i, i + 1]:
                parts.append(((i, i + 1), (i + 1, i)))
            else:
                parts.append((pair,))
            offset += 2
            for x in word[offset:offset + gap]:
                parts.append(((x,),))
            offset += gap
    for x in word[offset:]:
        parts.append(((x,),))
    return tuple(parts)


def expand(parts):
    return [tuple(x for block in blocks for x in block) for blocks in product(*parts)]


def parity_compatible(n, length):
    strict = [(r, c) for r in range(n) for c in range(r + 1, n)]
    for bits in product((0, 1), repeat=len(strict)):
        if sum(b for b, (r, c) in zip(bits, strict) if c == r + 1) % 2 != length % 2:
            continue
        rows = [1 << i for i in range(n)]
        for b, (r, c) in zip(bits, strict):
            rows[r] |= b << c
        yield tuple(rows)


def check_skeleton(n, members, layout, expect_good, every_target=True):
    counts = defaultdict(list)
    for word in members:
        counts[target_rows(n, word)].append(word)
    allowed = list(parity_compatible(n, len(members[0])))
    if expect_good:
        assert set(counts) == set(allowed)
        assert len({len(v) for v in counts.values()}) == 1

    targets = allowed if every_target else allowed[:1]
    decoded = 0
    prefix_counts_checked = 0
    for target in targets:
        outputs = Counter(canonical.repair(n, word, layout, target) for word in members)
        decoded += len(members)
        if not expect_good:
            assert outputs == Counter({None: len(members)})
            continue
        truth = counts[target]
        assert set(outputs) == set(truth)
        assert set(outputs.values()) == {len(allowed)}
        # A separate literal comparison at every prefix of every possible
        # input word includes both positive and zero continuation cylinders.
        ideal_prefixes = Counter(prefix for w in truth for prefix in all_prefixes(w))
        actual_prefixes = Counter()
        for word, weight in outputs.items():
            for prefix in all_prefixes(word):
                actual_prefixes[prefix] += weight
        for prefix in {p for word in members for p in all_prefixes(word)}:
            assert actual_prefixes[prefix] == len(allowed) * ideal_prefixes[prefix]
            prefix_counts_checked += 1
    return {
        "dimension": n,
        "length": len(members[0]),
        "orientations": len(members),
        "good": expect_good,
        "endpoint_coset_size": len(allowed),
        "targets_checked": len(targets),
        "target_decodings": decoded,
        "literal_prefix_comparisons": prefix_counts_checked,
        "fiber_sizes_seen": sorted({len(v) for v in counts.values()}),
    }


def all_prefixes(word):
    return (word[:i] for i in range(len(word) + 1))


def all_n3():
    layout = canonical.Layout((2,), ((2, 0),))
    parts = defaultdict(list)
    for word in product(range(2), repeat=6):
        parts[skeleton(word, 3, layout)].append(word)
    cases = []
    for shape, words in parts.items():
        assert sorted(words) == sorted(expand(shape))
        # n=3 has all singleton slots marked and tail row dimension one.
        good = any(len(options) == 2 for options in shape[2:])
        cases.append(check_skeleton(3, words, layout, good))
    assert sum(case["orientations"] for case in cases) == 64
    return cases


def n4_templates():
    layout = canonical.Layout((2, 2), ((2, 1), (2, 0)))
    # First two singleton letters may be 0/2, next two 1/2. Middle pair
    # intervals receive independent orientations before suffix choices.
    good = (0, 0, 1, 1, 0, 1, 2, 0, 1, 2, 1, 2, 1, 2)
    no_first_singleton = (1, 1) + good[2:]
    no_second_singleton = good[:2] + (0, 0) + good[4:]
    constant_row_one = good[:6] + (0,) + good[7:]
    no_row_two_marks = good[:10] + (0, 0, 0, 0)
    cases = {}
    for label, base, is_good in (
        ("all_good_even", good, True),
        ("outside_invertible_tail_odd", good + (2,), True),
        ("outside_invertible_tail_even", good + (2, 1), True),
        ("no_first_singleton", no_first_singleton, False),
        ("no_second_singleton", no_second_singleton, False),
        ("rank_one_row_one", constant_row_one, False),
        ("rank_zero_row_two", no_row_two_marks, False),
    ):
        shape = skeleton(base, 4, layout)
        members = expand(shape)
        assert len(set(members)) == len(members)
        cases[label] = check_skeleton(4, members, layout, is_good, every_target=is_good)
    return cases


def cp1():
    # Enumerate distinct latent addresses with binary oracle replies.
    mass = {"A": Fraction(21, 2200), "C": Fraction(1, 11),
            "D": Fraction(879, 1100)}
    norm = first_incidence = second_incidence = both = picked = Fraction()
    branches = Counter()
    for x, e0, e1, f0, f1 in product((0, 1), repeat=5):
        for kind, b in (("A", 0), ("A", 1), ("C", 0), ("C", 1), ("D", None)):
            if kind == "C" and x != b:
                continue
            weight = mass[kind] / 32
            norm += weight
            branches[kind, b] += weight
            if b == 0:
                first_incidence += weight
                if kind == "A":
                    second_incidence += weight
            if x == b:
                picked += weight
                if kind == "A":
                    both += weight
    assert norm == Fraction(10, 11)
    assert branches["A", 0] / norm == Fraction(21, 2000)
    assert branches["C", 0] / norm == Fraction(1, 20)
    assert branches["D", None] / norm == Fraction(879, 1000)
    assert first_incidence / norm == Fraction(121, 2000)
    assert second_incidence / norm == Fraction(21, 2000)
    assert both / picked == Fraction(21, 221)
    assert both / norm == Fraction(21, 2000) > Fraction(1, 100)
    return {
        "vk1_probability": str(norm),
        "joint_selected_hit": str(both / norm),
        "post_hit_second_incidence": str(both / picked),
        "invalid_marginal_product": "1/100",
    }


def boundaries():
    def no_bits(_):
        raise AssertionError("deterministic boundary consumed bits")

    assert canonical.sample_dense(1, 0, 2, no_bits) == ()
    assert canonical.sample_dense(2, 4, 2, no_bits) == (0,) * 4
    for n, length in ((1, 2), (2, 1), (3, 5), (3, 4)):
        try:
            canonical.sample_dense(n, length, 2, no_bits)
        except ValueError:
            pass
        else:
            raise AssertionError("infeasible or uncertified call should raise")
    assert canonical.binary_precision("00010000") == 4

    widths = []
    def zero_bits(width):
        widths.append(width)
        return 0
    layout = canonical.certified_layout(3, 1)
    output = canonical.sample_dense(3, layout.length, 1, zero_bits)
    assert output == (0,) * layout.length
    expected_width = (2 - 1).bit_length() + (layout.length - 1).bit_length() + 1 + 2
    assert widths == [expected_width] * layout.length

    precision = 2
    width = (3 - 1).bit_length() + (2 - 1).bit_length() + precision + 2
    doubles = Counter()
    for raw in range(1 << width):
        def take_bits(requested):
            assert requested == width
            return raw
        word = canonical.sample_dense(4, 2, precision, take_bits)
        assert word[0] == word[1]
        doubles[word] += 1
    tv = sum(abs(Fraction(weight, 1 << width) - Fraction(1, 3))
             for weight in doubles.values()) / 2
    assert tv <= Fraction(1, 2**precision)
    return {"forced_dense_fallback_length": layout.length,
            "fallback_calls": len(widths), "bits_per_call": expected_width,
            "length_two_exact_tv": str(tv)}


def main():
    source = ROLE.parent / "coordinator" / "triangular_dense_v1.py"
    source_hash = sha256(source.read_bytes()).hexdigest()
    assert source_hash == "b22a0f5af90a8523bdab83fc92e3113e8dd21d8126a0c25d7a1143fbc0e0cbf3"
    print(json.dumps({
        "method": "exhaustive deterministic literal-word and point actions",
        "python": platform.python_version(),
        "seeds": [],
        "canonical_source_sha256": source_hash,
        "cp1": cp1(),
        "n3_complete": all_n3(),
        "n4_templates": n4_templates(),
        "boundary_probes": boundaries(),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
