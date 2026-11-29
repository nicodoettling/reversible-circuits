"""Literal K144 lifts for nonstationary balanced-switch tables on a line."""
from dataclasses import dataclass
from secrets import randbits

import lamp_strip_v1 as strip
from clock_fiber_v1 import weighted_rank


@dataclass(frozen=True)
class Move:
    target: int
    zero: tuple
    one: tuple


class MovingRanks:
    """Unrank distinct closed literal paths. For a supplied table the rank law is exact."""

    def __init__(self, layers, root=0):
        self.layers = layers
        self.root = root
        start = (root, root, root)
        states = [{start}]
        for layer in layers:
            widths = set()
            for p, moves in layer.items():
                names, destinations = set(), set()
                for move in moves:
                    if abs(move.target - p) > 1 or move.target in destinations:
                        raise ValueError("duplicate or nonlocal destination")
                    destinations.add(move.target)
                    if len(move.zero) != len(move.one) or not move.zero:
                        raise ValueError("unequal switch multiplicities")
                    for label in move.zero + move.one:
                        if label in names:
                            raise ValueError("ambiguous outgoing spelling")
                        names.add(label)
                        widths.add(len(label))
            if len(widths) > 1:
                raise ValueError("a layer must have fixed literal width")
            reachable = set()
            for p, lo, hi in states[-1]:
                for move in layer.get(p, ()):
                    q = move.target
                    reachable.add((q, min(lo, q), max(hi, q)))
            states.append(reachable)
        steps = len(layers)
        terminal = {}
        for p, lo, hi in states[-1]:
            if p == root:
                terminal[p, lo, hi] = 1 if steps == 0 else 1 << (steps - (hi - lo + 1))
        self.suffix = [None] * steps + [terminal]
        for i in reversed(range(steps)):
            current = {}
            for p, lo, hi in states[i]:
                count = 0
                for move in layers[i].get(p, ()):
                    q = move.target
                    child = (q, min(lo, q), max(hi, q))
                    count += len(move.zero) * self.suffix[i + 1].get(child, 0)
                if count:
                    current[p, lo, hi] = count
            self.suffix[i] = current
        self.count = self.suffix[0].get(start, 0)

    def unrank(self, rank):
        if not 0 <= rank < self.count:
            raise ValueError("rank outside the closed paths")
        p = lo = hi = self.root
        path = []
        last = {}
        for i, layer in enumerate(self.layers):
            for move in layer.get(p, ()):
                q = move.target
                child = (q, min(lo, q), max(hi, q))
                tail = self.suffix[i + 1].get(child, 0)
                size = len(move.zero) * tail
                if rank < size:
                    label, rank = divmod(rank, tail)
                    last[q] = i
                    path.append((move, label))
                    p, lo, hi = child
                    break
                rank -= size
            else:
                raise ArithmeticError("invalid suffix rank")
        word, parity = [], {}
        for i, (move, label) in enumerate(path):
            q = move.target
            old = parity.get(q, 0)
            if last[q] == i:
                bit = old
            else:
                bit, rank = rank % 2, rank // 2
            parity[q] = old ^ bit
            word.extend((move.one if bit else move.zero)[label])
        if rank or any(parity.values()):
            raise ArithmeticError("invalid terminal switch rank")
        return tuple(word)


def native_layers(s, gauges):
    """Explicit chart H(c) S^p F_i. The prefix/suffix products telescope."""
    if s < 15 or not gauges or gauges[0] or gauges[-1]:
        raise ValueError("invalid actual K144 environment")
    radius = s // 32
    layers = []
    cost = 0
    for left, right in zip(gauges, gauges[1:]):
        width = len(left) + 124 + len(right)
        cost += width
        layer = {}
        for p in range(radius + 1):
            moves = []
            for q in range(max(p - 1, 0), min(p + 1, radius) + 1):
                nlabels = 1 + ((p + q + sum(left) + sum(right)) % 3)
                arms = []
                for switch in (0, 1):
                    core = strip.shift_clock(q - p) + (strip.LAMP if switch else ())
                    pad = (0,) * (124 - 2 - len(core))
                    labels = tuple(left[::-1] + (a, a) + core + pad + right
                                   for a in range(nlabels))
                    arms.append(labels)
                moves.append(Move(q, *arms))
            layer[p] = moves
        layers.append(layer)
    if cost > 36 * s or (36 * s - cost) % 2:
        raise ValueError("environment exceeds the physical budget")
    return layers, (0,) * (36 * s - cost)


def sample(s, bits=randbits):
    if s < 15:
        raise ValueError("s outside the M1 parameter range")
    steps = (36 * s) // 132
    gauges = [()] + [tuple(weighted_rank(144, 18 * s, bits) for _ in range(4))
                     for _ in range(steps - 1)] + [()]
    layers, pad = native_layers(s, gauges)
    ranks = MovingRanks(layers)
    return ranks.unrank(weighted_rank(ranks.count, 18 * s, bits)) + pad
