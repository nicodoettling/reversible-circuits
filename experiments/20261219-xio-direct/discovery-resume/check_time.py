"""Finite combinatorial checks of Q139, unordered fibers and packed routing."""

import importlib.util
import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path


def original_base(out):
    path = Path(__file__).resolve().parents[1] / "check_sampled_cut.py"
    spec = importlib.util.spec_from_file_location("author_base", path)
    author = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(author)
    m, k = 2, 6
    inputs = []
    for left, right in product(permutations(range(m)), permutations(range(k))):
        inputs.append([(b % 2, b - b % 2 + a) for a in left for b in right])

    def exists(task):
        # Enumerate only incoming local bijections. Outgoing images extend
        # iff equality of the two coordinates is preserved in both directions.
        conflict = [(i, j, c//k == d//k, c%k == d%k)
                    for (i, c), (j, d) in combinations(task, 2)]
        for perm in inputs:
            for i, j, left, right in conflict:
                if ((perm[i][0] == perm[j][0]) != left
                        or (perm[i][1] == perm[j][1]) != right):
                    break
            else:
                return True
        return False

    tasks = set()
    for t, f in enumerate(inputs):
        ys = [k * a + b for a, b in f]
        for swap in (False, True):
            if swap:
                ys[0], ys[3] = ys[3], ys[0]
            size = t % 13
            tasks.add(tuple((j, ys[j]) for j in (0, 3, 5, 6, 8, 1, 7, 9, 10, 4, 2, 11)[:size]))
    stats = Counter()
    for task in sorted(tasks):
        possible = exists(task)
        try:
            witness = author.partial(m, k, task, stats)
        except ValueError:
            assert not possible
        else:
            assert possible and all(witness[i] == y for i, y in task)
        out["base_2x6_yes" if possible else "base_2x6_no"] += 1


def set_checks(out):
    # Three-symbol core and two outside symbols: test ties and empty fibers.
    def fibers(t):
        return [frozenset(x % 2 for x in t if x//2 == a) for a in range(3)]

    for size in range(7):
        for x, y in product(combinations(range(6), size), repeat=2):
            u, v = fibers(x), fibers(y)
            overlap = max(sum(len(u[j] & v[p[j]]) for j in range(3))
                          for p in permutations(range(3)))
            brute = min(len({2*p[i//2]+i%2 for i in x} - set(y))
                        for p in permutations(range(3)))
            assert brute == size - overlap
            assert (brute == 0) == (Counter(u) == Counter(v))
            out["fiber_matches"] += 1
    for perm in permutations(range(6)):
        for mask in range(64):
            s = {i for i in range(6) if mask >> i & 1}
            if {perm[i] for i in s} != s:
                continue
            bad = {i for i in s if perm[i] != i}
            count = 0
            while bad:
                a = min(bad)
                length = 1
                bad.remove(a)
                b = perm[a]
                while b != a:
                    length += 1
                    bad.remove(b)
                    b = perm[b]
                count += length//2
            assert 3 * count >= sum(perm[i] != i for i in s)
            out["invariant_sets"] += 1


def allowances(out):
    # Nonloop partial edges, not necessarily closed to cycles.
    for perm in permutations(range(6)):
        for mask in range(64):
            s = {i for i in range(6) if mask >> i & 1}
            e = [(x, perm[x]) for x in s if x != perm[x] and perm[x] in s]
            free, count = set(s), 0
            for x, y in e:
                if {x, y} <= free:
                    free -= {x, y}
                    count += 1
            assert 3 * count >= len(e)
            out["partial_matchings"] += 1

    def dist(x, y):
        return (x & ~y).bit_count()

    for size in range(7):
        universe = [x for x in range(64) if x.bit_count() == size]
        for c in range(4):
            balls = {x: {z for z in universe if dist(x, z) <= c} for x in universe}
            for x, y in product(universe, repeat=2):
                assert bool(balls[x] & balls[y]) == (dist(x, y) <= 2*c)
                out["ball_intersections"] += 1


def toeplitz(out):
    for r in range(3, 7):
        for k in range(1, r):
            vectors = range(1 << r)
            counts = Counter()
            full = 0
            total = 1 << (r+k-1)
            for seed in range(total):
                rows = [(seed >> i) & ((1 << r) - 1) for i in range(k)]
                zero = [x for x in vectors if all((x & a).bit_count() % 2 == 0 for a in rows)]
                assert len(zero) >= 1 << (r-k)
                if len(zero) == 1 << (r-k):
                    full += 1
                    counts.update(zero)
            assert ((total-full) << (r-k)) <= total
            for x in range(1, 1 << r):
                assert counts[x] << k <= 2 * full
                out["toeplitz_differences"] += 1
            out["toeplitz_matrices"] += total


def pack(out):
    # Core occupies low bits. Extend the occupied pairs by sorted unused labels.
    for q, e in ((4, 4), (8, 5)):
        npoints = q << e
        for seed in range(npoints):
            chosen = [(seed + (2*seed+1)*j) % npoints for j in range(q)]
            current = list(range(npoints))
            for k in range(e):
                bit = q << k
                index = lambda x: (x % q) + q*bool(x & bit)
                old = [index(x) for x in current]
                labels = sorted({old[x] for x in chosen})
                labels += sorted(set(range(2*q)) - set(labels))
                move = {v: j for j, v in enumerate(labels)}
                current = [(x & ~(bit | (q-1))) | (move[s] % q) | (bit * (move[s]//q))
                           for x, s in zip(current, old)]
            assert sorted(current) == list(range(npoints))
            assert sorted(current[x] for x in chosen) == list(range(q))
            # Localized double swap = two triple commutators.
            moved = current.copy()
            for first in range(0, q, 4):
                for a, b, c in ((first, first+2, first+3), (first, first+2, first+1)):
                    for _ in range(2):
                        for j, x in enumerate(moved):
                            exterior = x//q
                            low = x % q
                            if exterior & 3 == 0 and low in (a, b):
                                low ^= a ^ b
                            if exterior >> 2 == 0 and low in (b, c):
                                low ^= b ^ c
                            moved[j] = exterior*q + low
            undo = {v: j for j, v in enumerate(current)}
            for j, x in enumerate(moved):
                expect = current[j] ^ int(j in chosen)
                assert undo[x] == undo[expect]
                out["packed_positions"] += 1


def borrowed(out):
    for n in range(3, 9):
        for entry in product(range(2), repeat=2*n-1):
            c, old = entry[:n], list(entry[n:])
            work = old.copy()
            for skip in (False, True):
                if not skip:
                    work[0] ^= c[0] & c[1]
                for i in range(1, n-2):
                    work[i] ^= work[i-1] & c[i+1]
                work[-1] ^= work[-2] & c[-1]
                for i in reversed(range(1, n-2)):
                    work[i] ^= work[i-1] & c[i+1]
                if not skip:
                    work[0] ^= c[0] & c[1]
            assert work[:-1] == old[:-1] and work[-1] == old[-1] ^ all(c)
            out["borrowed_assignments"] += 1


if __name__ == "__main__":
    counts = Counter()
    original_base(counts)
    set_checks(counts)
    allowances(counts)
    toeplitz(counts)
    pack(counts)
    borrowed(counts)
    print(json.dumps(counts, sort_keys=True, indent=2))
