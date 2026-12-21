"""Forward identities for Q168. Tiny rings, no distributional security tests."""

import json
from itertools import product


def inverse(v, modulus):
    for j, x in enumerate(v):
        if not x % 2:
            continue
        b = 1
        bits = 1
        while 1 << bits < modulus:
            bits *= 2
            b = b * (2 - x * b) % (1 << bits)
        assert x * b % modulus == 1
        return tuple(b % modulus if i == j else 0 for i in range(len(v)))
    return None


def dot(x, y, z):
    return sum(a * b for a, b in zip(x, y, strict=True)) % z


def synth(v, r, w, z):
    left, right = inverse(v, z), inverse(r, z)
    c = tuple(dot(row, right, z) for row in w)
    d = tuple(dot(left, tuple(x * r[j] - row[j] for x, row in
                              zip(c, w, strict=True)), z) for j in range(len(r)))
    return {(tuple((x + a * k) % z for x, a in zip(c, v, strict=True)),
             tuple((x + a * k) % z for x, a in zip(d, r, strict=True)))
            for k in range(z)}


def check_fibers():
    z = 4
    vectors = list(product(range(z), repeat=2))
    good = failures = 0
    for v, r in product(vectors, repeat=2):
        if inverse(v, z) is None or inverse(r, z) is None:
            failures += 1
            continue
        for f, n in product(vectors, repeat=2):
            w = tuple(tuple((a * y + x * b) % z for y, b in zip(r, n, strict=True))
                      for x, a in zip(v, f, strict=True))
            expected = {(tuple((a * k + b) % z for a, b in zip(v, f, strict=True)),
                         tuple((a * k - b) % z for a, b in zip(r, n, strict=True)))
                        for k in range(z)}
            assert len(expected) == z and synth(v, r, w, z) == expected
            good += 1
    assert failures == 2 * 4 * 16 - 4 * 4
    return good, failures


def check_translation():
    # Build W directly from a compatible pair. No F or N0 in the transport.
    z = 16
    v, r, y = (2, 3), (3, 10), (6, 9)
    count = moved = 0
    for c1, c2, offset in product(range(z), repeat=3):
        c, d = (c1, c2), (7, 5)
        w = tuple(tuple((x * b - a * t) % z for b, t in zip(r, d, strict=True))
                  for x, a in zip(c, v, strict=True))
        base = synth(v, r, w, z)
        delta = 2
        rp = tuple((b - delta * u) % z for b, u in zip(r, y, strict=True))
        q0 = tuple((a * offset - x * delta) % z for a, x in zip(v, c, strict=True))
        wp = tuple(tuple((b + x * u) % z for b, u in zip(row, y, strict=True))
                   for row, x in zip(w, q0, strict=True))
        translated = set()
        for cc, dd in base:
            step = tuple((x * delta + b) % z for x, b in zip(cc, q0, strict=True))
            e0 = dot(inverse(v, z), step, z)
            assert tuple(a * e0 % z for a in v) == step
            dp = tuple((b - e0 * u) % z for b, u in zip(dd, y, strict=True))
            translated.add((cc, dp))
            moved += dp != dd
        assert translated == synth(v, rp, wp, z)
        count += 1
    return count, moved


if __name__ == "__main__":
    pairs, singular = check_fibers()
    changes, moved = check_translation()
    print(json.dumps({
        "fiber_equalities": pairs,
        "singular_public_inputs": singular,
        "transport_equalities": changes,
        "nontrivial_pair_changes": moved,
    }, indent=2))
