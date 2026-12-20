"""Small deterministic checks of Q110's sorting and conjugation identities."""

from collections import Counter
import json


def inverse(p):
    dest = [None] * len(p)
    for i, t in enumerate(p):
        assert dest[t] is None
        dest[t] = i
    return tuple(dest)


def product(a, b):
    return tuple(a[t] for t in b)


def conjugate(a, b):
    return product(product(a, b), inverse(a))


def dist(a, b):
    return sum(i != j for i, j in zip(a, b))


def check(stats, n, b, d, q, stride, freq):
    N, J, D = 1 << n, 1 << b, 1 << d
    cube = tuple(range(N))
    paths = [tuple(x ^ (i << (n-2)) for x in cube) for i in range(q)]
    truth = [(x % (N//4)//stride) % q for x in cube]
    chosen = [(i + int(freq > 0 and x % max(1, freq) == 1)) % q for x, i in enumerate(truth)]
    p = tuple(paths[i][x] for x, i in enumerate(truth))
    fake = tuple(paths[i][x] for x, i in enumerate(chosen))
    inverse(p)
    e = dist(p, fake)
    stats["colliding_selections"] += int(len(set(fake)) < N)
    order = []
    for start in range(0, N, J):
        regular = sorted(range(start, start+J-2), key=lambda x: (chosen[x], x))
        odd = sum(x > y for i, x in enumerate(regular) for y in regular[i+1:]) % 2
        order.extend(regular)
        order.extend((start+J-2+odd, start+J-1-odd))
    w = inverse(order)
    r = product(p, order)
    assert product(r, w) == p
    labels = []
    for off in range(0, N, D):
        vals = {chosen[order[x]] for x in range(off, off+D)}
        labels.append(vals.pop() if off % J + D <= J-2 and len(vals) == 1 else -1)
    omitted = D * labels.count(-1)
    assert omitted <= (q+1) * D * (N//J)
    for s in range(0, len(labels), J//D):
        for i in range(q):
            hits = [j for j in range(s, s+J//D) if labels[j] == i]
            assert not hits or len(hits) == hits[-1] - hits[0] + 1
    for bit in range(d):
        target = conjugate(r, tuple(x ^ (1 << bit) for x in cube))
        actual = ideal = cube
        for i in range(q):
            toggle = tuple(x ^ ((1 << bit) if labels[x//D] == i else 0) for x in cube)
            ideal = product(conjugate(r, toggle), ideal)
            actual = product(conjugate(product(paths[i], order), toggle), actual)
        assert dist(target, ideal) == omitted
        assert dist(ideal, actual) <= 4*e
        assert dist(target, actual) <= omitted + 4*e
        residual = product(target, inverse(actual))
        assert product(residual, actual) == target
        stats["conjugates"] += 1
        stats["imperfect_kept_conjugates"] += int(actual != ideal)
        stats["kept_positions"] += N-omitted
        stats["omitted_positions"] += omitted
    stats["mixtures"] += 1


if __name__ == "__main__":
    stats = Counter()
    for n, b in ((7, 5), (8, 6), (9, 6)):
        for d in (2, 3):
            for q in (2, 3, 4):
                for stride in (1, 3, 8):
                    for freq in (0, 7, 13):
                        check(stats, n, b, d, q, stride, freq)
    print(json.dumps(dict(stats), indent=2, sort_keys=True))
