"""Exact finite controls for cut changes and the anchored orientation projection."""
from collections import Counter
from itertools import product, permutations, combinations
import json
from math import log2
from fractions import Fraction as Q


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def compose(a, b):
    return tuple(a[x] for x in b)


def inverse(p):
    q = [0]*len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def val(word, size):
    p = tuple(range(size))
    for q in reversed(word):
        p = compose(q, p)
    return p


def eval_gates(x, program):
    for a, b, j in program:
        x ^= (((x >> a) & (x >> b)) & 1) << j
    return x


def flips():
    tests = 0
    for h in range(2, 8):
        scratch = list(range(h+1, 2*h-1))
        rails = (2*h-1, 2*h)
        target = h
        for address in range(2**h):
            invert = [(*rails, i) for i in range(h) if not ((address >> i) & 1)]
            ladder = []
            c = 0
            for i, t in enumerate(scratch):
                ladder.append((c, i+1, t))
                c = t
            lead = invert+ladder
            gates = lead+[(c, h-1, target)]+lead[::-1]
            assert len(gates) <= 4*h-3
            # One further spare bit at position 2h+1, always zero on slice.
            padded = gates+[(2*h+1, 0, target)]
            assert len(padded) % 2 == 0
            for x in range(1 << (h+1)):
                state = x | (3 << (2*h-1))
                want = state ^ (int(address == x % 2**h) << target)
                assert eval_gates(state, gates) == eval_gates(state, padded) == want
                tests += 1
    emit("Positive Toffoli anchored flips and parity padding", addresses="2..7 bits", cases=tests)


def orientation():
    # Exhaust every nonempty support of the three-dimensional orientation vector.
    cases = 0
    smallest = 3
    for subset in range(1, 256):
        l = [x for x in range(8) if (subset >> x) & 1]
        tv = 0
        for i in range(3):
            tv += Q(sum((x ^ (1 << i)) not in l for x in l), len(l))
        entropy = log2(len(l))
        assert float(tv) + entropy >= 3-1e-12
        if len(l) <= 4:
            smallest = min(smallest, tv)
        cases += 1
    assert smallest == 1
    emit("Entropy boundary on three orientation bits", supports=cases, minimum_sum_at_half=str(smallest))


def alphabet(n):
    gs = []
    elementary = {}
    identity = tuple(range(1 << n))
    for target in range(n):
        for a, b in combinations([i for i in range(n) if i != target], 2):
            gate = tuple(eval_gates(x, [(a, b, target)]) for x in identity)
            swaps = []
            for x, y in enumerate(gate):
                if x < y:
                    v = list(identity)
                    v[x], v[y] = v[y], v[x]
                    swaps.append(tuple(v))
            assert len(swaps) == 1 << (n-3) and val(swaps, len(identity)) == gate
            gs.append(gate)
            elementary[gate] = swaps
    return identity, gs, elementary


def edges(n):
    identity, gs, elem = alphabet(n)
    size = 1 << n
    classes = {}
    count = steps = longest = 0
    for x in product(gs, repeat=4):
        p = val(x, size)
        classes.setdefault(p, []).append(x)
    for seqs in classes.values():
        # All pairs for n=3. For n=4 join every word to the first in its class.
        for x, y in (product(seqs, repeat=2) if n == 3 else ((v, seqs[0]) for v in seqs)):
            current = list(x)
            used = 0
            for j in range(1, 4):
                first = x[:j][::-1]+y[:j]
                last = x[j:]+y[j:][::-1]
                assert val(first, size) == val(last, size)
                cut = first if j <= 2 else last
                for gate in cut:
                    for tau in elem[gate]:
                        a, b = current[j-1:j+1]
                        f, g = compose(a, tau), compose(tau, b)
                        assert compose(f, g) == compose(a, b)
                        current[j-1:j+1] = f, g
                        used += 1
                assert current[j-1] == y[j-1]
            assert current == list(y) and used <= size
            longest = max(longest, used)
            steps += used
            count += 1
    emit("Point interpolation across four physical slots", width=n,
         words=len(gs)**4, classes=len(classes), pairs=count, steps=steps, longest=longest)


def restricted():
    # Small shear group with C={0,1}, T={2}; includes all quadratic maps.
    def shear(mask):
        return tuple(x ^ (((mask >> (x & 3)) & 1) << 2) for x in range(8))
    group = [shear(i) for i in range(16)]
    identity, gs, _ = alphabet(3)
    tests = 0
    for a, b in product(gs, repeat=2):
        for d in group:
            y = compose(a, d), compose(d, b)
            original = Counter((compose(a, r), compose(r, b)) for r in group)
            changed = Counter((compose(y[0], r), compose(r, y[1])) for r in group)
            assert original == changed
            tests += 1
    emit("Common law under a quadratic-shear change at a cut", group_size=16, comparisons=tests)


if __name__ == "__main__":
    flips()
    orientation()
    edges(3)
    edges(4)
    restricted()
