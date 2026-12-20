"""Finite checks for Q113 on deterministic lists of binary vectors."""

from collections import Counter
from itertools import combinations, product
import json


def apply(rows, x):
    return sum(((x & m).bit_count() & 1) << i for i, m in enumerate(rows))


def matrix(n, child, bit):
    # Count bad pairs by their XOR differences. These are precisely
    # the constraints M db = da, with multiplicity over addresses.
    events = Counter()
    for x in range(1 << n):
        pairs = product(set(child[x & ~bit]), set(child[x | bit]))
        for (a, b), (c, d) in combinations(pairs, 2):
            if b != d:
                events[a ^ c, b ^ d] += 1

    def scaled(rows, fixed):
        total = 0
        for (a, b), weight in events.items():
            free_rows = 0
            for i, mask in enumerate(fixed):
                if b & ~mask:
                    free_rows += 1
                elif ((rows[i] & b).bit_count() ^ (a >> i)) & 1:
                    break
            else:
                total += weight << (n - free_rows)
        return total

    rows, fixed = [0] * n, [0] * n
    start = cost = scaled(rows, fixed)
    assert start == sum(events.values())
    for i, j in product(range(n), repeat=2):
        fixed[i] |= 1 << j
        zero = scaled(rows, fixed)
        rows[i] |= 1 << j
        one = scaled(rows, fixed)
        assert zero + one == 2 * cost
        if zero <= one:
            rows[i] ^= 1 << j
        cost = min(zero, one)
    assert cost <= start
    return rows, cost >> n


def compose(a, b):
    return [{i for j in row for i in b[j]} for row in a]


def balanced(relations):
    if len(relations) == 1:
        return relations[0]
    mid = len(relations) // 2
    return compose(balanced(relations[:mid]), balanced(relations[mid:]))


def check(stats, n, h, q, damage):
    size = 1 << n
    domain = range(size)
    truth = [tuple((3*x + 5) % size for x in domain)]
    # At level zero all readings are permutations, including duplicates.
    menus = [[tuple(y ^ ((i+1) % (q-1)) for i in range(q)) for y in truth[0]]]
    layers, excluded = [], set()
    for l in range(1, h+1):
        bit = 1 << (l-1)
        old, child = truth[-1], menus[-1]
        rows, collisions = matrix(n, child, bit)
        stats['greedy_folds'] += 1
        stats['matrix_bit_decisions'] += n*n
        if damage == 'collapse' and l == h:
            rows = [0] * n
            collisions = None
        mapped = [apply(rows, y) for y in domain]
        new = [old[x & ~bit] ^ mapped[old[x | bit]] for x in domain]
        assert all(new[x] == new[(x >> l) << l] for x in domain)
        parent, actual = [], 0
        for x in domain:
            left, right = child[x & ~bit], child[x | bit]
            values = Counter(a ^ mapped[b]
                             for a, b in product(set(left), set(right)))
            actual += sum(c*(c-1)//2 for c in values.values())
            if max(values.values()) > 1:
                excluded.add(x)
                stats['collision_addresses_over_levels'] += 1
            if old[x & ~bit] not in left or old[x | bit] not in right:
                excluded.add(x)
            guesses = [(new[x] ^ ((i*i + 3*i + x + l) % size))
                       for i in range(q)]
            guesses[(x+l) % q] = new[x]
            if damage == 'omit' and (x+3*l) % 7 == 0:
                guesses = [new[x] ^ 1] * q
            parent.append(guesses)
        if collisions is not None:
            assert actual == collisions <= q**4
        layers.append((mapped, bit))
        truth.append(new)
        menus.append(parent)

    for x in domain:
        root = truth[-1][(x >> h) << h]
        active = {i for i, a in enumerate(menus[-1][x]) if a == root}
        if not active:
            excluded.add(x)
        chain = []
        reachable = active
        for l in reversed(range(h)):
            mapped, bit = layers[l]
            sibling = menus[l][x ^ bit]
            candidates = [{(a ^ mapped[b]) if not x & bit
                           else (b ^ mapped[a]) for b in sibling}
                          for a in menus[l][x]]
            rel = [{c for c in range(q) if p in candidates[c]}
                   for p in menus[l+1][x]]
            chain.append(rel)
            reachable = {k for j in reachable for k in rel[j]}
        total = balanced(chain)
        marked = {k for j in active for k in total[j]}
        assert marked == reachable
        choices = {menus[0][x][j] for j in marked}
        if x not in excluded:
            assert choices == {truth[0][x]}
            stats['good_addresses'] += 1
        else:
            stats['excluded_addresses'] += 1
        stats['multiple_marked'] += int(len(marked) > 1)
        stats['empty_default'] += int(not marked)
        result = menus[0][x][min(marked, default=0)]
        stats['wrong_on_excluded'] += int(result != truth[0][x])
        stats['balanced_products'] += 1
    stats['cases'] += 1


stats = Counter()
for n, q, damage in product((4, 6, 8), (3, 5), ('none', 'omit', 'collapse')):
    for h in (1, n-1, n):
        check(stats, n, h, q, damage)
assert all(stats[k] for k in ('good_addresses', 'multiple_marked',
                              'wrong_on_excluded', 'empty_default'))
print(json.dumps(stats, sort_keys=True, indent=2))
