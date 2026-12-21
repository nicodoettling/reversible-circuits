"""Direct game vs generator computation and finite printing checks for Q211."""
from itertools import permutations, product
from json import dumps

from binary_transport import (
    binary_group, color, compress, general_coset, grow, identity, inv,
    match, mul, on_two, probe_tree, puncture, tree_coset,
)

N = 4
I = identity(N)
PERMS = list(permutations(I))


def swap(i, j):
    return tuple(i if a == j else j if a == i else a for a in I)


S, T, U = swap(0, 1), swap(1, 2), swap(2, 3)
C = mul(S, T)
D = mul(mul(swap(0, 2), U), S)


def generated(n, gens):
    found, queue = {identity(n)}, [identity(n)]
    for x in queue:
        for a in gens:
            y = mul(a, x)
            if y not in found:
                found.add(y)
                queue.append(y)
    return found


def realize(size, coset):
    if coset is None:
        return set()
    a, gs = coset
    return {mul(a, b) for b in generated(size, gs)}


def direct(choices, offset, generators):
    last = {mul(offset, g) for g in generated(N, generators)}
    win = {(k, k) for k in last}
    for letters in reversed(choices):
        win = {(g, k) for g, k in product(PERMS, last)
               if all(any((mul(reply, mul(g, inv(raw))), k) in win
                          for reply in letters)
                      for raw in letters)}
    return {on_two(x, y) for x, y in win}


def game():
    terminal = (S, U, mul(swap(0, 2), swap(1, 3)))
    assert len(generated(N, terminal)) == 8
    groups = [(), (mul(S, U),), terminal]
    count, empty, nontrivial, offset_count = 0, 0, 0, 0
    for gens in groups:
        for slots in product([(S, True), (T, True), (U, True),
                              (C, False), (D, False)], repeat=3):
            choices = [(I, a) if opt else (a,) for a, opt in slots]
            ref = direct(choices, I, gens)
            compact = binary_group(N, slots, gens)
            assert generated(2*N, compact) == ref
            count += 1
            nontrivial += int(len(ref) > 1)
        for offset, raw in product([I, C, T], [(I, S), (S, mul(S, U)), (C,)]):
            choices = [raw, (D,), (I, T)]
            compact = general_coset(N, choices, offset, gens)
            assert realize(2*N, compact) == direct(choices, offset, gens)
            empty += int(compact is None)
            offset_count += 1
    # One four-choice subgroup slot with no earlier raw choices.
    choices = [(I, S, U, mul(S, U))]
    coset = general_coset(N, choices, C, ())
    assert realize(2*N, coset) == direct(choices, C, ())
    return dict(binary=count, nontrivial=nontrivial, cosets=offset_count+1,
                empty_binary_cosets=empty)


def coloring():
    gens = compress([S, U, mul(swap(0, 2), swap(1, 3))])
    group = generated(N, gens)
    count = 0
    for rep in [I, C]:
        for f, h in product(product(range(2), repeat=N), repeat=2):
            ref = {mul(rep, g) for g in group if all(f[x] == h[rep[g[x]]] for x in I)}
            assert realize(N, color(rep, gens, f, h)) == ref
            count += 1
    return count


def search():
    slots = [S, T, U, S, T, S]
    equal, merged = 0, 0
    for target in PERMS:
        got, word, profile = grow(target, slots, (S, U))
        check = I
        for a, flag in zip(slots, word):
            if flag:
                check = mul(a, check)
        assert got == target == check
        equal += 1
        merged += sum(c - k for c, k in profile)
    # A nontrivial guard loss on one layer. With no remaining exterior
    # choices at all, the identity and S are merged only after puncturing.
    got, _, profile = grow(S, [S], omit=(0, 1))
    errors = sum(x != y for x, y in zip(got, S))
    assert got == I and errors == 2 and profile == [(2, 1)]
    assert not match(puncture(I, ()), puncture(S, ()), (identity(8), ()))
    return dict(exact_targets=equal, merged=merged, puncture_errors=errors)


def toggle(controls, target, spare):
    if len(controls) <= 2:
        return [(controls, target)]
    t = (len(controls)+2)//2
    a = toggle(controls[:t], spare, target)
    b = toggle((*controls[t:], spare), target, controls[0])
    return (a+b)*2


def plane(n, a, u, v):
    # Carry the first two basis vectors to u,v. Complete the basis directly.
    basis = [0]
    for p in (u, v, *(1 << i for i in range(n))):
        if p not in basis:
            basis.extend([x ^ p for x in basis])
    forward = tuple(x ^ a for x in basis)
    assert len(set(forward)) == 1 << n
    # Map the chosen plane to the all-one controls; use bit 1 as spare.
    flip = (1 << n) - 4
    linear = tuple(forward[x ^ flip] for x in range(1 << n))
    out = list(inv(linear))
    gates = toggle(tuple(range(2, n)), 0, 1)
    for controls, target in gates:
        assert target not in controls and len(set(controls)) == len(controls) <= 2
        out = [x ^ (int(all(x >> c & 1 for c in controls)) << target) for x in out]
    return mul(linear, out)


def probe_games():
    slots = [(I, S), (I, T), (I, U)]
    unconditioned = set()
    for k in PERMS:
        unconditioned.update(direct(slots, k, ()))
    assert not any(on_two(g, mul(T, g)) in unconditioned for g in PERMS)
    roots = [probe_tree(N, slots, (1, 2), r) for r in (I, T)]
    assert tree_coset(*roots) == (on_two(T, I), ())
    # Independent reference: unroll all accepted words into ordinary trees.
    def tree(words):
        if not words[0]:
            return ()
        return tuple((a, tree([z[1:] for z in words if z[0] == a]))
                     for a in sorted({z[0] for z in words}))

    def play(x, y, g, k):
        if len(x) != len(y):
            return False
        if not x:
            return g == k
        return any(all(play(u, v, mul(b, mul(g, inv(a))), k)
                       for (a, u), (b, v) in zip(x, choices))
                   for choices in permutations(y))

    checks = 0
    for probes in [(1,), (2,), (1, 2)]:
        hits = {}
        for a, b, c in product(*slots):
            out = mul(c, mul(b, a))
            key = tuple(out[i] for i in probes)
            if key not in hits:
                hits[key] = (probe_tree(N, slots, probes, out), [])
            hits[key][1].append((a, b, c))
        for (x, xs), (y, ys) in product(hits.values(), repeat=2):
            for offset in (I, C):
                a, b = tree(xs), tree(ys)
                expected = {on_two(g, k) for g in PERMS for k in (offset, mul(offset, S))
                            if play(a, b, g, k)}
                found = tree_coset(x, y, (S,), offset)
                assert realize(2*N, found) == expected
                checks += 1
    return dict(binary_tree_comparisons=checks, all_terminal_wins=len(unconditioned),
                new_match=True)


def corrections():
    trials = 0
    for n in range(4, 10):
        for a in range(min(9, 1 << n)):
            u, v = 3, 5
            first, second = plane(n, a, u, 1), plane(n, a, v, 8)
            q = mul(first, second)
            triple = {a: a ^ u, a ^ u: a ^ v, a ^ v: a}
            assert mul(q, q) == tuple(triple.get(x, x) for x in range(1 << n))
            trials += 1
    return trials


if __name__ == "__main__":
    print(dumps(dict(game=game(), colorings=coloring(), search=search(),
                     triples=corrections(), restricted=probe_games()), sort_keys=True, indent=2))
