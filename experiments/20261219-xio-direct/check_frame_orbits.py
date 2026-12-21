"""Forward consistency and orbit checks for Q222-223."""

from itertools import product
import json

from frame_orbits import Frames
from product_closure import compose, mul
from check_product_closure import elementary, marker


def span(rows, offset=0):
    values = {offset}
    for row in rows:
        values |= {x ^ row for x in values}
    return values


def compare(group, edges):
    target, s, stabilizer = group.canonical(edges)
    brute = {}
    for mask in range(1 << len(group.bits)):
        value = group.change(edges, mask)
        brute.setdefault(value, set()).add(mask)
    assert span(stabilizer, s) == brute[target]
    for value, expected in brute.items():
        data = group.transport(edges, value)
        assert data is not None
        a, basis = data
        assert span(basis, a) == expected
        assert group.change(edges, a) == value
    return dict(masks=1 << len(group.bits), images=len(brute),
                stabilizer=len(brute[target]))


def tiny():
    i = tuple(range(8))
    x, y = elementary(3, 1), elementary(3, 2)
    a, b = elementary(3, 1, 4), elementary(3, 2, 4)
    t = marker(3, 1, True)
    choices = [(x, y, mul(x, y)), (a, b), (a, b)]
    frames = Frames(choices)
    # A shared middle vertex cannot use different frames for its two edges.
    base = ((0, 1, i), (1, 2, i))
    pinned = Frames([(), (x, y), ()])
    assert pinned.transport(base, ((0, 1, i), (1, 2, x))) is None
    ordinary = compare(frames, base)
    coupled = compare(frames, base + ((0, 1, t), (1, 2, mul(x, t))))
    return dict(ordinary=ordinary, coupled=coupled)


def active(d):
    n = 3*d+3
    identity = tuple(range(1 << n))
    t = marker(n, 1 << (n-3), True)
    wire = lambda i: 8 << i
    begin = elementary(n, wire(2*d), wire(0+d))
    cascade = [elementary(n, wire(2*d+i), wire(2*d+i-1) | wire(i+d))
               for i in range(1, d)]
    end = elementary(n, 1, wire(3*d-1))
    f = compose(cascade + [end] + cascade[::-1])
    c = compose([begin, f, begin, f])
    mask = ((1 << d)-1) << (3+d)
    assert c == elementary(n, 1, mask)
    gs = [elementary(n, wire(d+i), wire(j)) for i, j in product(range(d), repeat=2)]
    g = Frames([gs])
    raw, normal = set(), set()
    for a in range(1 << (d*d)):
        s = tuple(g.point(0, a, x) for x in identity)
        image = compose([s, c, t, c, s])
        raw.add(image)
        # Diagonal change of coordinates already suffices.
        canonical, _, _ = g.canonical(((0, 0, image),))
        normal.add(canonical)
    assert len(raw) == 1 << (d*d) and len(normal) == 1
    return dict(n=n, d=d, before=len(raw), after=len(normal))


if __name__ == "__main__":
    print(json.dumps({"joint": tiny(), "active": active(2)}, indent=2))
