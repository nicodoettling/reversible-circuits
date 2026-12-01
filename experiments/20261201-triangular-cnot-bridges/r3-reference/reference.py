"""Exact tiny bridge reference by direct action on actual input bit strings.

Deterministic. Contains no experimental call at import. Print JSON to stdout;
use the campaign coordinator's approved run allowance before executing.
"""

from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from math import comb
import platform


def alphabet_size(family, dimension):
    return dimension - 1 if family == "A" else 2 * dimension


def endpoint(family, dimension, word):
    """Permutation as a function table. Bit 0 indexes the first matrix row."""
    bits = dimension if family == "A" else dimension + 1
    outputs = []
    for initial in range(1 << bits):
        state = initial
        for letter in reversed(word):
            if family == "A":
                if state & (1 << (letter + 1)):
                    state ^= 1 << letter
            elif letter < dimension:
                state ^= 1 << letter
            elif state & (1 << (letter - dimension)):
                state ^= 1 << dimension
        outputs.append(state)
    return tuple(outputs)


def upper_subsequence_action(n, word):
    # Number modulo 2 of increasing subsequences i,i+1,...,j-1.
    entries = []
    for i in range(n):
        partial = [0] * n
        partial[i] = 1
        for letter in word:
            if letter >= i:
                partial[letter + 1] ^= partial[letter]
        entries.append(sum(value << j for j, value in enumerate(partial)))
    return tuple(
        sum(((row & state).bit_count() % 2) << i for i, row in enumerate(entries))
        for state in range(1 << n)
    )


def append_local(state, letter):
    # The state is the affine function (x+a, z+b*x+c). Append a gate on the
    # right, hence the current b multiplies its input shift for an X gate.
    a, b, c = state
    if letter == 0:
        return (a ^ 1, b, c ^ b)
    return (a, b ^ 1, c)


@lru_cache(maxsize=None)
def local_row(length):
    if length == 0:
        return {(0, 0, 0): 1}
    row = Counter()
    for state, weight in local_row(length - 1).items():
        for letter in (0, 1):
            row[append_local(state, letter)] += weight
    return row


def projected_state(d, word):
    states = [(0, 0, 0) for _ in range(d)]
    for letter in word:
        index = letter if letter < d else letter - d
        states[index] = append_local(states[index], int(letter >= d))
    return states


@lru_cache(maxsize=None)
def completion_count(states, remaining):
    """Shuffle local inverse endpoint types and use one global central bit."""
    target_c = 0
    values = {(0, 0): 1}
    for a, b, c in states:
        target_c ^= c ^ (a * b)
        updated = Counter()
        for (used, center), old_weight in values.items():
            for length in range(remaining - used + 1):
                interleavings = comb(used + length, length)
                for local_center in (0, 1):
                    local_weight = local_row(length).get((a, b, local_center), 0)
                    if local_weight:
                        updated[used + length, center ^ local_center] += (
                            old_weight * interleavings * local_weight
                        )
        values = updated
    return values.get((remaining, target_c), 0)


def word_hash(words):
    digest = sha256()
    for word in words:
        digest.update((json.dumps(word, separators=(",", ":")) + "\n").encode())
    return digest.hexdigest()


def test_case(family, dimension, length):
    alphabet = range(alphabet_size(family, dimension))
    identity = endpoint(family, dimension, ())
    bridge = []
    for word in product(alphabet, repeat=length):
        literal_endpoint = endpoint(family, dimension, word)
        if family == "A":
            assert upper_subsequence_action(dimension, word) == literal_endpoint
        if literal_endpoint == identity:
            bridge.append(word)

    counts = Counter()
    first_symbols = Counter()
    for word in bridge:
        if word:
            first_symbols[word[0]] += 1
        for used in range(length + 1):
            counts[word[:used]] += 1

    prefixes_checked = 0
    if family == "B":
        for used in range(length + 1):
            for prefix in product(alphabet, repeat=used):
                states = tuple(projected_state(dimension, prefix))
                assert completion_count(states, length - used) == counts[prefix]
                prefixes_checked += 1

    if length == 0:
        assert bridge == [()]
    if length == 2:
        assert bridge == [(i, i) for i in alphabet]
    if length % 2:
        assert not bridge
    if not alphabet and length:
        assert not bridge
    if family == "A" and dimension == 2 and length % 2 == 0:
        assert bridge == [(0,) * length]
    if (family, dimension) in {("A", 3), ("B", 1)} and length in (0, 2, 4):
        assert len(bridge) == {0: 1, 2: 2, 4: 6}[length]

    return {
        "family": family,
        "parameter": dimension,
        "length": length,
        "literal_words_enumerated": len(alphabet) ** length,
        "identity_words": len(bridge),
        "bridge_sha256": word_hash(bridge),
        "first_symbol_counts": [first_symbols[i] for i in alphabet],
        "positive_prefixes": len(counts),
        "b_all_prefix_completion_counts_checked": prefixes_checked,
    }


def special_probes():
    # A orientation on a vector with only the final bit set.
    assert endpoint("A", 3, (0, 1))[4] == 7
    assert endpoint("A", 3, (1, 0))[4] == 6
    # For B, coordinate 1 indices are 0 and 2, coordinate 2 indices 1 and 3.
    flip_z = tuple(x ^ 4 for x in range(8))
    central_one = (0, 2, 0, 2)
    central_two = (1, 3, 1, 3)
    assert endpoint("B", 2, central_one) == flip_z
    assert endpoint("B", 2, central_two) == flip_z
    assert endpoint("B", 2, central_one + central_two) == tuple(range(8))
    assert endpoint("B", 2, (0, 3)) == endpoint("B", 2, (3, 0))
    assert endpoint("B", 2, (2, 0))[0] == 5
    assert endpoint("B", 2, (0, 2))[0] == 1
    return {
        "A_distinct_order_images_on_4": [7, 6],
        "B_distinct_order_images_on_0": [5, 1],
        "B_two_central_projections_cancel": True,
        "B_distinct_coordinate_XY_commute": True,
    }


def main():
    cases = []
    for family, dimensions in (("A", range(1, 5)), ("B", range(3))):
        for dimension in dimensions:
            for length in range(7):
                cases.append(test_case(family, dimension, length))
    print(json.dumps({
        "method": "exhaustive deterministic action on every input",
        "python": platform.python_version(),
        "seeds": [],
        "families": {"A": "letter i toggles bit i when bit i+1 is set",
                     "B": "letters 0..d-1 are X and d..2d-1 are Y"},
        "suffix_action_convention": "rightmost gate first",
        "probes": special_probes(),
        "cases": cases,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
