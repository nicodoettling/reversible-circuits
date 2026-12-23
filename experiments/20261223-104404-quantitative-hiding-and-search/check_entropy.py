"""Exact finite controls for the shuffle and conditional privacy statements."""
from collections import Counter
from itertools import permutations, product, combinations
from fractions import Fraction as Q
import json


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def shuffle(law, i, size):
    ans = Counter()
    for key, v in law.items():
        for p in permutations(key[i:i+size]):
            ans[key[:i]+p+key[i+size:]] += v
    return ans


def signature(p):
    return tuple(sum(x < j for x in p[:i]) for i in range(1, len(p))
                 for j in range(1, len(p)))


def ordered(s, t):
    return all(x >= y for x, y in zip(s, t))


def compare():
    n = 5
    initial = tuple(range(n))
    s = {p: signature(p) for p in permutations(initial)}
    pairs = [(p, r) for p in s for r in s if ordered(s[p], s[r])]
    cases = levels = 0
    for steps in range(1, 5):
        for schedule in product(range(n-3), repeat=steps):
            true = Counter({initial: 1})
            for i in schedule:
                true = shuffle(true, i, 4)
            assert all(true[p] >= true[r] for p, r in pairs)
            for censor in product(range(2), repeat=steps):
                law = Counter({initial: 1})
                for i, on in zip(schedule, censor):
                    if on:
                        law = shuffle(law, i, 2)
                for t in set(true.values()):
                    A = [p for p in true if true[p] >= t]
                    assert (sum(true[p] for p in A)*sum(law.values())
                            <= sum(law[p] for p in A)*sum(true.values()))
                    levels += 1
                cases += 1
    emit("Censoring into adjacent order choices, upper level sets",
         n=n, schedules_with_censoring=cases, upper_sets=levels, comparable=len(pairs))


def top_bottom():
    cases = 0
    for n in range(2, 8):
        for p in permutations(range(n)):
            x = signature(p)
            for i in range(1, n):
                lo = p[:i-1]+tuple(sorted(p[i-1:i+1]))+p[i+1:]
                hi = p[:i-1]+tuple(sorted(p[i-1:i+1], reverse=True))+p[i+1:]
                for j in range(1, n):
                    def c(r, k):
                        return sum(v < j for v in r[:k])
                    left, right = c(p, i-1), c(p, i+1)
                    assert c(lo, i) == min(left+1, right)
                    assert c(hi, i) == max(left, right-1)
                    assert c(lo, i)+c(hi, i) == left+right
                    cases += 1
    emit("Monotone coin and heat equation for each height", sizes=[2, 7], cases=cases)


def reconstruction():
    n, D = 6, 1
    tests = longest = 0
    for z in [(0, 0, 1, 2, 3, 0), (0, 1, 2, 3, 4, 5), (1,)*6]:
        for p in permutations(range(n)):
            ideal = tuple(z[i] for i in p)
            for spot in range(-1, n):
                x = tuple(8 if i == spot else g for i, g in enumerate(ideal))
                encoded = {}
                for i, j in enumerate(p):
                    if (x[i] != z[j] or abs(i-j) > D or
                            any(l != j and abs(l-j) <= 2*D and z[l] == z[j] for l in range(n))):
                        encoded[i] = j
                for i in range(n):
                    if i in encoded:
                        assert encoded[i] == p[i]
                    else:
                        assert [j for j in range(n) if abs(i-j) <= D and z[j] == x[i]] == [p[i]]
                tests += 1
                longest = max(longest, n-len(encoded))
    emit("Recovering distinct slots with repeated gates", tests=tests, D=D, unrecorded=longest)


def parity(x):
    return x.bit_count() & 1


def leakage():
    m, q = 6, 2
    # Observe bit i and use it to pick j or k. Include another free
    # bit in the seed of the observations in a separate uniform experiment.
    trees = parities = 0
    for i, j, k in permutations(range(m), 3):
        data = Counter()
        for b in range(1 << m):
            first = (b >> i) & 1
            second = (b >> (k if first else j)) & 1
            data[first, second, b] += 1
        for r in range(1 << m):
            if r.bit_count() > q:
                bias = Counter()
                for a, v, b in data:
                    bias[a, v] += (-1)**parity(r & b)
                assert not any(bias.values())
                parities += 1
        trees += 1
    # Expose two linear checks and use rank on four remaining bits.
    bad = 0
    for r1, r2 in product(range(2**m), repeat=2):
        bad += any((v >> q) == 0 for v in (r1, r2, r1 ^ r2))
    assert Q(bad, 2**(2*m)) <= Q(1, 4)
    emit("Adaptive read privacy, binary map rank", bits=m, depth=q,
         trees=trees, high_weight_parities=parities, rank_failure=str(Q(bad, 2**(2*m))))


def isolate():
    cases = 0
    # All families of solutions on two bits.
    for mask in range(1, 16):
        S = [b for b in range(4) if (mask >> b) & 1]
        j = (len(S)-1).bit_length()+1
        good = total = 0
        for r in product(range(8), repeat=j):
            counts = sum(all(parity((b | 4) & t) == 0 for t in r) for b in S)
            good += counts == 1
            total += 1
        assert Q(good, total) >= Q(1, 8)
        cases += 1
    emit("Pairwise independent isolation including singleton", nonempty_sets=cases)


if __name__ == "__main__":
    compare()
    top_bottom()
    reconstruction()
    leakage()
    isolate()
