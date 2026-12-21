"""Forward integer identities (216.1)-(216.5) on small dyadic grids."""
import json
from itertools import product


def check():
    a = 9
    base = 1 << a
    scale = 1 << (16 * (a + 1) - 1).bit_length()
    assert scale < base
    errors = (-7, -1, 0, 1, 7)
    cases = 0
    boundary = 0
    values = {}
    for g in range(base):
        expanded = [(g << j) % base for j in range(a)]
        coarse = [v * scale // base for v in expanded]
        for s in range(base):
            bits = [j for j in range(a) if (s >> j) & 1]
            total = sum(expanded[j] for j in bits)
            high = sum(coarse[j] for j in bits)
            for e in errors:
                p0 = (g * s + e) % base
                u = p0 - total
                c, residue = divmod(e - u, base)
                assert residue == 0
                nearest = (high - p0 * scale // base + scale // 2) // scale
                offset = -scale // 4 if p0 >= base // 2 else scale // 4
                assert c == nearest == (high + offset) // scale
                assert abs(c) <= a + 2
                cases += 1
                boundary += p0 in (0, base // 2)
                values[e, c] = u

    pairs = nonzero = 0
    for ((e, c), u), ((f, h), v) in product(values.items(), repeat=2):
        paid = u * f + base * c * v
        assert paid + base**2 * c * h == e * f
        for small_mod in (2, 8, 64):
            assert (e*f - paid) % (small_mod * base**2) == base**2 * (c*h % small_mod)
        pairs += 1
        nonzero += c * h != 0
    return dict(base=base, scale=scale, errors=errors, forward_cases=cases,
                boundary_cases=boundary, carries=sorted({c for _, c in values}),
                product_classes=pairs, nonzero_carry_products=nonzero)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
