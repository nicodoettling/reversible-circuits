"""Deterministic exact counts; no sampling or asymptotic security inference."""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def nct(n):
    gates = []
    for target in range(n):
        others = [i for i in range(n) if i != target]
        for controls in [()] + [(i,) for i in others] + list(combinations(others, 2)):
            gates.append(tuple(x ^ (1 << target) if all(x & (1 << c) for c in controls) else x
                               for x in range(1 << n)))
    assert len(set(gates)) == len(gates)
    return gates


def transpositions(N):
    gates = []
    for a, b in combinations(range(N), 2):
        p = list(range(N))
        p[a], p[b] = p[b], p[a]
        gates.append(tuple(p))
    return gates


def frac(x):
    return str(x)


def direct_check(model, parameter, gates, h):
    """Independently enumerate every identity word via a meet-in-the-middle join."""
    identity = tuple(range(len(gates[0])))
    layers = {identity: [()]}
    for _ in range(h):
        nxt = {}
        for p, words in layers.items():
            for index, g in enumerate(gates):
                product = compose(p, g)
                nxt.setdefault(product, []).extend(w+(index,) for w in words)
        layers = nxt
    total = first_last = first_two = 0
    for p, words in layers.items():
        inverse = [0]*len(p)
        for i, j in enumerate(p):
            inverse[j] = i
        for left in words:
            for right in layers.get(tuple(inverse), []):
                word = left+right
                product = identity
                for index in word:
                    product = compose(product, gates[index])
                assert product == identity
                total += 1
                first_last += word[0] == word[-1]
                first_two += word[0] == word[1]
    previous = Counter({identity: 1})
    for _ in range(2*h-2):
        nxt = Counter()
        for p, count in previous.items():
            for g in gates:
                nxt[compose(p, g)] += count
        previous = nxt
    expected = len(gates)*previous[identity]
    assert first_last == first_two == expected
    print(json.dumps({"check": "direct_identity_enumeration", "model": model,
                      "parameter": parameter, "m": 2*h, "identity_word_count": total,
                      "first_last_equal_count": first_last,
                      "first_two_equal_count": first_two}, sort_keys=True))


def run(model, parameter, gates, max_half=4):
    d = len(gates)
    identity = tuple(range(len(gates[0])))
    assert all(compose(g, g) == identity for g in gates)
    counts = Counter({identity: 1})
    previous_Z = 1
    previous_ratio = None
    Z4 = None
    for h in range(1, max_half + 1):
        nxt = Counter()
        for p, count in counts.items():
            for g in gates:
                nxt[compose(p, g)] += count
        counts = nxt
        assert sum(counts.values()) == d**h
        # Symmetry: number of length-2h returns equals squared l2 norm.
        Z = sum(c*c for c in counts.values())
        p_return = Fraction(Z, d**(2*h))
        q = Fraction(d * previous_Z, Z)
        ratio = Fraction(Z, d*d*previous_Z)
        if previous_ratio is not None:
            assert ratio >= previous_ratio  # even-moment log-convexity
        if h == 2:
            Z4 = Z
            assert Z4 >= 2*d*d-d
        if h >= 2:
            assert q <= Fraction(d, 2*d-1)
        midpoint_tv = sum(abs(Fraction(c, d**h) - Fraction(c*c, Z))
                          for c in counts.values()) / 2
        # Under uniform bridge midpoint counts are c(g)^2/Z.
        assert sum(Fraction(c*c, Z) for c in counts.values()) == 1
        palindrome_mass = Fraction(d**h, Z)
        record = {
            "model": model, "parameter": parameter, "degree": len(identity),
            "alphabet_size": d, "m": 2*h, "half_endpoint_support": len(counts),
            "identity_word_count": Z, "return_probability": frac(p_return),
            "first_last_equal_uniform_bridge": frac(q),
            "first_last_equal_seed": "1",
            "first_two_equal_seed": frac(Fraction(1, d)) if h >= 2 else "1",
            "midpoint_seed_bridge_tv": frac(midpoint_tv),
            "palindrome_stationary_mass": frac(palindrome_mass),
            "even_return_ratio": frac(ratio),
            "q_upper_bound": frac(Fraction(d, 2*d-1)) if h >= 2 else None,
        }
        if 2*h >= 6:
            m = 2*h
            # Endpoint-touch probability includes half laziness and four lengths.
            a = sum(Fraction(1, m-r+1) for r in (2, 3, 4, 5))/4
            assert a <= Fraction(1, m-4)
            record["endpoint_touch_probability"] = frac(a)
            record["one_update_distinguishing_lower_bound"] = frac(1-a-q)
        print(json.dumps(record, sort_keys=True))
        previous_Z = Z
        previous_ratio = ratio


if __name__ == "__main__":
    for N in (2, 3, 4):
        run("transpositions", N, transpositions(N))
    for n in (2, 3, 4):
        run("NCT", n, nct(n))
    for model, parameter, gates in [
        ("transpositions", 3, transpositions(3)),
        ("transpositions", 4, transpositions(4)),
        ("NCT", 3, nct(3)),
        ("NCT", 4, nct(4)),
    ]:
        for h in (2, 3):
            direct_check(model, parameter, gates, h)
