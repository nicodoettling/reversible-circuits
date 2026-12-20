"""Q38: exact binomial clipping/rounding and finite oscillation checks."""

import json
from collections import Counter
from itertools import product
from math import comb


def main():
    counts = Counter()
    # Grid spacing 1/q; use exact integer numerators throughout.
    for q in (2, 4, 8, 16):
        m = q*q
        divisor = (2*q)**m
        for f in range(2*q+1):
            weights = [comb(m, i)*f**i*(2*q-f)**(m-i) for i in range(m+1)]
            assert sum(weights) == divisor
            for lo, hi in product(range(q+1), repeat=2):
                if not 2*lo <= f <= 2*hi or lo == hi:
                    continue
                # Z=i/m, floor(q*(Z-l)/(u-l)) clipped to [0,q].
                accept = sum(w*min(q, max(0, (i-q*lo)//(hi-lo)))
                             for i, w in enumerate(weights))
                scaled = lo*q*divisor + (hi-lo)*accept
                assert abs(2*scaled-f*q*divisor) <= 4*q*divisor
                counts["binomial_means"] += 1
        # Probabilities on a two-point fiber; both extreme values may
        # be off-grid. A finite check of the oscillation calculation.
        for f, g in product(range(2*q+1), repeat=2):
            lo = min(f, g)//2
            hi = (max(f, g)+1)//2
            assert 0 <= 2*(hi-lo)-abs(f-g) <= 2
            for a, b in product(range(q+1), repeat=2):
                obs = abs(a*f+(q-a)*g-b*f-(q-b)*g)
                assert obs == abs(a-b)*abs(f-g)
                counts["two_state_checks"] += 1
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
