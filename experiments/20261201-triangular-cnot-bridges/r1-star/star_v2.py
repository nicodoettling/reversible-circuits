"""Labeled star bridges. Gate codes 0..d-1 are X, d..2d-1 are Y."""

from secrets import randbits


def moved(hist, pair, toggle):
    """Pair code 2*a+b. toggle is 2 for X or 1 for Y."""
    neighbor = list(hist)
    neighbor[pair] -= 1
    neighbor[pair ^ toggle] += 1
    return tuple(neighbor)


def orbit_index(d, hist, central):
    base = d + 1
    return 2 * ((hist[1] * base + hist[2]) * base + hist[3]) + central


def precision_from_fractional_bits(bits):
    """For promised 0<bits<1 given by digits after the binary point."""
    for position, digit in enumerate(bits, 1):
        if digit == "1":
            return position
        if digit != "0":
            raise ValueError("invalid binary digit")
    raise ValueError("epsilon must be positive")


class StarBridge:
    def __init__(self, d, length):
        if type(d) is not int or type(length) is not int or min(d, length) < 0:
            raise ValueError("d and length must be nonnegative integers")
        self.d = d
        self.length = length
        self.initial_hist = (d, 0, 0, 0)
        size = 2 * (d + 1)**3
        first = [0] * size
        first[orbit_index(d, self.initial_hist, 0)] = 1
        self.layers = [first]
        edges = [[] for _ in range(size)]
        for n01 in range(d + 1):
            for n10 in range(d - n01 + 1):
                for n11 in range(d - n01 - n10 + 1):
                    hist = (d - n01 - n10 - n11, n01, n10, n11)
                    for central in range(2):
                        outgoing = edges[orbit_index(d, hist, central)]
                        for pair, multiplicity in enumerate(hist):
                            if multiplicity:
                                x_index = orbit_index(d, moved(hist, pair, 2),
                                                      central ^ (pair & 1))
                                y_index = orbit_index(d, moved(hist, pair, 1), central)
                                outgoing.extend(((x_index, multiplicity), (y_index, multiplicity)))
        for _ in range(length):
            prev = self.layers[-1]
            self.layers.append([sum(mult * prev[index] for index, mult in moves)
                                for moves in edges])

    @property
    def total(self):
        return self.layers[self.length][0]

    def unrank(self, rank):
        if not 0 <= rank < self.total:
            raise ValueError("rank outside the identity-word fiber")
        hist = self.initial_hist
        central = 0
        pairs = [0] * self.d
        word = []
        for remaining in range(self.length - 1, -1, -1):
            layer = self.layers[remaining]
            for gate in range(2 * self.d):
                i = gate % self.d
                pair = pairs[i]
                toggle = 2 if gate < self.d else 1
                new_c = central ^ ((pair & 1) if gate < self.d else 0)
                new_h = moved(hist, pair, toggle)
                weight = layer[orbit_index(self.d, new_h, new_c)]
                if rank < weight:
                    hist, central = new_h, new_c
                    pairs[i] ^= toggle
                    word.append(gate)
                    break
                rank -= weight
            else:
                raise ArithmeticError("completion weights did not partition the rank")
        return tuple(word)

    def sample(self, *, precision=None, draw_bits=randbits):
        """Expected-time exact if precision=None, strict TV <=2^-precision otherwise.

        The draw_bits(k) interface must supply k fresh independent fair bits.
        Feasible input and positive integer precision, when supplied, are required.
        """
        if self.total == 0:
            raise ValueError("infeasible length for the given star alphabet")
        if precision is not None and (type(precision) is not int or precision < 1):
            raise ValueError("precision must be positive")
        width = (self.total - 1).bit_length()
        if width == 0:
            return self.unrank(0)
        attempts = 0
        while precision is None or attempts < precision:
            rank = draw_bits(width)
            if rank < self.total:
                return self.unrank(rank)
            if precision is not None:
                attempts += 1
        # The only nonempty feasible case has d>0, X_1 represented by 0, and even L.
        return (0,) * self.length
