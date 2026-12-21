"""Q228 functional identities on synthetic binary arrays; no assumptions."""

import json
from functools import reduce
from itertools import product
from operator import xor


def parity(xs):
    return reduce(xor, xs, 0)


def masks():
    # W=2, one two-bit D row per address. The two lanes are the
    # stand-in for an always-on and a switched input column.
    total = disabled = 0
    for a, b, e, f, z in product(range(4), repeat=5):
        for c in (0, 1):
            for x, y in product(range(2), repeat=2):
                j = 2*x + y
                aa, bb = (a >> x) & 1, (b >> y) & 1
                ee, ff = (e >> x) & 1, (f >> y) & 1
                direct = (aa & bb) ^ (ee & c & ff) ^ ((z & j).bit_count() % 2)
                left = aa + 2*(ee & c)
                right = bb + 2*ff
                assert direct == ((left & right).bit_count() + (j & z).bit_count()) % 2
                total += 1
                disabled += c == 0
    return dict(entries=total, disabled=disabled)


def check_group():
    # T=2, l=4, every assignment to eight packet values on two addresses.
    l = 4
    examples = zero = 0
    actual = set(range(l))
    extras = list(range(l, 2*l-1))
    for vals in product(range(4), repeat=2*l):
        u0 = parity(vals[k] for k in extras)
        u = parity(vals)
        for i in actual:
            x0 = extras + [i]
            x1 = sorted(actual - {i}) + [2*l-1]
            assert sorted(x0 + x1) == list(range(2*l))
            assert all(i not in extras + [k] for k in actual - {i})
            a = parity(vals[k] for k in x0)
            b = parity(vals[k] for k in x1)
            assert a == b ^ u
            assert a ^ u0 == vals[i]
            p = 0 if u == 0 else (u & -u).bit_length() - 1
            anchored = [v ^ (u * ((v >> p) & 1)) for v in (a, b)]
            assert anchored[0] == anchored[1]
            bit = ((vals[i] ^ u0) >> p) & 1
            assert anchored[1] ^ (u * bit) ^ u0 == vals[i]
            examples += 1
            zero += u == 0
    return dict(designations=examples, zero_selector=zero)


def price():
    # Ratios of leading exponents to b; all units are 1/65536.
    denom = 65536
    row_exp = max(denom-1024+8, 3*denom//4)
    for t in (2, 4, 8, 16, 32):
        assert (t**3 // t**2) * t == t**2
    assert row_exp < denom-1
    assert max(denom-1024+3, denom//4) < denom-2
    return dict(units=denom, row_excluding_correction=row_exp, with_correction=denom-1)


if __name__ == "__main__":
    print(json.dumps(dict(gates=masks(), group=check_group(), price=price()), indent=2))
