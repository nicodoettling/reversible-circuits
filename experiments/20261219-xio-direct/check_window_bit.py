"""Elementary window, moment and counting identities for Q57."""

import json
from itertools import product


def windows():
    count = moments = 0
    for p in range(2, 7):
        q = 1 << p
        for k in range(1, p):
            m = 1 << k
            for number in range(q):
                shifted = [(number << j) % q for j in range(p)]
                weights = [x >> (p-k) for x in shifted]
                recovered = sum((x >> (k-1)) << (p-1-j) for j, x in enumerate(weights))
                assert recovered == number
                fractions = [m*x % q for x in shifted]
                residuals = []
                for index in range(q):
                    bits = [(index >> j) & 1 for j in range(p)]
                    dot = sum(a*b for a, b in zip(weights, bits))
                    residual = sum(a*b for a, b in zip(fractions, bits))
                    assert (number*index*m - dot*q - residual) % (m*q) == 0
                    assert 0 <= residual < p*q
                    residuals.append(residual)
                    count += 1
                pair_sum = 2 * q * sum(a*a for a in residuals) - 2*sum(residuals)**2
                assert 2*pair_sum == q*q*sum(a*a for a in fractions)
                moments += 1
    return dict(expansions=count, pair_moments=moments)


def offsets():
    displacements = products = 0
    for w in (1, 2, 4, 8, 16, 32):
        def height(j):
            return max(0, w-abs(j))
        z = sum(height(j)**2 for j in range(-w, w+1))
        assert 3*z == 2*w**3+w
        for shift in range(-2*w, 2*w+1):
            delta = sum((height(j)-height(j-shift))**2 for j in range(-3*w, 3*w+1))
            assert w*w*delta <= 3*z*shift*shift
            if abs(shift) == 1:
                assert delta == 2*w
            displacements += 1
        for i, j in product(range(-2, 3), repeat=2):
            def overlap(t):
                return sum(height(x)*height(x-t) for x in range(-w, w+1))
            a, b = overlap(i), overlap(j)
            assert z*z-a*b <= z*((z-a)+(z-b))
            products += 1
    return dict(displacements=displacements, product_bounds=products)


if __name__ == "__main__":
    print(json.dumps(dict(**windows(), **offsets()), sort_keys=True, indent=2))
