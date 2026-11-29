"""Exact ranks of fixed-cost K144 walks on implicit binary address trees."""
from itertools import product
from math import comb
from pathlib import Path
from secrets import randbits
import sys

from clock_fiber_v1 import weighted_rank

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "r2-distributional-construction"))
import carry_bank_v1 as bank


def fixed_weight(length, ones, rank):
    result = []
    for i in reversed(range(length)):
        count = comb(i, ones) if ones <= i else 0
        if rank < count:
            result.append(0)
        else:
            result.append(1)
            rank -= count
            ones -= 1
    if rank or ones:
        raise ArithmeticError("invalid fixed-weight rank")
    return result


def allocations(height, entries, edges):
    if not entries:
        if not edges:
            yield (0, 0, 0, 0, 1)
        return
    for a in range(edges + 1):
        for b in range(edges - a + 1):
            remaining = edges - a - b
            if height == 1 and remaining:
                continue
            count = comb(a + b, a) * comb(a + b + entries - 1, entries - 1)
            for left in range(remaining + 1):
                right = remaining - left
                if (left and not a) or (right and not b):
                    continue
                yield a, b, left, right, count


def splits(key):
    h, visits, budgets = key
    parts = [allocations(h, p, e) for p, e in zip(visits, budgets)]
    for rows in product(*parts):
        a, b, left, right, ways = zip(*rows)
        yield (h - 1, a, left), (h - 1, b, right), ways


def leaf_weight(visits, edges):
    if any(edges):
        return 0
    n = sum(visits)
    return 1 if n == 0 else 1 << (n - 1)


class AddressRanks:
    """A fixed number of rows, with even total charge at every leaf."""

    def __init__(self, depth, budgets):
        if depth < 1 or not budgets or min(budgets) < 0:
            raise ValueError("nonempty row list and positive tree depth required")
        self.root = depth, (1,) * len(budgets), tuple(budgets)
        frontier = [{self.root}]
        for _ in range(depth):
            children = set()
            for key in frontier[-1]:
                for left, right, _ in splits(key):
                    children.add(left)
                    children.add(right)
            frontier.append(children)
        self.mass = {}
        for key in frontier.pop():
            self.mass[key] = leaf_weight(key[1], key[2])
        for level in reversed(frontier):
            for key in level:
                n = 0
                for left, right, ways in splits(key):
                    count = self.mass[left] * self.mass[right]
                    for factor in ways:
                        count *= factor
                    n += count
                self.mass[key] = n
        self.count = self.mass[self.root]

    def unrank_trees(self, rank):
        if not 0 <= rank < self.count:
            raise ValueError("rank outside accepted histories")
        roots = [[[]] for _ in self.root[1]]
        pending = [(self.root, rank, roots)]
        while pending:
            key, index, slots = pending.pop()
            if not key[0]:
                visits = [slot for row in slots for slot in row]
                parity = 0
                for i, slot in enumerate(visits):
                    if i + 1 < len(visits):
                        bit = index & 1
                        index >>= 1
                        parity ^= bit
                    else:
                        bit = parity
                    slot.append(bit)
                if index:
                    raise ArithmeticError("residual leaf bits")
                continue
            for left, right, ways in splits(key):
                size = self.mass[left] * self.mass[right]
                for factor in ways:
                    size *= factor
                if index < size:
                    break
                index -= size
            else:
                raise ArithmeticError("invalid address-tree split")
            index, right_rank = divmod(index, self.mass[right])
            index, left_rank = divmod(index, self.mass[left])
            children = [[], []]
            for i, row in enumerate(slots):
                index, schedule = divmod(index, ways[i])
                a, b = left[1][i], right[1][i]
                labels_count = comb(a + b, b)
                bars, label_rank = divmod(schedule, labels_count)
                types = iter(fixed_weight(a + b, b, label_rank))
                runs = fixed_weight(a + b + len(row) - 1, len(row) - 1, bars) if row else []
                dest = 0
                branch_rows = [[], []]
                for stop in runs:
                    if stop:
                        dest += 1
                    else:
                        t = next(types)
                        slot = []
                        row[dest].append((t, slot))
                        branch_rows[t].append(slot)
                for t in range(2):
                    children[t].append(branch_rows[t])
            if index:
                raise ArithmeticError("residual split rank")
            if any(right[1]):
                pending.append((right, right_rank, children[1]))
            if any(left[1]):
                pending.append((left, left_rank, children[0]))
        return [row[0] for row in roots]


ACTIVE = bank.carry.base_word()
QUIET = (0,) * len(ACTIVE)


def native_row(height, root):
    """Use exactly 104 physical letters for every complete down/up traversal."""
    out = []
    todo = [(height, root)]
    while todo:
        h, item = todo.pop()
        if h < 0:
            out.extend(item)
            continue
        for b, child in reversed(item):
            edge = bank.EDGES[b]
            pad = (0,) * (6 - len(edge))
            down = (140 + b,) * 2 + edge[::-1] + pad
            up = (142 + b,) * 2 + edge + pad
            switch = ACTIVE if h == 1 and child[0] else QUIET
            todo.append((-1, up))
            if h > 1:
                todo.append((h - 1, child))
            todo.append((-1, down + switch))
    return tuple(out)


def sample(s, rows=2, bits=randbits):
    if s < 15 or rows not in (1, 2):
        raise ValueError("unsupported M1 parameter or row count")
    total, rem = divmod(36 * s, 104)
    budgets = (total,) if rows == 1 else (total // 2, total - total // 2)
    depth = max(1, min(budgets) // 2)
    ranks = AddressRanks(depth, budgets)
    trees = ranks.unrank_trees(weighted_rank(ranks.count, 18 * s, bits))
    row_words = [native_row(depth, tree) for tree in trees]
    return sum(row_words, ()) + (0,) * rem
