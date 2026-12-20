"""Q25: deterministic interval operations and free-action labeling."""

import json
from itertools import permutations


def reversals(n):
    N = 1 << n
    count = worst = total = 0
    for start in range(N):
        for size in range(1, N-start+1):
            m = size//2
            for omit in (False, True):
                current = list(range(N))
                skipped = 0

                def flip(target, mask, goal):
                    nonlocal skipped
                    assert not (mask & target)
                    if omit and mask | target == N-1:
                        skipped += 1
                        return
                    for i, x in enumerate(current):
                        if x & mask == goal:
                            current[i] ^= target

                def add(t, width, pos=False):
                    # Increment only on the indicated high-bit half if pos.
                    t %= 1 << width
                    for low in range(width):
                        if (t >> low) & 1:
                            for high in range(width-1, low-1, -1):
                                lower = (1 << high)-(1 << low)
                                mask = lower | (N//2 if pos else 0)
                                flip(1 << high, mask, lower)

                def linear():
                    for i in range(n-1):
                        flip(1 << i, N//2, N//2)

                add(-start-m, n)
                if size % 2:
                    add(-1, n-1, True)
                linear()
                j = 0
                for bit in range(n-1, -1, -1):
                    if m >> bit & 1:
                        flip(N//2, N//2-(1 << bit), j)
                        j += 1 << bit
                assert j == m
                linear()
                if size % 2:
                    add(1, n-1, True)
                add(start+m, n)
                true = list(range(N))
                true[start:start+size] = reversed(true[start:start+size])
                assert sorted(current) == list(range(N))
                errors = [i for i in range(N) if current[i] != true[i]]
                assert len(errors) <= 2*skipped
                if not omit:
                    assert not errors
                else:
                    # An even residual is needed only for a complete even
                    # target. Odd isolated reversals need not have one.
                    inversions = sum(x > y for i, x in enumerate(current)
                                     for y in current[i+1:])
                    assert inversions % 2 == 0
                    count += 1
                    total += len(errors)
                    worst = max(worst, len(errors))
    return count, worst, total


def runs(length):
    start = 0
    while start < length:
        step = 1 << ((length-start).bit_length()-1)
        yield range(start, start+step)
        start += step


def transpose():
    count = 0
    for u in range(1, 49):
        for v in range(1, 49):
            blocks = {}
            pieces = 0
            for a in runs(u):
                for b in runs(v):
                    local = [x*v+y for x in a for y in b]
                    pieces += len(a)+len(b)
                    # Exchange the binary fields of each local address.
                    low = len(b).bit_length()-1
                    hi = len(a).bit_length()-1
                    out = [None]*len(local)
                    for i, x in enumerate(local):
                        j = ((i & (len(b)-1)) << hi) | (i >> low)
                        out[j] = x
                    for r, y in enumerate(b):
                        blocks[y, a.start] = out[r*len(a):(r+1)*len(a)]
            assert pieces <= (u+v)*max(u, v).bit_length()
            assert [x for t in sorted(blocks) for x in blocks[t]] == [
                x*v+y for y in range(v) for x in range(u)]
            count += 1
    return count


def shifts(Q, mul, identity, B):
    # A row orbit has q/|B| rows. Check a choice of left coset
    # representatives; assign common names for the free action.
    names = []
    for g in Q:
        if g not in names:
            names.extend(mul(g, t) for t in B)
    assert sorted(names) == sorted(Q)
    checks = 0
    for h in Q:
        inverse = next(x for x in Q if mul(x, h) == identity)
        image = {}
        for side in range(2):
            for g in names:
                image[side, g] = (1-side, mul(g, h if not side else inverse))
        for (i, g), (j, t) in image.items():
            assert image[j, t] == (i, g)
            for x in Q:
                assert image[i, mul(x, g)] == (j, mul(x, t))
                checks += 1
    return checks


if __name__ == "__main__":
    S3 = list(permutations(range(3)))
    e = (0, 1, 2)
    def compose(a, b):
        return tuple(a[j] for j in b)
    print(json.dumps({"reversals": [reversals(n) for n in (4, 5, 6)],
                      "transpose": transpose(),
                      "S3": shifts(S3, compose, e, [e, (1, 0, 2)]),
                      "C13": shifts(range(13), lambda x, y: (x+y) % 13, 0, [0])}))
