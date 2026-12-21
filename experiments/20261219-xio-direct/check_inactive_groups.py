"""Count small omission cubes; independent of any cryptographic input."""
from collections import Counter
from itertools import product
import json
from math import log, sqrt


def entropy(x):
    return -x * log(x) - (1 - x) * log(1 - x) if 0 < x < 1 else 0


def changed(z, i, v):
    return z[:i] + (v,) + z[i + 1:]


def check(g, l):
    cube = list(product(range(l), repeat=g))
    size = len(cube)
    count = rare = all_success = nonconstant_certificates = 0
    for outcomes in product(range(3), repeat=size):
        # 0 is failure; a certificate records exactly the coordinates
        # at which an adjacent *successful* response has another value.
        f = dict(zip(cube, outcomes))
        support = [z for z in cube if f[z]]
        if not support:
            continue
        cert = {}
        decoding = {}
        for z in support:
            b = tuple(i for i in range(g)
                      if any(f[changed(z, i, v)] not in (0, f[z]) for v in range(l)))
            key = (b, tuple(z[i] for i in b))
            if decoding.setdefault(key, f[z]) != f[z]:
                break
            cert[z] = b
        else:
            count += 1
            rare += int(4 * len(support) <= size)
            all_success += int(len(support) == size)
            nonconstant_certificates += int(len(set(cert.values())) > 1)
            totals = Counter(outcomes)
            units = 0
            for i, v in product(range(g), range(l)):
                hits = Counter(f[z] for z in cube if z[i] == v)
                units += sum(abs(totals[c] - l * hits[c]) for c in range(3))
            act = sum(map(len, cert.values()))
            # d = units / (2 size g l); exact integer version of (155.2)
            assert units <= 4 * l * (act + g * min(len(support), size - len(support)))
            a = len(support) / size
            theta = act / (g * len(support))
            info_bound = 2 * a * (theta + sqrt(entropy(theta) + log(1 / a) / g))
            assert units / (2 * size * g * l) <= info_bound + 1e-12
    return dict(groups=g, symbols=l, rules=3**size, nonempty_decodable=count,
                rare=rare, all_success=all_success, changing_active_sets=nonconstant_certificates)


if __name__ == "__main__":
    print(json.dumps([check(2, 2), check(3, 2), check(2, 3)], indent=2))
