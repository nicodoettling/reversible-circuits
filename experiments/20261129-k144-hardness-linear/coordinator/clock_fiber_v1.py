"""Independent mixed-shear encodings at a common endpoint, exactly 36s letters."""
from collections import defaultdict
from math import comb, isqrt
from secrets import randbits

from ring_sweep_v1 import INDEX


def inverse(w):
    return w[::-1]


def commutator(w, v):
    return w + v + inverse(w) + inverse(v)


def coefficient(axis, i, j, factors):
    if isinstance(factors, str):
        return (INDEX[axis, i, j, factors],)
    k = 3-i-j
    left, right = factors
    return commutator(coefficient(axis, i, k, left),
                      coefficient(axis, k, j, right))


def gadget(target):
    p = ("B", "A")
    head = coefficient(0, target, 0, ((p, "G"), p))
    return commutator(head, (INDEX[1,0,1,"I"],))


POS = (INDEX[0,1,2,"B"], INDEX[0,2,1,"I"],
       INDEX[1,1,2,"B"], INDEX[1,2,1,"I"])
NEG = inverse(POS)
LAMPS = (gadget(1), gadget(2))


def sizes(s):
    if not isinstance(s, int) or s < 15:
        raise ValueError("the fixed M1 parameter starts at s=15")
    radius = 18*s // 248
    rows = isqrt((3*radius-1)//2)
    return radius, rows, 2*rows


def weighted_rank(size, security, bits):
    if size <= 0:
        raise ValueError("empty choice")
    width = (size-1).bit_length()
    for _ in range(security):
        value = bits(width)
        if value < size:
            return value
    return 0


def clock_path(radius, rank):
    """The two excursions to each upper level are ordered by visit time."""
    if radius < 1 or not 0 <= rank < 3**(radius-1):
        raise ValueError("clock rank out of range")
    # Frames are (height, occurrence), with a negative height for the exit.
    # A root makes two level-one excursions; choices partition two children.
    splits = [0] * (radius+1)
    for h in range(1,radius):
        rank, splits[h] = divmod(rank, 3)
    stack = [(1,1), (1,0)]
    steps = []
    while stack:
        h, which = stack.pop()
        if h < 0:
            steps.append(-1)
            continue
        steps.append(1)
        stack.append((-h,which))
        if h < radius:
            lo, hi = (0,splits[h]) if which == 0 else (splits[h],2)
            for child in reversed(range(lo,hi)):
                stack.append((h+1,child))
    return tuple(steps)


def slots(path):
    position = 0
    arrivals = defaultdict(list)
    for tick, direction in enumerate(path):
        position += direction
        arrivals[position].append(tick)
    return [arrivals[i] for i in range(len(arrivals))]


def half(path, endpoint, free):
    """Translate local parity coordinates into a literal halfword."""
    toggles = [0]*len(path)
    for position, site in enumerate(slots(path)):
        parity = (endpoint >> position) & 1
        for tick in site[:-1]:
            toggles[tick] = free & 1
            parity ^= toggles[tick]
            free >>= 1
        toggles[site[-1]] = parity
    if free:
        raise ValueError("too many free bits")
    word = []
    for direction, toggle in zip(path, toggles):
        word.extend(POS if direction == 1 else NEG)
        word.extend(LAMPS[toggle])
    return tuple(word)


def decode_half(word):
    if len(word) % 62:
        raise ValueError("partial tick")
    path, toggles = [], []
    for i in range(0, len(word), 62):
        direction = tuple(word[i:i+4])
        lamp = tuple(word[i+4:i+62])
        if direction not in (POS, NEG) or lamp not in LAMPS:
            raise ValueError("invalid framed literal")
        path.append(1 if direction == POS else -1)
        toggles.append(LAMPS.index(lamp))
    endpoint, free, bit = 0, 0, 0
    for position, site in enumerate(slots(path)):
        parity = 0
        for tick in site:
            parity ^= toggles[tick]
        endpoint |= parity << position
        for tick in site[:-1]:
            free |= toggles[tick] << bit
            bit += 1
    return tuple(path), endpoint, free


def from_challenge(s, matrix, syndrome, bits=randbits):
    r, k, n = sizes(s)
    if len(matrix) != k or any(not 0 <= row < 1<<n for row in matrix):
        raise ValueError("expected k-by-n binary matrix")
    if not 0 <= syndrome < 1<<k:
        raise ValueError("invalid syndrome")
    table_size = 3**(r-1)
    paths = [clock_path(r, weighted_rank(table_size,18*s,bits)) for _ in range(2)]
    free_dim = 3*r-1
    hbits = sum(row << (i*n) for i,row in enumerate(matrix))
    free0 = hbits | (bits(free_dim-k*n) << (k*n))
    endpoint = syndrome | (bits(r+1-k) << k)
    left = half(paths[0],endpoint,free0)
    right = half(paths[1],endpoint,bits(free_dim))
    return left + inverse(right) + (0,)*(36*s-2*len(left))


def weight_word(n, weight, rank):
    value = 0
    for j in range(n):
        if weight == 0:
            break
        skip = comb(n-j-1,weight) if weight <= n-j-1 else 0
        if rank >= skip:
            rank -= skip
            value |= 1 << j
            weight -= 1
    return value


def sample(s, bits=randbits, planted=True):
    _, k, n = sizes(s)
    matrix = tuple(bits(n) for _ in range(k))
    if planted:
        weight = n//16
        error = weight_word(n,weight,weighted_rank(comb(n,weight),18*s,bits))
        syn = sum(((row & error).bit_count()%2) << i for i,row in enumerate(matrix))
    else:
        syn = bits(k)
    return from_challenge(s,matrix,syn,bits)
