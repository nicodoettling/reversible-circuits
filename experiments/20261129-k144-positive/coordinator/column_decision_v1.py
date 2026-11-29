"""Deterministic literal K144 membership. All bit indices are least-significant first."""

from collections import defaultdict, deque
from itertools import product
from pathlib import Path
import sys

# Use the archive-bound M1 point evaluator and its published symbol order.
MODEL_DIR = (Path(__file__).resolve().parents[3] / "research-campaigns" /
             "k144-positive-20261129/intake/previous/experiment/r1-model")
sys.path.insert(0, str(MODEL_DIR))
from k144_v1 import SYMBOLS, eval_word


class Formula:
    """Variables have a column, including auxiliaries. +1 and -1 are constants."""

    def __init__(self):
        self.columns = [-1, -1]
        self.clauses = []

    def var(self, column):
        self.columns.append(column)
        return len(self.columns) - 1

    def require(self, *literals):
        terms = frozenset(value for value in literals if value != -1)
        if 1 not in terms and all(-value not in terms for value in terms):
            self.clauses.append(terms)

    def equal(self, a, b):
        self.require(-a, b)
        self.require(a, -b)

    def xor(self, col, a, b):
        z = self.var(col)
        self.require(-a, -b, -z)
        self.require(-a, b, z)
        self.require(a, -b, z)
        self.require(a, b, -z)
        return z

    def both(self, col, a, b):
        z = self.var(col)
        self.require(-a, -b, z)
        self.require(a, -z)
        self.require(b, -z)
        return z

    def majority(self, col, a, b, c):
        z = self.var(col)
        for x, y in ((a, b), (a, c), (b, c)):
            self.require(-x, -y, z)
            self.require(x, y, -z)
        return z


def add_mod(f, s, left, right):
    """Fixed-width ordinary addition with the final carry discarded."""
    carry = -1
    output = []
    for n, (a, b) in enumerate(zip(left, right)):
        col = n % s
        output.append(f.xor(col, f.xor(col, a, b), carry))
        carry = f.majority(col, a, b, carry)
    return output


def rank_bits(f, s, others):
    """Five Horner stages in Z/(2^(15s)); shift by 3s preserves column."""
    width = 15 * s
    rank = [-1] * width
    for field in others:
        shifted = [-1] * (3 * s) + rank[:width - 3 * s]
        complement = [-bit for bit in rank]
        partial = add_mod(f, s, shifted, complement)
        rank = add_mod(f, s, partial, field + [-1] * (width - len(field)))
    return rank


def coefficient_bits(f, s, coefficient, source, fields, axis):
    if coefficient == "I":
        return list(source)
    if coefficient == "A":
        return [-1, source[0]] + [-1] * (s - 2)
    if coefficient == "B":
        return source[1:] + source[:1]
    rank = rank_bits(f, s, [field for h, field in enumerate(fields) if h != axis])
    change = [-1] * s
    for row in range(15):
        parity = -1
        for col in range(s):
            term = f.both(col, rank[row * s + col], source[col])
            parity = f.xor(col, parity, term)
        change[row] = parity
    return change


def any_bits(f, s, bits):
    """Sequential OR avoids a wide input-validity or moved-point clause."""
    state = -1
    for n, bit in enumerate(bits):
        state = -f.both(n % s, -state, -bit)
    return state


def trajectory(s, word, point=None):
    """Build the moved-valid-input formula, optionally for a prescribed point."""
    if s < 15 or any(type(letter) is not int or not 0 <= letter < 144 for letter in word):
        raise ValueError("outside the fixed K144 model")
    if point is not None and (len(point) != 6 or
                              any(not 0 <= v < 1 << (3 * s) for v in point)):
        raise ValueError("outside the packed point encoding")
    f = Formula()
    start = [[f.var(n % s) for n in range(3 * s)] for _ in range(6)]
    fields = start
    for h, field in enumerate(start):
        f.require(any_bits(f, s, field))
        if point is not None:
            for n, bit in enumerate(field):
                f.require(bit if (point[h] >> n) & 1 else -bit)
    for letter in reversed(word):
        h, i, j, c = SYMBOLS[letter]
        source = fields[h][j * s:(j + 1) * s]
        change = coefficient_bits(f, s, c, source, fields, h)
        # Only the written block changes. Reused, untouched wires retain their column.
        updated = list(fields[h])
        for col, delta in enumerate(change):
            n = i * s + col
            updated[n] = f.xor(col, fields[h][n], delta)
        fields = list(fields)
        fields[h] = updated
    different = []
    for initial, final in zip(start, fields):
        for n, (a, b) in enumerate(zip(initial, final)):
            different.append(f.xor(n % s, a, b))
    f.require(any_bits(f, s, different))
    return f


def propagate(clauses):
    """Unit propagation. None denotes a derived empty clause."""
    clauses = list(clauses)
    by_lit = defaultdict(list)
    units = deque()
    for index, clause in enumerate(clauses):
        if not clause:
            return None
        for lit in clause:
            by_lit[lit].append(index)
        if len(clause) == 1:
            units.append(next(iter(clause)))
    assigned = set()
    while units:
        lit = units.popleft()
        if -lit in assigned:
            return None
        if lit in assigned:
            continue
        assigned.add(lit)
        for index in by_lit[lit]:
            clauses[index] = None
        for index in by_lit[-lit]:
            clause = clauses[index]
            if clause is None:
                continue
            reduced = clause - {-lit}
            if not reduced:
                return None
            clauses[index] = reduced
            if len(reduced) == 1:
                units.append(next(iter(reduced)))
    return [clause for clause in clauses if clause is not None]


def satisfiable(f):
    """Column-ordered Davis–Putnam elimination with duplicate resolvents removed."""
    clauses = propagate(f.clauses)
    if clauses is None:
        return False
    order = sorted(range(2, len(f.columns)), key=lambda v: (f.columns[v], v))
    position = {v: i for i, v in enumerate(order)}
    buckets = defaultdict(set)

    def insert(clause):
        index = min(position[abs(lit)] for lit in clause)
        buckets[index].add(clause)

    for clause in clauses:
        insert(clause)
    for index, var in enumerate(order):
        positive, negative = [], []
        for clause in buckets.pop(index, ()):
            if var in clause:
                positive.append(clause - {var})
            else:
                negative.append(clause - {-var})
        for a in positive:
            for b in negative:
                if any(-v in b for v in a):
                    continue
                rest = a | b
                if not rest:
                    return False
                insert(rest)
    return True


def commutes(first, second):
    h, i, j, c = SYMBOLS[first]
    p, k, l, d = SYMBOLS[second]
    if h != p:
        return c != "G" and d != "G"
    return (j != k and l != i) or c == d == "A"


def cancel(word):
    """Delete a matching involution across only certified commutations."""
    kept = []
    for letter in word:
        for index in range(len(kept) - 1, -1, -1):
            other = kept[index]
            if other == letter:
                del kept[index]
                break
            if not commutes(other, letter):
                kept.append(letter)
                break
        else:
            kept.append(letter)
    return tuple(kept)


def identity(s, word):
    word = tuple(word)
    if type(s) is not int or s < 15 or any(type(a) is not int or not 0 <= a < 144 for a in word):
        raise ValueError("outside the fixed K144 model")
    reduced = cancel(word)
    if not reduced:
        return True
    if len(reduced) == 1:
        return False
    # Irrefutable inequality witnesses. The test set need not separate all words.
    side = (1 << (3 * s)) - 1
    import hashlib
    letters = tuple(SYMBOLS[a] for a in reduced)
    for probe in range(24):
        point = []
        for h in range(6):
            seed = f"K144-model-v1/probe/{s}/{probe}/{h}".encode("ascii")
            raw = hashlib.shake_256(seed).digest((3 * s + 7) // 8)
            point.append(1 + int.from_bytes(raw, "big") % side)
        point = tuple(point)
        if eval_word(s, letters, point) != point:
            return False
    if all(letter[3] != "G" for letter in letters):
        # Each coordinate is linear and independent. Basis inputs determine its map.
        for h in {letter[0] for letter in letters}:
            axis_letters = tuple(letter for letter in letters if letter[0] == h)
            for n in range(3 * s):
                p = tuple((1 << n) if k == h else 1 for k in range(6))
                if eval_word(s, axis_letters, p) != p:
                    return False
        return True
    return not satisfiable(trajectory(s, reduced))
