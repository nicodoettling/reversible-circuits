"""Q33: all three-variable bit tables, block tests of sizes one and two."""

import json
from collections import Counter
from functools import cache
from itertools import combinations


def partitions(size):
    if not size:
        yield ()
        return
    x = size - 1
    for blocks in partitions(x):
        yield blocks + ((x,),)
        for i, block in enumerate(blocks):
            yield blocks[:i] + (block + (x,),) + blocks[i+1:]


def deposit(x, positions):
    return sum(((x >> i) & 1) << j for i, j in enumerate(positions))


@cache
def states(u):
    out = []
    for width in range(1, min(2, u) + 1):
        for chosen in combinations(range(u), width):
            remaining = tuple(i for i in range(u) if i not in chosen)
            out.append((remaining, tuple(
                tuple(deposit(b, chosen) | deposit(x, remaining)
                      for x in range(1 << len(remaining)))
                for b in range(1 << width))))
    return out


def select(table, positions):
    return sum(((table >> x) & 1) << j for j, x in enumerate(positions))


@cache
def solve(u, table):
    full = (1 << (1 << u)) - 1
    leaf = min((0, full), key=lambda v: (v ^ table).bit_count())
    flips = leaf ^ table
    # Charge, reconstructed table, count of non-leaf point corrections.
    best = (1 + flips.bit_count(), leaf ^ flips, 0)
    exact = 1 if not flips else 1 << u
    for remaining, locations in states(u):
        rows = [select(table, loc) for loc in locations]
        children = [solve(len(remaining), row) for row in rows]
        # Independent exact-tree optimum: group equal child tables together.
        exact = min(exact, sum(solve(len(remaining), v)[0] for v in set(rows)))
        for partition in partitions(len(rows)):
            cost = corrections = reconstructed = 0
            for block in partition:
                charge, rep = min(
                    (children[i][1][0] +
                     sum((rows[j] ^ rows[i]).bit_count() for j in block), i)
                    for i in block)
                cost += charge
                _, child, count = children[rep][1]
                corrections += count
                for j in block:
                    change = rows[j] ^ rows[rep]
                    corrections += change.bit_count()
                    reconstructed |= deposit(child ^ change, locations[j])
            assert reconstructed == table
            best = min(best, (cost, reconstructed, corrections))
    return exact, best


def main():
    counts = Counter()
    for u in range(4):
        tables = range(1 << (1 << u))
        for table in tables:
            exact, (cost, reconstructed, _) = solve(u, table)
            assert reconstructed == table and 1 <= cost <= exact
            counts["tables"] += 1
            counts["strict_repair_savings"] += int(cost < exact)
            for witness in tables:
                leaves = solve(u, witness)[0]
                errors = (table ^ witness).bit_count()
                assert cost <= leaves + (2*u + 1)*errors
                counts["witness_pairs"] += 1
    for g in (1, 2, 3):
        for box in range(1, 1 << (1 << g)):
            total = 0
            for fixed in range(1 << g):
                images = {x & fixed for x in range(1 << g) if (box >> x) & 1}
                total += (1 << fixed.bit_count())*len(images)
            e = 2*g*3**g
            assert total**e <= box.bit_count()**(e-1) * (3**g)**e
            counts["box_moments"] += 1
    # An almost-XOR test has one exceptional entry in its first class.
    x = sum(((((i >> 0) ^ (i >> 1) ^ (i >> 2) ^ (i >> 3)) & 1) << i)
            for i in range(16)) ^ 1
    exact, (cost, reconstructed, corrections) = solve(4, x)
    assert reconstructed == x and cost < exact and corrections == 1
    counts.update(four_bit_exact=exact, four_bit_charge=cost,
                  four_bit_internal_repairs=corrections)
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
