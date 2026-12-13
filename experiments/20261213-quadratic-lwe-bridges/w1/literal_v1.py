"""Independent literal data-permutation reference at k=a=1 and q=2,4."""

from collections import Counter
from itertools import product


def data_image(i, c, u, z, v, q):
    if i == 0:
        u += c
    elif i == 1:
        u -= c
    elif i == 2:
        v += c*z
    elif i == 3:
        z += c
    elif i == 4:
        v -= c*z
    elif i == 5:
        z -= c
    elif i == 6:
        v -= c
    else:
        raise ValueError("outside the seven-tag fixture")
    return u % q, z % q, v % q


def clock_image(indices, t):
    for i in reversed(indices):
        t = ((t[-1] + i) % 7, (t[0] - i - 1) % 7) + t[1:-1]
    return t


def composition(left, right):
    return tuple(left[value] for value in right)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


class Data:
    """Index each literal permutation of the q^3 data points by a small int."""

    def __init__(self, q):
        if q not in (2, 4):
            raise ValueError("use q=2 or 4")
        self.q = q
        self.points = tuple(product(range(q), repeat=3))
        self.pts = {t: j for j, t in enumerate(self.points)}
        self.identity = tuple(range(q**3))
        self.gates = [[tuple(self.pts[data_image(i, c, *t, q)] for t in self.points)
                       for c in range(q)] for i in range(7)]
        elements = [self.identity]
        lookup = {self.identity: 0}
        self.step = []
        for element in elements:
            row = []
            for choices in self.gates:
                entries = []
                for letter in choices:
                    image = composition(element, letter)
                    if image not in lookup:
                        lookup[image] = len(elements)
                        elements.append(image)
                    entries.append(lookup[image])
                row.append(tuple(entries))
            self.step.append(tuple(row))
        self.elements = tuple(elements)
        self.lookup = lookup
        self.inv = [lookup[inverse(element)] for element in elements]
        assert len(elements) == q**4
        assert all(self.inv[self.inv[i]] == i for i in range(len(elements)))

    def evaluate(self, word):
        state = 0
        for i, c in word:
            state = self.step[state][i][c]
        return state

    def fibers(self, indices):
        counts = Counter({0: 1})
        for i in indices:
            new = Counter()
            for state, count in counts.items():
                for parent in self.step[state][i]:
                    new[parent] += count
            counts = new
        return counts

    def cuts(self, indices):
        for h in range(len(indices) + 1):
            left = self.fibers(indices[:h])
            right = self.fibers(indices[h:])
            yield {u: n*right[self.inv[u]] for u, n in left.items() if right[self.inv[u]]}

    def returns(self, indices):
        for coeffs in product(range(self.q), repeat=len(indices)):
            word = tuple(zip(indices, coeffs, strict=True))
            if self.evaluate(word) == 0:
                yield word
