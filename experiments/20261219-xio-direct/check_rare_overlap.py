"""Q60 cube and second moment accounting, with rational arithmetic."""
from fractions import Fraction
from itertools import product
import json


def edges(k):
    # Units of 1/(2K), always assign an edge to its chosen endpoint.
    scale = 2 * k
    size = 1 << k
    count = 0
    totals = [[0] * size for _ in range(3)]
    for z in range(size):
        for i in range(k):
            if z & (1 << i):
                continue
            other = z | (1 << i)
            fixed_carry = z.bit_count() // 2 == other.bit_count() // 2
            assert fixed_carry == (z.bit_count() % 2 == 0)
            if not fixed_carry:
                continue
            count += 1
            totals[0][z] += 1
            totals[1][other] += 1
            totals[2][other if (z + i) % 2 else z] += 1
    assert count == k * size // 4
    for assignment in totals:
        assert max(assignment) <= k
        mean = Fraction(sum(assignment), scale * size)
        square = Fraction(sum(x * x for x in assignment), scale * scale * size)
        assert mean == Fraction(1, 8)
        second_cap = mean + square + Fraction(1, 16)
        assert second_cap <= Fraction(1, 4)
        assert (mean / 4) ** 2 / second_cap >= Fraction(1, 256)
    return count


def two_bits():
    # A toy erasure channel: 0,1 are visible, 2 is a blank.
    # Of the 18 (carry, record) combinations, eight are feasible at
    # carry zero and four at carry one. Enumerate their decision tables.
    observations = {}
    by_bits = []
    for bits in product(range(2), repeat=2):
        ids = []
        for mask in product(range(2), repeat=2):
            record = tuple(bit if visible else 2 for bit, visible in zip(bits, mask))
            event = sum(bits) // 2, record
            ids.append(observations.setdefault(event, len(observations)))
        by_bits.append((sum(bits) % 2, ids))
    assert len(observations) == 12
    total = 1 << len(observations)
    best = 16
    for answers in range(total):
        errors = sum(((answers >> i) & 1) != parity
                     for parity, ids in by_bits for i in ids)
        best = min(errors, best)
    assert best == 3
    return total, str(Fraction(best, 16))


if __name__ == "__main__":
    decisions, error = two_bits()
    print(json.dumps({"eligible_edges": sum(edges(k) for k in range(2, 13)),
                      "dimensions": list(range(2, 13)),
                      "toy_boolean_functions": decisions,
                      "toy_minimum_error": error}, sort_keys=True, indent=2))
