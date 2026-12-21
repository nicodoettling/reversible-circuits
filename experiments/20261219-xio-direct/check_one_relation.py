"""Forward identities for Q165, deterministic integer and binary examples."""

import json
from itertools import product


def check_group(t, q):
    delta = q // 2
    count = shifts = signed = 0
    values = list(product(range(2), range(-1, 2)))
    for records in product(values, repeat=t+1):
        bits, perturbations = zip(*records)
        h = [(delta*y-e) % q for y, e in records]
        u = sum(bits) % 2
        v = delta*u - sum(h)
        residue = sum(perturbations)
        assert v % q == residue % q
        centered = (v+delta) % q - delta
        assert centered % q == v % q
        for i in range(1, t+1):
            # The substituted expression has no h[i].
            complement = sum(w for j, w in enumerate(h) if i != j)
            given = delta*u - complement
            assert given - h[i] == v
            others = sum(e for j, e in enumerate(perturbations) if i != j)
            assert given % q == (delta*bits[i]+others) % q
            signed += (delta*u + complement - given) % q != 0
            count += 1
        for a in product(range(2), repeat=t):
            for i, flag in enumerate(a, 1):
                assert ((h[i] + flag*centered) % q ==
                        (delta*bits[i]-perturbations[i]+flag*residue) % q)
            shifts += 1
    return count, shifts, signed


if __name__ == "__main__":
    params = [(t, q) for t in (1, 2, 4) for q in (2, 8, 32)]
    counts = [check_group(t, q) for t, q in params]
    designated, simultaneous, signed = map(sum, zip(*counts))
    assert signed > 0
    print(json.dumps({
        "group_sizes": [1, 2, 4],
        "moduli": [2, 8, 32],
        "designation_checks": designated,
        "simultaneous_shifts": simultaneous,
        "cases_requiring_subtraction": signed,
    }, indent=2))
