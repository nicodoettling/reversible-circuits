"""Small exact checks for Q151. Abstract binary arrays, no keys or assumptions."""
from itertools import product
import json
from fractions import Fraction


def teacher(row, omit):
    for j, mask in enumerate(row):
        if not (mask & ~(1 << omit)):
            return j
    return None


def holders(row):
    mask = 0
    for errors in row:
        if not errors:
            return mask
        if errors.bit_count() == 1:
            mask |= errors
    raise ValueError("no clean projection")


def compare(slots, projections, columns):
    arrays = 0
    pairs = 0
    mismatches = 0
    r = slots - 1
    rows = [row for row in product(range(1 << slots), repeat=projections)
            if 0 in row]
    for matrix in product(rows, repeat=columns):
        arrays += 1
        union = 0
        for row in matrix:
            union |= holders(row)
        names = [tuple(teacher(row, i) for row in matrix) for i in range(slots)]
        diff = 0
        for i, j in product(range(slots), repeat=2):
            if i == j:
                continue
            assert (names[i] != names[j]) == bool(union & ((1 << i) | (1 << j)))
            diff += int(names[i] != names[j])
        other = slots - union.bit_count()
        assert diff == slots * r - other * (other - 1)
        mismatches += diff
        pairs += slots * r
    return dict(slots=slots, projections=projections, columns=columns,
                arrays=arrays, comparisons=pairs, mismatches=mismatches)


def refit():
    # One row, two projections, d=2, four columns. Use fixed
    # 2-bit features, enumerate all binary targets, and all compatible teachers for
    # a repeated-position layout. Do not prescribe an incumbent tie.
    checked = 0
    overflow = 0
    readings = []
    features = [(1, 3), (3, 1), (3, 3), (1, 1)]
    for z in product(range(4), repeat=2):
        readings.append([tuple((mask & bits).bit_count() % 2
                               for mask, bits in zip(row, z)) for row in features])
    for y, t in product(product(range(2), repeat=4), repeat=2):
        bad = [{m for m in range(4) if prediction[m][t[m]] != y[m]}
               for prediction in readings]
        if all(bad):
            continue
        failures = [{m for m in range(4) if y[m] not in prediction[m]}
                    for prediction in readings]
        assert all(f <= w for f, w in zip(failures, bad))
        seen = 0
        for anchors in product(range(4), repeat=3):
            i = next(i for i, wrong in enumerate(bad) if wrong.isdisjoint(anchors))
            seen += int(len(failures[i]) > 1)
            checked += 1
        assert Fraction(seen, 4**3) <= sum(
            Fraction(4 - len(w), 4)**3 for w in set(map(frozenset, bad)) if len(w) > 1
        )
        overflow += seen
    return dict(checked=checked, excess=overflow)


if __name__ == "__main__":
    print(json.dumps({"teachers": [compare(*args) for args in
                                   [(2, 1, 1), (3, 3, 2), (4, 2, 3)]],
                      "refit": refit()}, indent=2))
