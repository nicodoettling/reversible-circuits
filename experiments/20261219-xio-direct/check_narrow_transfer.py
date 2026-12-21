"""Q225. Forward gate, shear and counting checks. No random draws."""

from fractions import Fraction
import json

from product_closure import compose, mul


def flip(target, *controls):
    return (target, sum(controls))


def controlled(target, controls, scratch):
    first = flip(scratch[0], controls[0])
    cascade = [flip(scratch[i], scratch[i-1], controls[i]) for i in range(1, len(controls))]
    block = cascade + [flip(target, scratch[-1])] + cascade[::-1]
    return [first] + block + [first] + block


def evaluate(n, word):
    p = tuple(range(1 << n))
    for target, controls in reversed(word):
        assert not target & controls and controls.bit_count() <= 2
        p = tuple(x ^ target if (x & controls) == controls else x for x in p)
    return p


def check(d):
    n = 3*d+5
    xbits = [8 << i for i in range(d)]
    ybits = [8 << (i+d) for i in range(d)]
    scratch = [8 << (i+2*d) for i in range(d+2)]
    a, b, c = (flip(i) for i in (1, 2, 4))
    r0 = ([a, c] + controlled(2, ybits+[1, 4], scratch) + [c, a] +
          [b, c] + controlled(1, ybits+[2, 4], scratch) + [c, b])
    r1 = [c, a] + r0[2:]
    yy = sum(ybits)
    p = evaluate(n, r0)
    assert p == evaluate(n, r1)
    assert all(v == (i ^ (1, 3, 2, 0, 0, 0, 0, 0)[i & 7] if i & yy == yy else i)
               for i, v in enumerate(p))
    t = tuple(i ^ (1, 1, 0, 7, 7, 0, 0, 0)[i & 7] for i in range(1 << n))
    bound = compose([evaluate(n, r0[::-1]), t, p])
    assert mul(bound, t) == p
    for gate in (a, c):
        g = evaluate(n, [gate])
        assert mul(t, g) != mul(g, t)

    # Move the first two NOTs within their lists in each half.
    track = [a, None, None, c]
    side = [track[::-1], track[:]]
    rest = evaluate(n, r0[2:])
    back = evaluate(n, r0[:1:-1])
    for h in (1, 0):
        for i, j in ((0, 2), (1, 3)):
            arm = side[h]
            assert (arm[i] is None) != (arm[j] is None)
            arm[i], arm[j] = arm[j], arm[i]
            left, right = [evaluate(n, [g for g in arm if g]) for arm in side]
            assert compose([back, left, t, right, rest]) == bound
    assert side[1] == [None, c, a, None]

    # The row patterns of the conjugates suffice; ignored scratch is fixed.
    patterns = set()
    for mask in range(1 << (d*d)):
        word = [flip(y, x) for i, y in enumerate(ybits) for j, x in enumerate(xbits)
                if mask >> (d*i+j) & 1]
        s = evaluate(2*d+3, word)
        patterns.add(tuple(bound[s[row]] & 7 for row in range(0, len(s), 8)))
    assert len(patterns) == 1 << (d*d)
    return dict(n=n, d=d, gates=len(r0), bypass=4, conjugates=len(patterns))


def drift(d):
    D = d*d
    value = sum((Fraction(1, (D-k) << (k+1)) for k in range(D)), Fraction())
    assert value <= Fraction(2, D) + Fraction(1, 1 << (D//2))
    return dict(d=d, initial_term=str(value))


if __name__ == "__main__":
    print(json.dumps({"identities": [check(d) for d in (2, 3)],
                      "scan": [drift(d) for d in range(2, 9)]}, indent=2))
