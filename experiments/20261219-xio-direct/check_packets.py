"""Small deterministic checks of Q27 and Q28. Not the asymptotic compiler."""

import json
from collections import Counter, defaultdict
from itertools import combinations, product


def hashes():
    counts = Counter()
    for n, s in ((3, 2), (4, 2), (5, 3)):
        size = 1 << s
        for diff in range(1, 1 << n):
            images = Counter()
            for diagonal in range(1 << (n+s-1)):
                value = sum((((diagonal >> i) & diff).bit_count() & 1) << i
                            for i in range(s))
                images[value] += 1
            assert len(images) == size and set(images.values()) == {1 << (n-1)}
            counts["nonzero_differences"] += 1
            counts["toeplitz_images"] += images.total()
    return counts


def conjugates(m, offsets):
    n = 4*m

    def change(x):
        return x ^ (8 if x % 4 == 3 else 0)

    def plain(x):
        return x ^ 4 ^ offsets[x >> 3]

    C = [change(plain(change(x))) for x in range(n)]
    S = [[change(change(x) ^ i) for x in range(n)] for i in range(4)]
    for i, perm in enumerate(S):
        for x in range(n):
            assert C[C[x]] == x != C[x]
            assert C[perm[x]] == perm[C[x]] and (x ^ perm[x]) % 4 == i
    return C, S


def labels(C, S):
    # Each edge is encoded first by its degree-two evaluation vector.
    # Quotient by the differences for J: equality in this quotient
    # is equality for every invariant coefficient vector.
    n = len(C)
    monomials = [i for i in range(n) if i.bit_count() <= 2]
    base = [sum((x & m == m) << j for j, m in enumerate(monomials))
            for x in range(n)]
    vectors = {(x, z): base[x] << (len(monomials) * (x ^ z))
               for x, z in product(range(n), repeat=2)}
    pivots = {}

    def reduce_row(v):
        for bit in sorted(pivots, reverse=True):
            if (v >> bit) & 1:
                v ^= pivots[bit]
        return v

    for (x, z), v in vectors.items():
        w = reduce_row(v ^ vectors[C[x], C[z]])
        if w:
            pivots[w.bit_length()-1] = w
    lab = {e: reduce_row(v) for e, v in vectors.items()}
    for (x, z), key in lab.items():
        assert key == lab[C[x], C[z]]
    for perm in S:
        for x, z in enumerate(perm):
            key = lab[x, z]
            assert all(key != lab[x, w] for w in range(n) if w != z)
            assert all(key != lab[w, z] for w in range(n) if w != x)
    return Counter(pair_labels=len(lab), witness_edges=n*len(S),
                   distinct_labels=len(set(lab.values())))


def transport(C, collapse):
    # Make the maps non-injective on purpose. The abstract assignment
    # stage requires different keys at a destination, not a bijection.
    n = len(C)
    maps = []
    for i in range(4):
        q = [-1]*n
        for x, y in enumerate(C):
            if x < y:
                possible = [z for z in range(n)
                            if (z ^ x) % 4 == i == (C[z] ^ y) % 4]
                z = possible[0 if collapse else x % len(possible)]
                q[x], q[y] = z, C[z]
        assert all(q[C[x]] == C[q[x]] for x in range(n))
        maps.append(q)
    return maps


def tag_trials(C, maps):
    n = len(C)
    g = [(x ^ y) % 4 for x, y in enumerate(C)]
    counts = Counter()
    chart_product = list(range(n))
    swapped = set()
    for trial in range(4):
        rank_lists = defaultdict(list)
        for x in range(n):
            i = min(x % 4, (x ^ trial) % 4)
            z = maps[i][x]
            assert z % 4 in (0, trial) and g[z] == g[x]
            counts["tag_identities"] += 1
            key = (i, min(x, C[x]))
            rank_lists[z].append((key, x))
        for pairs in rank_lists.values():
            pairs.sort()
            assert len(set(key for key, x in pairs)) == len(pairs)
        move = list(range(n))
        for z, pairs in rank_lists.items():
            if g[z] != trial:
                counts["unrelated_lists"] += 1
                continue
            assert z not in swapped
            swapped.add(z)
            opposite = rank_lists[C[z]]
            assert len(pairs) == len(opposite)
            for (key, x), (other, y) in zip(pairs, opposite):
                assert key == other and y == C[x]
                move[x] = y
            counts["merged_lists"] += len(pairs) > 1
        assert move == [y if g[x] == trial else x for x, y in enumerate(C)]
        chart_product = [move[x] for x in chart_product]
    assert chart_product == C and len(swapped) <= 2*(n//4)
    counts["chart_products"] += 1
    return counts


def clipped_lists():
    counts = Counter()
    # Every weak composition of 8 into 8 lists, buckets of size 4,
    # for the seven possible nonzero top rows in dimension three.
    for separators in combinations(range(15), 7):
        boundaries = (-1,) + separators + (15,)
        m = [b-a-1 for a, b in zip(boundaries, boundaries[1:])]
        best = None
        total = 0
        for row in range(1, 8):
            bins = [[], []]
            for z, size in enumerate(m):
                bins[(row & z).bit_count() & 1].extend((z, j) for j in range(size))
            cost = sum((len(block)-4)**2 for block in bins)
            total += cost
            if best is None or cost < best[0]:
                best = (cost, bins)
        assert total <= 7*sum(v*v for v in m)
        cost, bins = best
        kept = {p: 4*i+j for i, block in enumerate(bins)
                for j, p in enumerate(block[:4])}
        reverse = {v: p for p, v in kept.items()}
        assert len(reverse) == len(kept)
        assert all(reverse[v] == p for p, v in kept.items())
        assert (2*(8-len(kept)))**2 <= 2*cost
        counts["bin_profiles"] += 1
        counts["clipped_profiles"] += len(kept) < 8
    return counts


def main():
    counts = hashes() + clipped_lists()
    for m in (4, 8):
        for offsets in product(range(4), repeat=m//2):
            C, S = conjugates(m, offsets)
            if m == 4:
                counts.update(labels(C, S))
            for collapse in (False, True):
                counts.update(tag_trials(C, transport(C, collapse)))
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
