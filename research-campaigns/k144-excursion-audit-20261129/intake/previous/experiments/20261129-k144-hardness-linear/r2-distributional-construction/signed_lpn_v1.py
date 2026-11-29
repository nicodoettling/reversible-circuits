"""Signed LPN word map. Generic finite Hecke table and exact pair ranks."""
from secrets import randbits

from temporal_v1 import Hecke
import cosets_v2 as c


def one_rank(n, bits=randbits):
    if n <= 0:
        raise ValueError("empty rank range")
    r = bits((n - 1).bit_length())
    return r if r < n else None


def literal_rank(rank, n, alphabet):
    d = len(alphabet)
    word = []
    for _ in range(n):
        rank, digit = divmod(rank, d)
        word.append(alphabet[digit])
    if rank:
        raise ValueError("word rank too large")
    return tuple(word)


class CollisionPairs:
    def __init__(self, table, n):
        self.tab, self.n = table, n
        self.size = len(table.reps)
        steps = {}
        for j in range(self.size):
            for k in range(self.size):
                choices = []
                for token in table.by_token:
                    for a, end_a in table.by_token[token][j]:
                        for b, end_b in table.by_token[token][k]:
                            choices.append((a, b, end_a, end_b))
                steps[j, k] = choices
        self.steps = steps
        counts = [{(j,k): int(j == k) for j,k in steps}]
        for _ in range(n):
            last = counts[-1]
            counts.append({key:sum(last[u,v] for a,b,u,v in choices)
                           for key,choices in steps.items()})
        self.counts = counts
        self.total = counts[n][0,0]

    def word(self, rank):
        if not 0 <= rank < self.total:
            raise ValueError("pair rank out of bounds")
        x,y = [],[]
        j,k = 0,0
        for i in range(self.n):
            for a,b,u,v in self.steps[j,k]:
                count = self.counts[self.n-i-1][u,v]
                if rank < count:
                    x.append(a)
                    y.append(b)
                    j,k = u,v
                    break
                rank -= count
            else:
                raise RuntimeError("pair unranking failed")
        return tuple(x + y[::-1])


class DualSection:
    """A is presented by columns on D bits. Build a right inverse of A^T."""
    def __init__(self, columns, dimension):
        self.columns = tuple(columns)
        self.dimension = dimension
        self.pivots = {}
        if any(c < 0 or c >= 1 << dimension for c in columns):
            raise ValueError("column outside binary ambient space")
        for i in range(dimension):
            image,preimage = self.project(1<<i),1<<i
            while image:
                j = image.bit_length()-1
                if j not in self.pivots:
                    self.pivots[j] = image,preimage
                    break
                old,lift = self.pivots[j]
                image ^= old
                preimage ^= lift
        if len(self.pivots) != len(columns):
            raise ValueError("columns must be independent")

    def project(self, y):
        return sum(((y & col).bit_count() % 2) << j for j,col in enumerate(self.columns))

    def lift(self, image):
        result = 0
        while image:
            row,lift = self.pivots[image.bit_length()-1]
            result ^= lift
            image ^= row
        return result

    def random_kernel(self, bits):
        z = bits(self.dimension)
        return z ^ self.lift(self.project(z))


def fingerprint(s, word, probes):
    signature = 0
    for p in probes:
        for field in c.apply_point(s, word, p):
            signature = signature << (3*s) | field
    return signature


def signed_bit(table, pairs, probes, columns, dimension, challenge, test, bits=randbits):
    n,alphabet = pairs.n,table.alphabet
    if len(columns) != 18*table.s*len(probes):
        raise ValueError("one binary column is needed for each fingerprint bit")
    dual = DualSection(columns,dimension)
    rx = one_rank(len(alphabet)**n,bits)
    ry = one_rank(len(alphabet)**n,bits)
    rc = one_rank(pairs.total,bits)
    if None in (rx,ry,rc):
        return bits(1)
    x,y = (literal_rank(r,n,alphabet) for r in (rx,ry))
    g = fingerprint(table.s,x,probes) ^ fingerprint(table.s,y,probes)
    v = dual.lift(g)
    if table.encode(x) != table.encode(y):
        # For a single signed query the required nonzero input of a uniform
        # linear B is a uniform kernel element; the unused columns integrate out.
        v ^= dual.random_kernel(bits)
    sign = -1 if (v & challenge).bit_count()%2 else 1
    value = sign * (int(test(x+y[::-1])) - int(test(pairs.word(rc))))
    return bits(1) if value == 0 else int(value > 0)


def sample(s, bits=randbits):
    if s < 15:
        raise ValueError("s must be at least 15")
    table = Hecke(s)
    pairs = CollisionPairs(table,18*s)
    rank = c.literal.choice(pairs.total,18*s,bits)
    return pairs.word(rank)
