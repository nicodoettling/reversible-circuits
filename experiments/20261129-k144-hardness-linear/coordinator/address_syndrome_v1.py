"""Embed a full decisional syndrome challenge in a physical common endpoint."""
from math import comb, isqrt
from secrets import randbits

import address_tree_v1 as tree
from clock_fiber_v1 import weight_word, weighted_rank


class PrescribedLeaf:
    """Uniform ranks for a single row with just the leftmost leaf odd."""
    def __init__(self, depth, edges):
        self.all = tree.AddressRanks(depth, (edges,))
        self.hit = {}
        for key in sorted(self.all.mass):
            h, visits, _ = key
            if h == 0:
                self.hit[key] = self.all.mass[key] if visits[0] else 0
            else:
                self.hit[key] = sum(self.hit[left] * self.all.mass[right] * ways[0]
                                    for left, right, ways in tree.splits(key))
        self.count = self.hit[self.all.root]

    def unrank_at(self, rank, address):
        k = self.all.root[0]
        if not 0 <= rank < self.count or not 0 <= address < (1 << k):
            raise ValueError("rank or target address out of range")
        root = []
        pending = [(self.all.root, True, rank, [root])]
        while pending:
            key, target, ix, slots = pending.pop()
            h = key[0]
            if h == 0:
                parity = int(target)
                for i, slot in enumerate(slots):
                    if i + 1 == len(slots):
                        slot.append(parity)
                    else:
                        b = ix & 1
                        ix >>= 1
                        parity ^= b
                        slot.append(b)
                if ix:
                    raise ArithmeticError("unused leaf rank")
                continue
            left_mass = self.hit if target else self.all.mass
            for left, right, ways in tree.splits(key):
                size = left_mass[left] * self.all.mass[right] * ways[0]
                if ix < size:
                    break
                ix -= size
            else:
                raise ArithmeticError("no admissible split")
            ix, right_rank = divmod(ix, self.all.mass[right])
            schedule, left_rank = divmod(ix, left_mass[left])
            a, b = left[1][0], right[1][0]
            bars, types = divmod(schedule, comb(a + b, b))
            labels = iter(tree.fixed_weight(a + b, b, types))
            runs = tree.fixed_weight(a + b + len(slots) - 1, len(slots) - 1, bars)
            dest = 0
            children = [[], []]
            shift = (address >> (k - h)) & 1
            for stop in runs:
                if stop:
                    dest += 1
                else:
                    label = next(labels)
                    child = []
                    slots[dest].append((label ^ shift, child))
                    children[label].append(child)
            if b:
                pending.append((right, False, right_rank, children[1]))
            if a:
                pending.append((left, target, left_rank, children[0]))
        return tree.native_row(k, root)


def parameters(s):
    if type(s) is not int or s < 15:
        raise ValueError("M1 starts at s=15")
    total, rem = divmod(36 * s, 104)
    e0, e1 = total // 2, total - total // 2
    k = max(1, e0 // 2)
    d = (isqrt(1 + 8 * k) - 1) // 4
    return k, d, e0, e1, rem


def lift(s, matrix, syndrome, bits=randbits):
    k, d, e0, e1, rem = parameters(s)
    n = 2 * d
    if len(matrix) != d or not 0 <= syndrome < (1 << d):
        raise ValueError("invalid challenge dimensions")
    if any(not 0 <= row < (1 << n) for row in matrix):
        raise ValueError("invalid binary row")
    address = sum(row << (i * n) for i, row in enumerate(matrix))
    address |= syndrome << (n * d)
    used = n * d + d
    address |= bits(k - used) << used
    tables = [PrescribedLeaf(k, e) for e in (e0, e1)]
    rows = [table.unrank_at(weighted_rank(table.count, 18 * s, bits), address)
            for table in tables]
    return rows[0] + rows[1] + (0,) * rem


def sample(s, planted=True, bits=randbits):
    _, d, _, _, _ = parameters(s)
    n = 2 * d
    matrix = tuple(bits(n) for _ in range(d))
    if planted:
        weight = n // 16
        error = weight_word(n, weight, weighted_rank(comb(n, weight), 18 * s, bits))
        syndrome = sum(((row & error).bit_count() % 2) << i for i, row in enumerate(matrix))
    else:
        syndrome = bits(d)
    return lift(s, matrix, syndrome, bits)


def read_address(word, k, down_steps):
    stack = []
    charge = set()
    i = 0
    for _ in range(2 * down_steps):
        tag = word[i]
        if tag in (140, 141):
            stack.append(tag - 140)
            if len(stack) == k and word[i + 8:i + 96] == tree.ACTIVE:
                at = sum(bit << j for j, bit in enumerate(stack))
                charge.symmetric_difference_update((at,))
            i += 96
        elif tag in (142, 143) and stack and stack.pop() == tag - 142:
            i += 8
        else:
            raise ValueError("not a marked address-tree path")
    if stack or len(charge) != 1:
        raise ValueError("expected one odd common address")
    return next(iter(charge))
