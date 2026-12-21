"""Finite arithmetic for Q182: phase classes, compressed prefixes and localization."""

import json
from itertools import combinations, product
from math import gcd


def merging():
    pairs = mismatch = 0
    for y in product(range(-1, 3), repeat=4):
        for labels in product(range(3), repeat=4):
            groups = sorted(set(labels))
            leader = [labels.index(lab) for lab in labels]
            diffs = [val-y[row] for val, row in zip(y, leader)]
            d = gcd(*diffs)
            # All nonzero gcds divide 12. At d=0 the full circle is
            # available and the 12-grid separates all values occurring here.
            allowed = [t for t in range(12)
                       if all((t*diff) % 12 == 0 for diff in diffs)]
            for a, b in combinations(groups, 2):
                v = y[labels.index(a)]-y[labels.index(b)]
                merged = v % d == 0 if d else v == 0
                distances = [min((v*t) % 12, (-v*t) % 12) for t in allowed]
                assert merged == (max(distances) == 0)
                assert merged or max(distances) >= 4
                mismatch += int(merged)
                pairs += 1
    return pairs, mismatch


def transition(observed, total):
    perm = {}
    for digit in range(16):
        partial = {old: new for (old, b), new in observed.items() if b == digit}
        remaining = sorted(set(range(total))-set(partial.values()))
        unused = sorted(set(range(total))-set(partial))
        assert len(unused) == len(remaining)
        partial.update(zip(unused, remaining))
        perm[digit] = [partial[i] for i in range(total)]
        assert sorted(perm[digit]) == list(range(total))
    return perm


def prefixes(prime):
    q = 2**17
    addresses = list(product(range(-prime, 2*prime), repeat=2))
    labels = [(a % prime, b % prime) for a, b in addresses]
    m = prime**2
    total = 1 << (3*m-1).bit_length()
    prefixes = [() for _ in addresses]
    count = m
    splits = 0
    paths = []
    for j in (0, 1):
        ids = {seq: i for i, seq in enumerate(sorted(set(prefixes)))}
        residues = [(addr[j]*(q//prime)) % q for addr in addresses]
        for offset in range(q):
            digits = [(r+offset) % q//(q//16) for r in residues]
            current = [seq+(b,) for seq, b in zip(prefixes, digits)]
            now = len(set(zip(labels, current)))
            if now*2 <= 3*count:
                break
        else:
            raise AssertionError("no shift")
        assert now < 3*m
        splits += now-count
        count = now
        nxt = {seq: i for i, seq in enumerate(sorted(set(current)))}
        observed = {(ids[s[:-1]], s[-1]): nxt[s] for s in current}
        perm = transition(observed, total)
        paths.append((perm, digits))
        prefixes = current
    assert len(set(prefixes)) == len(set(zip(labels, prefixes)))
    for i, seq in enumerate(prefixes):
        code = 0
        for perm, digits in paths:
            code = perm[digits[i]][code]
        assert code == nxt[seq]
        for perm, digits in reversed(paths):
            code = perm[digits[i]].index(code)
        assert not code
    return len(addresses), splits, len(nxt), 32*total


def cycle(x, values, active, sign):
    if not active or x not in values:
        return x
    return values[(values.index(x)+sign) % 3]


def localization():
    # A reversible Z on the slot can scramble the entire slot. The
    # low bit at Z(i0) is the intended answer; the other bits are arbitrary.
    checked = 0
    for i0, answer, scale, slot, x in product(range(8), (0, 1), (1, 3, 5, 7),
                                              range(8), range(8)):
        p, y = slot, x
        for name, sign in (("B", -1), ("A", -1), ("B", 1), ("A", 1)):
            if name == "B":
                y = cycle(y, (3, 4, 5), p == i0, sign)
            else:
                p = (scale*(p-i0)+answer) % 8
                y = cycle(y, (1, 2, 3), p % 2, sign)
                p = (pow(scale, -1, 8)*(p-answer)+i0) % 8
        assert p == slot
        assert y == cycle(x, (1, 4, 3), answer and slot == i0, 1)
        checked += 1
    return checked


def discovery():
    # One column Y(x)=x. A link x,y forces a multiple of
    # (x-y) in the period group, so the final period is a gcd.
    cases = noisy = lost = 0
    pairs = list(combinations(range(7), 2))
    for f in product((-1, 1), repeat=7):
        def score(labels):
            return sum(abs(sum(s for s, a in zip(f, labels) if a == tag))
                       for tag in set(labels))

        costs = {}
        for x, y in pairs:
            used = set()
            for u, v in pairs:
                if f[u] == f[v] or (v-u) % (y-x):
                    continue
                if u not in used and v not in used:
                    used.update((u, v))
            costs[x, y] = len(used)//2
        for q in range(2, 8):
            for slope in range(1, q):
                phi = [(slope*x) % q for x in range(7)]
                e = (7-score(phi))//2
                links = [(x, y) for x, y in pairs if costs[x, y] <= e]
                assert all(phi[x] != phi[y] or (x, y) in links for x, y in pairs)
                period = gcd(*(y-x for x, y in links))
                observed = [x % period if period else x for x in range(7)]
                subgroup = gcd(q, *(phi[y]-phi[x] for x, y in links))
                coarse = [v % subgroup for v in phi]
                assert len(set(observed)) <= len(set(phi))
                assert score(observed) >= score(coarse)
                assert all(observed[x] != observed[y] or coarse[x] == coarse[y]
                           for x, y in pairs)
                cases += 1
                noisy += bool(e)
                lost += score(observed) < score(phi)
    return {"cases": cases, "positive_error": noisy, "score_loss": lost}


if __name__ == "__main__":
    pairs, merged = merging()
    print(json.dumps({"label_pairs": pairs, "identified_pairs": merged,
                      "prefix_cases": [prefixes(p) for p in (3, 5, 7)],
                      "localizations": localization(),
                      "discovery": discovery()}, indent=2))
