"""Deterministic finite checks of Q95-Q96. Only Boolean and integer arithmetic."""

from itertools import product
import json


def greedy(n, edges):
    refs, used = 0, {}
    for i in range(n):
        bit = 1 << i
        for edge in edges:
            if edge & ~refs == bit:
                used[i] = edge
                break
        else:
            refs |= bit
    assert all(e & ~refs for e in edges)
    for i in range(n):
        if not (refs >> i & 1):
            assert used[i] & ~refs == 1 << i
    return refs, used


def selection():
    families = orientations = 0
    for n in range(1, 5):
        sets = [m for m in range(1, 1 << n) if m.bit_count() <= 3]
        for mask in range(1 << len(sets)):
            edges = [e for k, e in enumerate(sets) if mask >> k & 1]
            refs, used = greedy(n, edges)
            assert refs.bit_count() + len(used) == n
            families += 1
            orientations += len(used)
    # Removing the first reference can make the other three necessary.
    star = [3, 5, 9]
    assert greedy(4, star)[0] == 1 and greedy(4, [1] + star)[0] == 14
    return families, orientations


def lookups():
    cases = corrections = 0
    for t in range(4):
        cube = range(1 << t)
        cutoff = 2 * t // 3
        for truth in product((0, 1), repeat=len(cube)):
            coef = list(truth)
            for i in range(t):
                for v in cube:
                    if v >> i & 1:
                        coef[v] ^= coef[v ^ (1 << i)]
            terms = []
            for v in cube:
                if not coef[v] or v.bit_count() > cutoff:
                    continue
                for a in cube:
                    if a & ~v == 0:
                        b = a ^ v
                        assert min(a.bit_count(), b.bit_count()) <= t // 3
                        terms.append((a, b))
            for x, y in product(cube, repeat=2):
                out = sum(a & x == a and b & y == b for a, b in terms) % 2
                z = x ^ y
                if z.bit_count() > cutoff:
                    correction = truth[z] ^ (sum(coef[v] for v in cube
                                               if v & z == v and v.bit_count() <= cutoff) % 2)
                    out ^= correction
                    corrections += correction
                assert out == truth[z]
                cases += 1
    return cases, corrections


def cycles():
    # Edge order follows the traversal, alternating directions.
    addresses = range(4)
    equations = readings = 0
    for edges in ([(0, 0)] * 2, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        size = len(edges)
        signs = [(-1)**i for i in range(size)]
        sx, ry = (1, 3), (2, 0)
        left = ((9, 8, 1, 6), (0, -7, 5, 2))
        right = ((-1, 4, 2, 7), (6, 8, 0, -5))
        small = [[(j + i*j + i) % 3 - 1 for j in addresses] for i in range(size)]
        for color in addresses:
            for u in product(addresses, repeat=size):
                t = [u[i] ^ sx[x] for i, (x, y) in enumerate(edges)]
                v = [t[i] ^ ry[y] ^ color for i, (x, y) in enumerate(edges)]
                rows = [[right[y][j ^ v[i]] - left[x][j ^ u[i]] + small[i][j]
                         for j in addresses] for i, (x, y) in enumerate(edges)]
                parity = []
                for j in addresses:
                    lhs = sum(c * rows[i][j ^ t[i]] for i, c in enumerate(signs))
                    rhs = sum(c * small[i][j ^ t[i]] for i, c in enumerate(signs))
                    assert lhs == rhs
                    parity.append(rhs % 2)
                    equations += 1
                for i, j in product(range(size), addresses):
                    out = parity[j ^ t[i]]
                    out += sum(rows[h][j ^ t[i] ^ t[h]] for h in range(size) if h != i)
                    assert out % 2 == rows[i][j] % 2
                    readings += 1
    return equations, readings


def lifts():
    # Check the two disjoint residue intervals directly, including negative sums.
    count = 0
    for d in range(1, 7):
        bound = 2 * d
        p = 4 * (bound + d + 2) + 1
        delta = p // 2
        ones = {(delta + t) % p for t in range(-bound - d, bound + d + 1)}
        for signed in product((-1, 0, 1), repeat=d):
            q = sum(signed)
            carry, bit = divmod(q, 2)
            for w in range(-bound, bound + 1):
                residue = (delta * q + w) % p
                assert residue == (delta * bit + w - carry) % p
                assert (residue in ones) == bool(bit)
                count += 1
    return count


def period_step():
    # All pairs of 3-bit tables, first with a period having high bit 1,
    # second with at least two independent periods.
    def periods(f):
        return [s for s in range(len(f)) if all(a == f[j ^ s] for j, a in enumerate(f))]

    all_tables = [(f, periods(f)) for f in product((0, 1), repeat=8)]
    cases = 0
    for f, u in all_tables:
        for shift in u:
            if shift < 4:
                continue
            for g, v in all_tables:
                if len(v) < 4:
                    continue
                truth = [a ^ b for a, b in zip(f, g)]
                residual = [truth[4 + z] ^ truth[z ^ (shift - 4)] for z in range(4)]
                retained = {s for s in v if s < 4}
                assert len(retained) >= 2 and retained.issubset(periods(residual))
                cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"hypergraphs_and_orientations": selection(),
                      "lookups_and_nonzero_corrections": lookups(),
                      "cycle_equations_and_orientations": cycles(),
                      "signed_lifts": lifts(), "period_steps": period_step()},
                     indent=2, sort_keys=True))
