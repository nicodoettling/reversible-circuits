"""Direct finite references for Q212. No assumption or security tests."""
from itertools import permutations, product
from json import dumps

from binary_transport import identity, mul, on_two
from check_binary_transport import generated
from coupled_blocks import Module, act, find_order, lift, matrix, reordered, restrict, sieve, solve


def blocks(*items):
    out = ()
    for g in items:
        out = on_two(out, g)
    return out


def motions(n, motions):
    m = len(motions)
    return [blocks(*(g if i == j else identity(n) for j in range(m)))
            for i, g in enumerate(motions)]


def as_set(tags):
    if tags is None:
        return set()
    base, moves = tags
    pool = {base}
    for v in moves:
        pool |= {tuple(a ^ b for a, b in zip(z, v)) for z in pool}
    return pool


def action(n, p):
    out = list(range(n))
    for j in range(0, len(p), n):
        out = [p[j+x]-j for x in out]
    return tuple(out)


def all_tags(n, r, gs):
    count = len(gs)
    ans = []
    for h in generated(len(r)+2*count, lift(gs)):
        v = mul(r, h[:len(r)])
        tag = tuple(h[j]-j for j in range(len(r), len(h), 2))
        ans.append((v, action(n, v), tag))
    return ans


def compare(r, gs, targets, q, order=None):
    n = len(targets[0])
    rows = all_tags(n, r, gs)
    brute = Module(q)
    for _, p, tag in rows:
        brute.add((*matrix(p), *(x*(q//2) for x in tag)))
    exact = 0
    for target in targets:
        expected = as_set(brute.tags(matrix(target), len(gs)))
        got, widths = sieve(target, r, gs, q, 16)
        assert as_set(got) == expected
        if order is not None:
            alt, other = reordered(target, r, gs, q, 2, order, 2)
            assert as_set(alt) == expected
        kept = restrict(r, gs, got)
        group = set()
        if kept is not None:
            rep, generators = kept
            group = {mul(rep, g) for g in generated(len(r), generators)}
        for v, p, tag in rows:
            assert (v in group) == (tag in expected)
            if p == target:
                assert v in group
                exact += 1
        found, _ = solve(target, r, gs, q, 32, 200)
        assert (found is not None) == any(p == target for _, p, _ in rows)
        if found is not None:
            assert action(n, found) == act(n, found) == target
    return dict(words=len(rows), targets=len(targets), exact=exact, widths=widths,
                reordered=other if order is not None else None)


def arithmetic():
    count = 0
    for q in (2, 4, 8):
        vectors = list(product(range(q), range(q), (0, q//2)))
        for x, y in product(vectors, repeat=2):
            mod = Module(q)
            mod.add(x)
            mod.add(y)
            full = set()
            for a, b in product(range(q), repeat=2):
                full.add(tuple((a*v+b*w) % q for v, w in zip(x, y)))
            for p in product(range(q), repeat=2):
                assert as_set(mod.tags(p, 1)) == {(z//(q//2),) for i, j, z in full
                                                 if (i, j) == p}
                count += 1
    return count


def cap_examples():
    a, b, unit = (1, 0, 2), (0, 2, 1), identity(3)
    gs = [blocks(a, unit, unit, unit, unit, b),
          blocks(unit, b, unit, unit, a, unit),
          blocks(unit, unit, a, b, unit, unit)]
    r = blocks(b, unit, b, unit, b, a)
    order = [0, 5, 1, 4, 2, 3]
    for f, msg in [(lambda: sieve(unit, r, gs, 8, 2), "interface cap"),
                   (lambda: reordered(unit, r, gs, 8, 2, order, 1), "interval cap"),
                   (lambda: solve(unit, r, gs, 8, 16, 0), "node cap")]:
        try:
            f()
        except OverflowError as error:
            assert str(error) == msg
        else:
            raise AssertionError(msg)
    auto = find_order(3, 6, gs, 2, 2)
    assert auto is not None
    assert find_order(3, 6, gs, 1, 2) is None
    result = compare(r, gs, list(permutations(unit)), 8, auto)
    assert max(result["reordered"]) == 2 and max(result["widths"]) == 8
    result["automatic_order"] = auto
    return result


def precision():
    ops = [(0, 3, 2, 1, 4, 5), (5, 3, 4, 1, 2, 0), (0, 1, 3, 2, 5, 4),
           (4, 2, 1, 3, 0, 5), (4, 1, 5, 3, 0, 2)]
    gs = motions(6, ops)
    r = identity(30)
    summary = {}
    for q in (2, 4):
        got, _ = sieve(identity(6), r, gs, q, 1)
        pool = as_set(got)
        expected = set(product((0, 1), (0,), (0,), (0, 1), (0, 1)))
        assert pool == {w for w in expected if w[3] == w[4] and (q == 2 or not w[3])}
        v, hist = solve(ops[-1], r, gs, q, 32, 10)
        assert action(6, v) == ops[-1]
        summary[q] = dict(surviving=len(pool), passes=hist)
    return summary


def main():
    a, b, c, u = (1, 0, 2, 3), (2, 3, 0, 1), (0, 2, 1, 3), identity(4)
    assert mul(a, b) != mul(b, a)
    gs = [blocks(a, u), blocks(b, c), blocks(mul(a, b), c)]
    r = blocks(c, a)
    nonabelian = compare(r, gs, list(permutations(u)), 4, [1, 0])
    return dict(modular=arithmetic(), nested=cap_examples(), nonabelian=nonabelian,
                precision=precision())


if __name__ == "__main__":
    print(dumps(main(), sort_keys=True, indent=2))
