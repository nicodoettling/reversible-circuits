"""Exact Q135 operator, point-conditioning and pinned-address checks."""

from collections import Counter, defaultdict
from itertools import combinations, product
import json


def extend(space, v):
    return space | frozenset(x ^ v for x in space)


def planes(n):
    levels = [{frozenset({0})}]
    for _ in range(n):
        levels.append({extend(s, v) for s in levels[-1]
                       for v in range(1 << n) if v not in s})
    return levels


def operators(n, counts):
    levels = planes(n)
    for j in range(1, (n + 1) // 2):
        above = defaultdict(list)
        below = defaultdict(list)
        for stub, middle in product(levels[j - 1], levels[j]):
            if stub < middle:
                below[stub].append(middle)
        for top, middle in product(levels[j + 1], levels[j]):
            if middle < top:
                above[top].append(middle)
        for middle in levels[j]:
            walk_up = Counter(x for group in above.values()
                              if middle in group for x in group)
            walk_down = Counter(x for group in below.values()
                                if middle in group for x in group)
            assert walk_up.total() == walk_up[middle] * (2**(j + 1) - 1)
            assert walk_down.total() == walk_down[middle] * (2**(n - j + 1) - 1)
            del walk_up[middle], walk_down[middle]
            assert walk_up == walk_down == Counter(
                x for x in levels[j] if len(x & middle) == 2**(j - 1))
            counts["centered_operator_rows"] += 1
    for r in range(1, n):
        for x in range(1 << n):
            row = Counter(x ^ y for s in levels[r] for y in s)
            diag = row.pop(x)
            assert row.total() == diag * (2**r - 1)
            assert len(row) == 2**n - 1 and len(set(row.values())) == 1
            counts["affine_operator_rows"] += 1


def selected_slice(counts):
    # Enumerate both t values *selected* by the point, not just fixed t.
    # Translate x to zero; work in one S of dimension 3.
    law = Counter()
    for tcol, ucol, icol in product(range(1, 8), repeat=3):
        plane = {0, ucol, icol, ucol ^ icol}
        if len(plane) < 4 or tcol in plane:
            continue
        for offset in range(8):
            t = int(offset not in plane)
            base = offset ^ (t * tcol)
            u = int(base not in (0, icol))
            i = int(base not in (0, ucol))
            assert base == u * ucol ^ i * icol
            law[base, ucol, icol, u, i] += 1
    assert len(law) == 7 * 6 * 4 and set(law.values()) == {8}
    counts["selected_slices"] = law.total()


def span(rows):
    s = frozenset({0})
    for v in rows:
        s = extend(s, v)
    return s


def apply(rows, x):
    return sum(((v & x).bit_count() & 1) << j for j, v in enumerate(rows))


def completion(counts):
    # Local dimension b=3; four supplied main positions, l=3.
    # Specializing three positions to constants can lose all three ranks.
    # Zero constants suffice for differences.
    cases = {}
    for rows in product(range(1, 16), repeat=3):
        if len(span(rows)) != 8:
            continue
        for pins in ((), *combinations(range(4), 3)):
            keep = 15 ^ sum(1 << j for j in pins)
            live = [r & keep for r in rows]
            basis = span(live)
            loss = 4 - len(basis).bit_length()
            suffix = []
            for j in range(4):
                if keep & (1 << j) and 1 << j not in basis:
                    suffix.append(1 << j)
                    basis = extend(basis, 1 << j)
            assert len(suffix) <= 4 and len(basis) == 1 << keep.bit_count()
            cases.setdefault((keep.bit_count(), loss), (live, suffix, keep))
            counts[f"completions_loss_{loss}"] += 1
    for live, suffix, keep in cases.values():
        for change in product(range(1, 8), repeat=3):
            if len(span(change)) != 8:
                continue
            images = {(apply(change, apply(live, x)), apply(suffix, x))
                      for x in range(16) if x & keep == x}
            assert len(images) == 1 << keep.bit_count()
            counts["shared_suffix_changes"] += 1
    # Dropping live t would not even work for an unpinned identity chart.
    assert len({(x & 3, x >> 3) for x in range(16)}) == 8
    counts["hardwired_slice_collision"] = True


if __name__ == "__main__":
    counts = Counter()
    for n in range(2, 7):
        operators(n, counts)
    selected_slice(counts)
    completion(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
