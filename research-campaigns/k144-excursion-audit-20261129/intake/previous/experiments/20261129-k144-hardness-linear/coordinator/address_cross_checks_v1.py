"""Separate direct controls for odd-address rank tables and crossed native bits."""
from itertools import product
import json
import platform
import random

import address_syndrome_v1 as route
import address_tree_v1 as tree
import crossed_prefix_v1 as cross
from clock_checks_v1 import eval_half
from moving_tree_checks_v1 import brute_row


def fibers():
    rows = []
    for depth, budget in [(1,1),(1,3),(2,2),(2,4),(3,4)]:
        target = [set() for _ in range(1 << depth)]
        for mask, word in brute_row(depth, budget):
            if mask and mask.bit_count() == 1:
                target[mask.bit_length() - 1].add(word)
        table = route.PrescribedLeaf(depth, budget)
        for a, words in enumerate(target):
            assert set(table.unrank_at(i, a) for i in range(table.count)) == words
            assert all(route.read_address(w, depth, budget) == a for w in words)
        rows.append([depth, budget, table.count, len(target)])
    return rows


def crossed():
    s = 15
    dv = []
    for n in (1,2,3):
        bits = list(product((0,1), repeat=n))
        valid = 0
        for x, y, xx, yy in product(bits, repeat=4):
            w = cross.prefix(x,y,xx,yy)
            assert len(w) == 20 * n
            # Both source bits are 1. Any mismatched vector is then read in full
            # from the associated axis; valid inputs do not reset either vector.
            point = (1,1,1,1,1,1)
            allowed = eval_half(s, w, point) == point
            assert allowed == (x == xx and y == yy)
            valid += int(allowed)
        dv.append([n,len(bits)**4,valid])
    return dv


def payloads():
    out = []
    for s in (15,36,48):
        k,d,left,right,rem = route.parameters(s)
        for seed in (18107, 93011, 509280):
            rng = random.Random(seed)
            h = tuple(rng.getrandbits(2*d) for _ in range(d))
            y = rng.getrandbits(d)
            w = route.lift(s,h,y,rng.getrandbits)
            assert len(w) == 36 * s
            addr = route.read_address(w,k,left)
            assert addr == route.read_address(w[104*left:],k,right)
            assert addr & ((1 << (2*d*d+d))-1) == sum(row << (2*d*i) for i,row in enumerate(h)) + (y << (2*d*d))
            point = tree.bank.point(s,k,addr)
            assert eval_half(s,w[:104*left],point) != point
            assert eval_half(s,w,point) == point
            out.append([s,k,d,addr,seed])
    return out


if __name__ == "__main__":
    print(json.dumps({"python":platform.python_version(),"rank_fibers":fibers(),
                      "crossed_words":crossed(),"actual_payloads":payloads()},indent=2))
