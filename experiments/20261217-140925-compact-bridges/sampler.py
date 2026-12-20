"""Compact cyclic gates and distinct two-transposition products. Rightmost first.

A cyclic gate lists the images of h in hP. P increments modulo N
for four images, or rotates wire positions by one for eight images.
NCT gates are tuples (target, *positive_controls), low bit numbered zero.
A sparse permutation is the sorted list of nonfixed (source, image) pairs.
"""
from argparse import ArgumentParser
from itertools import permutations
import json
from math import comb
from pathlib import Path
from random import Random, SystemRandom
import sys


def parity(p):
    return sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2


def compose(p, q):
    return tuple(p[j] for j in q)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


S3 = tuple(permutations(range(3)))
BY_PARITY = tuple(tuple(a for a in S3 if parity(a) == b) for b in (0, 1))


def gate(a, b):
    """a^-1 P b, represented as hP."""
    left = inverse(a) + (3,)
    right = (0,) + tuple(x + 1 for x in b)
    return compose(left, right)


def cyclic_sample(N, rng, alternating=True):
    """Uniform identity word with N letters. N need not be a power of 2."""
    if N < 10 or (alternating and N % 2):
        raise ValueError('require N >= 10 and even N for the alternating variant')
    start = rng.randrange(2) if alternating else None
    gauges = [rng.choice(BY_PARITY[start ^ (i % 2)] if alternating else S3)
              for i in range(N)]
    return [gate(a, gauges[(i+1) % N]) for i, a in enumerate(gauges)]


def pair_options(h, k, alternating=True):
    """The entire same-product fiber for the two gates hP, kP."""
    for x in (BY_PARITY[0] if alternating else S3):
        yield (compose(h, (0,) + tuple(t+1 for t in x)),
               compose(inverse(x) + (3,), k))


def step(word, rng, alternating=True):
    """In-place half-lazy update on the circle. Return the type of move."""
    if rng.randrange(2):
        return 'hold'
    if alternating and rng.randrange(2):
        word.append(word.pop(0))
        return 'rotate'
    i = rng.randrange(len(word))
    j = (i + 1) % len(word)
    word[i], word[j] = rng.choice(list(pair_options(word[i], word[j], alternating)))
    return 'pair'


S4 = tuple(permutations(range(4)))


def extend_wires(p, offset):
    """Act on bit positions offset, offset+1 in a three-bit register."""
    return tuple(i ^ (((i >> offset & 3) ^ p[i >> offset & 3]) << offset)
                 for i in range(8))


def wire_gate(a, b):
    return compose(extend_wires(inverse(a), 0), extend_wires(b, 1))


def wire_sample(n, rng):
    """Uniform length-n identity words with a wire rotation per step."""
    if n < 9:
        raise ValueError('require n >= 9')
    gauges = [rng.choice(S4) for _ in range(n)]
    return [wire_gate(a, gauges[(i+1) % n]) for i, a in enumerate(gauges)]


def wire_step(word, rng):
    """Half-lazy exact pair bath, including the last-to-first bond."""
    if rng.randrange(2):
        return 'hold'
    i = rng.randrange(len(word))
    j = (i+1) % len(word)
    x = rng.choice(S4)
    word[i] = compose(word[i], extend_wires(x, 1))
    word[j] = compose(extend_wires(inverse(x), 0), word[j])
    return 'pair'


def toffoli_sample(n, m, rng):
    """Uniform word on a restricted, noncommutative Toffoli alphabet.

    The selector has index 0. Targets are 1 and 2. Other wires
    are read-only controls. Append gates on the LEFT of the product.
    """
    if n < 4 or m < 0:
        raise ValueError('require n >= 4, m >= 0')
    identity = (1, 2)
    start = (n-3, 0, 0, 0)

    def transitions(G, hist):
        for bit in (1, 2):
            def transform(v):
                return v ^ (bit if v & (3-bit) else 0)
            H = tuple(transform(v) for v in G)
            yield H, tuple(hist[transform(v)] for v in range(4)), 1, bit, None
            for v, count in enumerate(hist):
                if count:
                    h = list(hist)
                    h[v] -= 1
                    h[v ^ bit] += 1
                    yield G, tuple(h), count, bit, v

    # Discover histograms reachable from identity within m steps.
    states = {(identity, start)}
    for _ in range(m):
        more = {(H,h) for G,hist in states for H,h,_,_,_ in transitions(G,hist)}
        if more <= states:
            break
        states.update(more)
    return _draw_toffoli(m, rng, start, identity, transitions, states)


def _draw_toffoli(m, rng, start, identity, transitions, states):
    counts = [{(identity, start): 1}]
    for _ in range(m):
        prev = counts[-1]
        counts.append({(G,hist): sum(k*prev.get((H,h), 0)
                                    for H,h,k,_,_ in transitions(G,hist))
                       for G,hist in states})
    G, hist = identity, start
    total = counts[m].get((G,hist), 0)
    if not total:
        raise ValueError('empty identity fiber')
    coeff = [0]*start[0]
    word = []
    for left in reversed(range(m)):
        rank = rng.randrange(counts[left+1][G,hist])
        for H,h,k,bit,v in transitions(G,hist):
            weight = k*counts[left].get((H,h), 0)
            if rank >= weight:
                rank -= weight
                continue
            if v is None:
                ctrl = 3-bit
                coeff = [x ^ (bit if x & ctrl else 0) for x in coeff]
            else:
                i = rng.choice([j for j,x in enumerate(coeff) if x == v])
                ctrl = i+3
                coeff[i] ^= bit
            word.append((bit, 0, ctrl))
            G, hist = H, h
            break
    return word[::-1], total


def mcx(t, controls, spare):
    """Multiply controlled X with a dirty spare restored on every input."""
    if len(controls) <= 2:
        return [(t, *controls)]
    cut = 1 + (len(controls) - 1) // 2
    a = mcx(spare, controls[:cut], t)
    b = mcx(t, [spare] + controls[cut:], controls[0])
    return (a + b) * 2


def plane(n, a, direction, spare_direction):
    """Swap a with a^direction, also swap their translates by spare_direction."""
    # Send a to zero and the two directions to e0, e1 using row operations.
    chart = [(i,) for i in range(n) if (a >> i) & 1]
    cols = [direction, spare_direction]

    def xor_row(t, s):
        chart.append((t, s))
        for j in range(2):
            cols[j] ^= ((cols[j] >> s) & 1) << t

    for j in range(2):
        if not (cols[j] >> j) & 1:
            xor_row(j, next(i for i in range(j+1, n) if (cols[j] >> i) & 1))
        for i in range(n):
            if i != j and (cols[j] >> i) & 1:
                xor_row(i, j)
    # Negative controls implemented by conjugating the positive controls.
    chart.extend((i,) for i in range(2, n))
    # chart records execution order. On the right its gates are written backwards.
    return chart + mcx(0, list(range(2, n)), 1) + chart[::-1]


def three_cycle(n, a, b, c):
    """An NCT word for (a b c), n>=4."""
    span = {0, a ^ b, a ^ c, b ^ c}
    u = next(1 << i for i in range(n) if 1 << i not in span)
    span |= {s ^ u for s in span}
    v = next(1 << i for i in range(n) if 1 << i not in span)
    return (plane(n, a, a ^ b, u) + plane(n, a, a ^ c, v)) * 2


def lower(n, h):
    """Compile the even gate hP into ordinary NCT with no extra wires."""
    if n < 4 or sorted(h) != list(range(4)) or not parity(h):
        raise ValueError('require n >= 4 and an odd permutation h of four labels')
    # h (0, N/2) is even on 0,1,2,3,N/2. Peel off 3-cycles.
    labels = [0, 1, 2, 3, 1 << (n - 1)]
    p = [4, h[1], h[2], h[3], h[0]]
    out = []
    while True:
        moved = [i for i in range(5) if p[i] != i]
        if not moved:
            break
        a = moved[0]
        b = p[a]
        c = next(i for i in moved if i != a and i != b)
        out.extend(three_cycle(n, labels[a], labels[b], labels[c]))
        # p <- (a b c)^-1 p, fixing at least a.
        p = [{a: c, b: a, c: b}.get(x, x) for x in p]
    # Increment the low n-1 bits. Execute the highest target first.
    for i in range(n-1):
        out.extend(mcx(i, list(range(i)), n-1))
    return out


def pair_product(t, u):
    def swap(edge, x):
        a, b = edge
        return b if x == a else a if x == b else x
    images = ((x, swap(t, swap(u, x))) for x in sorted(set(t + u)))
    return tuple((x, y) for x, y in images if x != y)


def multiplicity(N, g):
    return comb(N, 2) if not g else 3 if len(g) == 3 else 2


def corrected_pairs(N, source, rng):
    """source.sample supplies one fresh uniform 2m-transposition identity."""
    if N < 3:
        raise ValueError('N=2 is the singleton case')
    trials = 0
    while True:
        trials += 1
        w = source.sample(rng)
        out = []
        for t, u in zip(w[::2], w[1::2], strict=True):
            g = pair_product(t, u)
            if rng.randrange(multiplicity(N, g)) >= 2:
                break
            out.append(g)
        else:
            return out, trials


def transposition_source(N, m):
    src = Path(__file__).resolve().parents[1] / '20261216-224903-all-length'
    sys.path.insert(0, str(src))
    from compact import Compact
    return Compact(N, 2*m)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('model', choices=['alternating', 'symmetric', 'pairs', 'wires', 'two-target'])
    parser.add_argument('n', type=int, help='number of wires, at least 4 for cyclic models')
    parser.add_argument('--seed', type=int, help='deterministic test data only')
    parser.add_argument('--lower', action='store_true', help='include alternating-gate NCT dictionary')
    args = parser.parse_args()
    if args.n < 1 or (args.model != 'pairs' and args.n < 4):
        parser.error('require positive n and at least 4 wires for cyclic models')
    if args.lower and args.model != 'alternating':
        parser.error('--lower applies only to the alternating model')
    if args.model == 'wires' and args.n < 9:
        parser.error('require at least nine wires for this model')
    N = 1 << args.n
    rng = SystemRandom() if args.seed is None else Random(args.seed)
    result = dict(N=N, model=args.model)
    if args.model == 'wires':
        result['word'] = wire_sample(args.n, rng)
    elif args.model == 'two-target':
        result['word'], _ = toffoli_sample(args.n, N, rng)
    elif args.model == 'pairs':
        result['word'], result['trials'] = (([()] * N, 0) if N == 2 else
            corrected_pairs(N, transposition_source(N, N), rng))
    else:
        word = cyclic_sample(N, rng, args.model == 'alternating')
        result['word'] = word
        if args.lower:
            result['dictionary'] = [(h, lower(args.n, h)) for h in sorted(set(word))]
    print(json.dumps(result))


if __name__ == '__main__':
    main()
