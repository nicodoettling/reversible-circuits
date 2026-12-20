"""Deterministic forward identities and elementary counts for Q91."""

import json
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def raw_rounds():
    count = 0
    wraps = 0
    both = 0
    for ell in (4, 6, 8):
        q = 2**ell
        p = 2**(ell // 4)
        scale = q // p
        for w in range(q):
            a = tuple(((w << b) % q) // scale for b in range(ell))
            for alpha in range(q):
                x = tuple((alpha >> b) & 1 for b in range(ell))
                raw = dot(x, a)
                for f, err in product((0, 1), (-1, 0, 1)):
                    t = ((w * alpha + f * (q // 2) + err) % q) // scale
                    y = t - f * (p // 2)
                    e = (y - raw + p // 2) % p - p // 2
                    c = (y - raw - e) // p
                    assert y - raw == e + p * c
                    assert abs(e) <= ell + 2 and abs(c) <= ell + 3
                    assert (scale * t - scale * raw - scale * e) % q == f * (q // 2)
                    wraps += c != 0
                    both += c != 0 and e != 0
                    count += 1
    assert 0 < both <= wraps < count
    return count, wraps, both


def translate():
    # A two-coordinate public column and a two-coordinate query.
    # Row 0 is selected, row 1 is untouched. Check every signed step.
    q, p = 256, 4
    m = q // p
    total = 0
    slots = set()
    for t, eta, query, a, truth, err in product(
        (0, 1, 7, 255), (-1, 0, 1), ((0, 0), (1, 71), (255, 254)),
        product(range(p), repeat=2), (0, 1), (-1, 0, 1)
    ):
        v = (t, -1)
        for x in product((0, 1), repeat=2):
            cap = (dot(x, a) + truth * p // 2 + err) % p
            y = cap - truth * (p // 2)
            e = (y - dot(x, a) + p // 2) % p - p // 2
            c = (y - dot(x, a) - e) // p
            s0 = ((12, 234), (221, 78))
            s = tuple(tuple((s0[k][j] + v[k] * x[j]) % q for j in range(2))
                      for k in range(2))
            xp = list(query)
            for n, b in ((e, 1), (c, p)):
                for _ in range(abs(n)):
                    step = b if n > 0 else -b
                    slots.add(step)
                    xp = [(z + step * u) % q for z, u in zip(xp, v, strict=True)]
            kvec = tuple((dot(s[k], a) - query[k]) % q for k in range(2))
            assert kvec == tuple((dot(s0[k], a) + v[k] * y - xp[k]) % q
                                 for k in range(2))
            for hit, base in ((1, 173), (0, 0), (0, 32)):
                z = (base, (base * t + eta - m * hit) % q)
                assert dot(z, v) % q == (m * hit - eta) % q
                d = (3, -4)
                row = x if hit else (1, 0)
                residual = tuple((m * row[j] - dot(z, col) + d[j]) % q
                                 for j, col in enumerate(zip(*s)))
                assert residual == tuple(
                    (m * (1 - hit) * row[j] - dot(z, col) + d[j] + eta * x[j]) % q
                    for j, col in enumerate(zip(*s0))
                )
                if hit:
                    value = m * cap - dot(residual, a) - dot(z, kvec)
                    assert value % q == (dot(z, query) + truth * (q // 2) +
                                         m * e - dot(d, a)) % q
                total += 1
    assert slots == {-p, -1, 1, p}
    return total


def boundary_counts():
    cases = 0
    for q in (4, 8, 16, 32, 64):
        for f, offset in product((0, 1), range(-q // 2, q // 2 + 1)):
            failures = sum(((a + f * (q // 2) + offset) % q >= q // 2)
                           != ((a >= q // 2) ^ f) for a in range(q))
            assert failures == 2 * abs(offset)
            cases += 1
    return cases


def wide_step():
    q, p = 256, 4
    m = q // p
    count = 0
    for t, t2, s, e, c in product((0, 57, 255), (0, 47, 255), (0, 81, 255),
                                  range(-3, 4), range(-4, 5)):
        b = e + p * c
        t_new, s_new = (t2 - b * t) % q, (s + b) % q
        v, w = (t, -1, 0), (t2, s, -1)
        w_new = (t_new, s_new, -1)
        query = (13, 0, 249)
        xp = tuple((x + b * a) % q for x, a in zip(query, v, strict=True))
        assert tuple((x + a) % q for x, a in zip(query, w, strict=True)) == tuple(
            (x + a) % q for x, a in zip(xp, w_new, strict=True))
        for base, hit, eta, zeta in product((0, 21, 255), (0, 1),
                                             (-1, 0, 1), (-127, -16, 0, 15, 127)):
            y = (base * t + eta - m * hit) % q
            z = (base * t2 + s * y + zeta) % q
            zeta_new = (zeta + m * e * hit - b * eta) % q
            assert z == (base * t_new + s_new * y + zeta_new) % q
            assert dot((base, y, z), w_new) % q == -zeta_new % q
            count += 1
    return count


def rates():
    for n in range(8, 32):
        ell = 2 * ((n**4 + 1) // 2)
        d = n**12
        q, p, b = 1 << ell, 1 << (ell // 4), 1 << (n**2)
        r, m = d * ell, q // p
        dbox = p**2
        e = m * (r + 2) + r * dbox * p
        assert (4 * e + 4) * b < q and d + 1 > n**2
        assert (1 << n) ** 2 * r * b**2 < dbox
        wide = m * b**2
        assert wide < q and ((r + 2) * m + (1 << n) * (r + 3) * (1 + p) * b) * b < wide
    return 24


if __name__ == "__main__":
    count, wraps, both = raw_rounds()
    print(json.dumps({"raw_roundings": count, "nonzero_carry": wraps,
                      "nonzero_error_and_carry": both, "row_translations": translate(),
                      "wide_steps": wide_step(),
                      "threshold_counts": boundary_counts(), "rate_cases": rates()},
                     sort_keys=True, indent=2))
