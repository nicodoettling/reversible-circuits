"""Literal one-bit native selectors for an expanding binary incidence code."""
from dataclasses import dataclass
from math import isqrt
from secrets import randbits

import clock_fiber_v1 as gate


@dataclass(frozen=True)
class Grid:
    writer: int
    reader: int
    target: int

    @property
    def sentinel(self):
        return 3 - self.target

    def mixed_control(self):
        projector = ("B", "A")
        test = gate.coefficient(self.writer, 0, self.sentinel,
                                ((projector, "G"), projector))
        remote = (gate.INDEX[self.reader, 0, 1, "I"],)
        return gate.commutator(test, remote)

    def drives(self):
        upper = gate.coefficient(self.writer, self.target, self.sentinel, ("B","B"))
        row = upper + (gate.INDEX[self.writer, self.sentinel, self.target, "I"],)
        col = (gate.INDEX[self.reader, 1, 2, "B"], gate.INDEX[self.reader, 2, 1, "I"])
        return row, col

    def selector(self):
        return gate.INDEX[self.writer, self.target, 0, "A"]


GRIDS = (Grid(0, 2, 1), Grid(1, 3, 2))


def edge_order(r):
    if r < 1:
        raise ValueError("positive side required")
    visited = set()
    for typ in range(5):
        for x in range(r):
            for y in range(r):
                dest = ((x,y), (x,x+y), (x,x+y+1), (x+y,y), (x+y+1,y))[typ]
                edge = x, y, dest[0] % r, dest[1] % r
                if edge not in visited:
                    visited.add(edge)
                    yield edge


def moves(drives, src, dest):
    for drive, p, q in zip(drives, src, dest):
        step = drive if p <= q else drive[::-1]
        for _ in range(abs(q-p)):
            yield from step


class GridTemplate:
    def __init__(self, r):
        self.r = r
        self.edges = list(edge_order(r))
        self.selector = []
        self.columns = []
        base = []
        drives = sum((g.drives() for g in GRIDS), ())
        guard = sum((g.mixed_control() for g in GRIDS), ())
        last = (0,0,0,0)
        off = GRIDS[0].selector()
        self.on = GRIDS[1].selector()
        if (off,self.on) != (9,41) or len(guard) != 116:
            raise ArithmeticError("unexpected M1 marks")
        for head in self.edges:
            base.extend(moves(drives, last, head))
            last = head
            base.extend(guard)
            self.selector.append(len(base))
            base.extend((off,off))
            base.extend(guard[::-1])
            x,y,u,v = head
            self.columns.append((1 << (x*r+y)) | (1 << (r*r+u*r+v)))
        base.extend(moves(drives, last, (0,0,0,0)))
        self.base = tuple(base)
        self.pivots = {}
        self.kernel = []
        for i, vec in enumerate(self.columns):
            word = 1 << i
            while vec:
                p = vec.bit_length()-1
                if p not in self.pivots:
                    self.pivots[p] = vec,word
                    break
                row,mask = self.pivots[p]
                vec ^= row
                word ^= mask
            if not vec:
                self.kernel.append(word)

    def encode(self, mask):
        if not 0 <= mask < 1 << len(self.edges):
            raise ValueError("outside edge assignments")
        word = list(self.base)
        for i, pos in enumerate(self.selector):
            if mask >> i & 1:
                word[pos] = self.on
        return tuple(word)

    def syndrome(self, mask):
        y = 0
        for i, col in enumerate(self.columns):
            if mask >> i & 1:
                y ^= col
        return y

    def lift(self, syndrome, free):
        if not 0 <= free < 1 << len(self.kernel) or syndrome < 0:
            raise ValueError("invalid lift coordinates")
        word = 0
        while syndrome:
            p = syndrome.bit_length()-1
            if p not in self.pivots:
                raise ValueError("unattainable incidence syndrome")
            row,mask = self.pivots[p]
            syndrome ^= row
            word ^= mask
        for i, mask in enumerate(self.kernel):
            if free >> i & 1:
                word ^= mask
        return word

    def image(self, coefficients):
        if not 0 <= coefficients < 1 << len(self.pivots):
            raise ValueError("image rank out of range")
        y = 0
        for i, p in enumerate(sorted(self.pivots)):
            if coefficients >> i & 1:
                y ^= self.pivots[p][0]
        return y


def sample(s, bits=randbits):
    """Uniform on the full kernel assignment for the declared fixed template."""
    if s < 15:
        raise ValueError("M1 starts at s=15")
    r = max(1,isqrt(36*s//2000))
    table = GridTemplate(r)
    if s <= 4*r+3 or len(table.base) > 36*s or len(table.base) % 2:
        raise ArithmeticError("template exceeds its certified radius/budget")
    word = table.encode(table.lift(0,bits(len(table.kernel))))
    return word + (0,)*(36*s-len(word))
