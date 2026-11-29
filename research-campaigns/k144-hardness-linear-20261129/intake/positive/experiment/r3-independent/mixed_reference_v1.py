"""Independent deterministic tests. Run with python3 -B and no arguments."""

import hashlib
import itertools
import json
import math
import pathlib
import sys


SYMBOLS = {
    "P": (4, 0, 1, "I"),
    "Q": (5, 0, 1, "I"),
    "X": (4, 0, 1, "G"),
    "Y": (5, 0, 1, "G"),
}
COMMUTES = {frozenset(pair) for pair in ("PQ", "PX", "QY")}
F = (1, 2, 3, 2)


def horner_rank(digits, side):
    rank = 0
    for digit in digits:
        rank = rank * side + digit - 1
    return rank


def apply_gate(s, symbol, point):
    h, i, j, kind = symbol
    if 0 in point:
        return point
    width = 1 << s
    source = (point[h] >> (j * s)) % width
    if kind == "I":
        change = source
    elif kind == "A":
        change = 2 * (source & 1)
    elif kind == "B":
        change = (source // 2) + ((source & 1) << (s - 1))
    else:
        assert kind == "G"
        others = [value for t, value in enumerate(point) if t != h]
        rank = horner_rank(others, width**3 - 1)
        change = 0
        for p in range(s):
            if (source >> p) & 1:
                for row in range(15):
                    change ^= ((rank >> (s * row + p)) & 1) << row
    result = list(point)
    result[h] ^= change << (s * i)
    return tuple(result)


def cube_step(letter, offsets):
    a, b = offsets
    if letter == "P":
        return a ^ 1, b
    if letter == "Q":
        return a, b ^ 1
    if letter == "X":
        return a ^ F[b], b
    return a, b ^ F[a]


def derives_identity(word):
    """Every path uses universal relations. No rule uses sampled evaluations."""
    frontier = [word]
    seen = {word}
    while frontier:
        current = frontier.pop()
        if not current:
            return True
        for i in range(len(current) - 1):
            a, b = current[i:i + 2]
            if a == b:
                nxt = current[:i] + current[i + 2:]
            elif frozenset((a, b)) in COMMUTES:
                nxt = current[:i] + b + a + current[i + 2:]
            else:
                continue
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return False


def cube_evaluate(word, offsets):
    for letter in reversed(word):
        offsets = cube_step(letter, offsets)
    return offsets


def classify(s):
    offsets = list(itertools.product(range(4), repeat=2))
    width = 1 << s
    for a, b in offsets:
        point = (1, 1, 1, 1, width + a, width + b)
        for code, symbol in SYMBOLS.items():
            image = apply_gate(s, symbol, point)
            ca, cb = cube_step(code, (a, b))
            assert image == (1, 1, 1, 1, width + ca, width + cb)
    assert cube_evaluate("XY", (2, 2)) == (0, 1)
    assert cube_evaluate("YX", (2, 2)) == (1, 0)
    levels = []
    for m in range(5):
        words, undecided, witness_hist = [], [], [0] * len(offsets)
        for letters in itertools.product(SYMBOLS, repeat=m):
            word = "".join(letters)
            universal = derives_identity(word)
            witness = next((n for n, point in enumerate(offsets)
                            if cube_evaluate(word, point) != point), None)
            if witness is None:
                if universal:
                    words.append(word)
                else:
                    undecided.append(word)
            else:
                assert not universal
                witness_hist[witness] += 1
        levels.append(dict(m=m, returns=words, unknown=undecided,
                           witness_hist=witness_hist, tested=4**m))
    return dict(s=s, levels=levels)


def binomial_carry(digits, width, chunks, candidate):
    """Flatten the guessed start carries when the full rank is supplied."""
    axes = len(digits)
    t = 0
    starts = []
    limit = 2 * (2**axes - 1) + 1
    for d in range(axes * chunks):
        starts.append(t)
        coeffs = []
        const = 0
        for k, z in enumerate(reversed(digits)):
            for ell in range(k + 1):
                a = d - chunks * ell
                if 0 <= a < chunks:
                    c = math.comb(k, ell) * (-1)**(k - ell)
                    coeffs.append((c, z >> (a * width)))
                    if a == 0:
                        const -= c
        for p in range(width):
            lp = sum(c * ((z >> p) & 1) for c, z in coeffs)
            lp += const if p == 0 else 0
            lp -= (candidate >> (d * width + p)) & 1
            total = t + lp
            if total % 2:
                return False, starts
            t = total // 2
            assert abs(t) <= limit
    return t == 0, starts


def check_carries(width, chunks, axes, tuples, surrogate):
    side = 2**(width * chunks) - 1
    count, max_carry = 0, 0
    for digits in tuples:
        r = horner_rank(digits, side)
        assert r < 2**(axes * chunks * width)
        valid, starts = binomial_carry(digits, width, chunks, r)
        assert valid
        max_carry = max(max_carry, *(abs(x) for x in starts))
        count += 1
    digits = (side,) * axes
    r = horner_rank(digits, side)
    assert r == side**axes - 1
    for bit in range(axes * chunks * width):
        assert not binomial_carry(digits, width, chunks, r ^ (1 << bit))[0]
    return dict(kind="surrogate" if surrogate else "K144",
                width=width, chunks=chunks, other_axes=axes, tuples=count,
                corrupt_bits=axes * chunks * width, max_start_carry=max_carry)


def direct_checks(s):
    t = 1 << s
    side = t**3 - 1
    for kind, expected in (("I", 1), ("A", 2), ("B", t // 2)):
        word = (3, 0, 1, kind)
        u = (1, 1, 1, t, 1, 1)
        v = apply_gate(s, word, u)
        assert v[3] == t + expected and apply_gate(s, word, v) == u
    # All rows of maximum-rank action must match independent Horner numerics.
    digits = (side,) * 5
    rows = [(side**5 - 1) >> (s * i) for i in range(s)]
    vector = t - 1
    desired = sum(((v & vector).bit_count() % 2) << i for i, v in enumerate(rows))
    u = (*digits, t * vector)
    assert apply_gate(s, (5, 0, 1, "G"), u)[5] == t * vector + desired
    for last, expected in ((1, 0), (2, 1)):
        u = (t, 1, 1, 1, 1, last)
        assert apply_gate(s, (0, 0, 1, "G"), u)[0] == t + expected
    u = (0, 1, 1, 1, 1, t)
    assert apply_gate(s, (5, 0, 1, "G"), u) == u
    return [digits, (1,) * 5, (1, 1, 1, 1, 2),
            (1, t - 1, t, t + 1, side), (side, 1, t, side, 2)]


def main():
    cubes, carry = [], []
    for args in ((2, 2, 3), (3, 1, 3)):
        width, chunks, axes = args
        side = 2**(width * chunks) - 1
        digits = itertools.product(range(1, side + 1), repeat=axes)
        carry.append(check_carries(*args, digits, True))
    for s in (15, 16, 31):
        cubes.append(classify(s))
        carry.append(check_carries(s, 3, 5, direct_checks(s), False))
    complete = all([len(level["returns"]) for level in cube["levels"]] ==
                   [1, 0, 4, 0, 34] and not any(level["unknown"] for level in cube["levels"])
                   for cube in cubes)
    print(json.dumps(dict(python=sys.version, seed=None, complete=complete,
                          source_sha256=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
                          reference_alphabet=SYMBOLS, cube=cubes, carry=carry), indent=2))
    if not complete:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
