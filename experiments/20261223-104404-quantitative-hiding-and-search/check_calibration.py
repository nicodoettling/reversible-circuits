"""Exact finite checks of the simulator's two replies. No cryptographic test."""
from itertools import product, permutations, combinations
from collections import Counter
import json

from check_links import inverse, compose, val

def run():
    keys = list(permutations(range(3)))
    count = 0
    for i, j in combinations(range(3), 2):
        t = list(range(3))
        t[i], t[j] = t[j], t[i]
        t = tuple(t)
        for k, left, right, f, g in product(keys, repeat=5):
            for dt in (keys[0], t):
                patched = compose(dt, k)
                fb, gb = compose(f, dt), compose(dt, g)
                assert val((inverse(left), fb, k), 3) == val((inverse(left), f, patched), 3)
                assert val((inverse(k), gb, right), 3) == val((inverse(patched), g, right), 3)
                count += 1
    print(json.dumps(dict(check="Both source identities in S3", comparisons=count), sort_keys=True))
    for bits in range(1, 5):
        a = range(2**bits)
        fresh = Counter(product(a, repeat=2))
        for x, y in fresh:
            law = Counter((x ^ u, y ^ v) for u, v in fresh)
            assert law == fresh
        assert {k for k in fresh if k[0] == k[1]} == {(u, u) for u in a}
        print(json.dumps(dict(check="Independent offsets for all fixed leaf values",
                              tape_bits=bits, comparisons=len(fresh),
                              shared_offset_support_constant_tree=len(a)), sort_keys=True))

if __name__ == "__main__":
    run()
