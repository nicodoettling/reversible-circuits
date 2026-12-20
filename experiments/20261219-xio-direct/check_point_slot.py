"""Q10: exact ring identities and uniform slot placement. No security tests."""

from collections import Counter
from itertools import permutations, product
from math import perm
import json


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def add(x, y, q):
    return tuple((a + b) % q for a, b in zip(x, y))


def times(c, x):
    return tuple(c * a for a in x)


def check_table():
    q = 16
    half = q // 2
    table = (1, 15, 8)
    noise = (-1, 1, 0)
    old_t = ((4, 3, 5), (11, 9, 15))
    old_f = ((1, 0, 0), (0, 1, 0), (0, 0, -1))
    count = 0
    values = set()
    for t, theta in product(range(3), range(q)):
        v = (-theta, 1)
        z = [(a * theta + half * (i == t) + noise[i]) % q
             for i, a in enumerate(table)]
        public = list(zip(table, z))
        for delta in product((-1, 0, 1), repeat=3):
            old = tuple(int(d < 0) for d in delta)
            new = add(old, delta, q)
            new_t = [add(row, times(-value, delta), q)
                     for row, value in zip(old_t, v)]
            for h in product((0, 1), repeat=3):
                c = dot(delta, h)
                values.add(c)
                first = tuple(dot(row, h) % q for row in old_t)
                last = tuple(dot(row, h) % q for row in new_t)
                assert last == add(first, times(-c, v), q)
                for i, row in enumerate(public):
                    e = noise[i]
                    before = dot(old_f[i], h) + half * dot(old, h) + dot(row, first)
                    after = dot(old_f[i], h) + c * e + dot(row, last)
                    after += half * dot(new if i == t else old, h)
                    assert (before - after) % q == 0
                    for flag in (0, 1):
                        updated = flag ^ ((c % 2) if i == t else 0)
                        a = (before - dot(row, first) - half * flag) % q
                        b = (after - dot(row, last) - half * updated) % q
                        assert b == (a + c * e) % q
                        count += 1
    return {"readings": count, "signed_changes": sorted(values)}


def assignments(marks, p):
    for slots in permutations(range(p), len(marks)):
        result = [-1] * p
        for label, slot in zip(marks, slots):
            result[slot] = label
        yield tuple(result)


def check_shares():
    q = 4
    p = 3
    states = list(product(range(q), repeat=2))
    changes = 0
    for theta, sign, occupied in product(range(q), (-1, 1), range(p)):
        shift = times(sign, (-theta, 1))
        total = (2, 1)
        target = add(total, shift, q)
        seen = Counter()
        for marks in assignments(range(occupied), p):
            for x, y in product(states, repeat=2):
                last = add(total, times(-1, add(x, y, q)), q)
                shares = (x, y, last)
                for slot, mark in enumerate(marks):
                    if mark != -1:
                        continue
                    others = list(marks)
                    others[slot] = occupied
                    new = list(shares)
                    new[slot] = add(new[slot], shift, q)
                    assert add(add(new[0], new[1], q), new[2], q) == target
                    seen[tuple(others), tuple(new)] += 1
                    index = others.index(occupied)
                    others[index] = -1
                    new[index] = add(new[index], times(-1, shift), q)
                    assert tuple(others) == marks and tuple(new) == shares
                    changes += 1
        assert len(seen) == perm(p, occupied + 1) * len(states) ** (p - 1)
        assert set(seen.values()) == {1}
    return {"insertion_deletion_pairs": changes}


if __name__ == "__main__":
    print(json.dumps({"table": check_table(), "slots": check_shares()}, indent=2))
