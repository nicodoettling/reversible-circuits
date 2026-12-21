"""Q183: exact finite flag averages and same-wire switch bookkeeping."""

import json
from collections import Counter
from fractions import Fraction
from itertools import product


def coset(space, x):
    return frozenset(y ^ x for y in space)


def grassmann(m):
    levels = [{frozenset({0})}]
    for _ in range(m):
        levels.append({v | coset(v, x) for v in levels[-1]
                       for x in range(1 << m) if x not in v})
    return levels


def incidence():
    transitions = flags = 0
    for m in range(2, 6):
        levels = grassmann(m)
        for j in range(1, m):
            low, middle, high = levels[j-1:j+2]
            down = {h: [v for v in middle if v < h] for h in high}
            up = {w: [v for v in middle if w < v] for w in low}
            r = Fraction(1, 2**(j+1)-1)
            t = Fraction(1, 2**(m-j+1)-1)
            a = (r-t)/(1-t)
            for space in middle:
                c = Counter(v for h in high if space < h for v in down[h])
                d = Counter(v for w in low if w < space for v in up[w])
                assert c.keys() == d.keys()
                for v in middle:
                    assert (Fraction(c[v], c.total()) ==
                            a*(space == v)+(1-a)*Fraction(d[v], d.total()))
                    transitions += 1
        for z, level in enumerate(levels[1:m], 1):
            # For each affine flat reconstruct every compatible ambient
            # direction, including when two z-flats cannot be disjoint.
            for l in range(z+1, m+1):
                counts = Counter()
                for big in levels[l]:
                    for small in level:
                        if small < big:
                            for flat in {coset(small, x) for x in range(1 << m)}:
                                containing = coset(big, min(flat))
                                assert flat <= containing
                                counts[flat] += 1
                                flags += 1
                assert len(counts) == len(level) * 2**(m-z)
                assert len(set(counts.values())) == 1
    return {"matrix_entries": transitions, "affine_flags": flags}


def even(w):
    return sum(a > b for i, a in enumerate(w) for b in w[i+1:]) % 2 == 0


def labels(w):
    return [tuple(sorted(w[i:i+2])) for i in range(0, 16, 2)]


def switch_rows():
    # Coordinates (x, v, t) of widths (1, 2, 1). The third word
    # permutes reserve images, the fourth swaps across the coset of v=0.
    words = [tuple(range(16)), tuple(i ^ ((i >> 2) & 1) for i in range(16)),
             tuple(i ^ (8 if i & 2 == 0 else 0) for i in range(16)),
             tuple(i ^ (2 if i & 4 == 0 else 0) for i in range(16))]
    assert all(even(w) for w in words)
    answers = [labels(w) for w in words]
    flats = {coset(v, x) for v in grassmann(3)[2] for x in range(8)}
    proposals = [(i, f) for i, f in product(range(len(words)), flats)]
    proposals.append((0, frozenset()))
    count = exact = collisions = 0
    for trio in product(proposals, repeat=3):
        assigned = [set() for _ in trio]
        wrong = empty = 0
        for u in range(8):
            active = [i for i, (_, f) in enumerate(trio) if u in f]
            if not active:
                empty += 1
                continue
            votes = {i: answers[trio[i][0]][u] for i in active}
            tally = Counter(votes.values())
            winner = max(active, key=lambda i: tally[votes[i]])
            assigned[winner].add(u)
            wrong += votes[winner] != answers[0][u]
        perm = list(range(16))
        reserve = 0
        seen = set()
        collision = False
        for (i, _), target in zip(trio, assigned):
            rows = set()
            for u in target:
                if u % 4:
                    rows ^= {u, u & ~3}
            assert len(rows) % 2 == 0
            assert rows ^ target <= {0, 4}
            reserve += len(rows ^ target)
            for u in rows:
                a, b = answers[i][u]
                collision |= a in seen or b in seen
                seen.update((a, b))
                perm[a], perm[b] = perm[b], perm[a]
        distance = sum(y != x ^ 1 for x, y in enumerate(perm))
        assert even(perm)
        assert distance <= 4*wrong + 2*empty + 2*reserve
        count += 1
        exact += distance == 0
        collisions += collision
    assert count == len(proposals)**3 and exact and collisions
    return {"ordered_lists": count, "exact_before_repair": exact,
            "overlapping_images": collisions}


if __name__ == "__main__":
    print(json.dumps({"incidence": incidence(), "switch": switch_rows()},
                     indent=2, sort_keys=True))
