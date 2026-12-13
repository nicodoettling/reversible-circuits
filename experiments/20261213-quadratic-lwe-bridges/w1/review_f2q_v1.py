"""Additional independent finite audits for F2Q-R, H, window and carry checks."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import platform
import sys

HERE = Path(__file__).resolve().parent
W2 = HERE.parent / "w2"
sys.path.insert(0, str(W2))
import stream_f2q_v1 as w


def marginals(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for tail in marginals(n-i, k-1):
                yield (i,) + tail


def state_bounds():
    # Component weight p=h/(4K), marginals with denominator d.
    tests, old_fails = 0, 0
    d = 6
    scale = 4*d*d
    for K in (2, 3, 4):
        for mu in marginals(d, K):
            for nu in marginals(d, K):
                for h in range(4*K + 1):
                    overlap = sum(min(scale, h*a*b) for a, b in zip(mu, nu))
                    assert 0 <= overlap <= h*d*d
                    for j in range(1, 6):
                        assert (2*j+1)*overlap <= h*d*d + j*(j+1)*scale
                        tests += 1
                    old_fails += int(overlap > scale)
    # A single state on 3 of 8 endpoints. W2's +delta counterexample.
    old = (3, 3, 2)
    tv = 1 - sum(min(F(num*num, 64), F(1, 8)) for num in old)
    assert tv == F(11, 16) and tv+F(2, 8) < 1
    examples = []
    # Selected component has mass b^2/K on a b-by-b uniform square,
    # others each hold 1/K perfectly matched on distinct unused endpoints.
    for K in (8, 16, 2**49):
        for b in (2, 4):
            if b*b > K:
                continue
            p = F(b*b, K)
            delta = 1 - ((1-p) + F(b, K))
            if b == 2:
                assert p == F(1, K) + 3*delta/2
            if b == 4:
                assert p > F(2, K) + delta
            for j in range(1, 6):
                assert p <= F(j+1, 2*K) + delta*(1+F(1, 2*j))
            examples.append(dict(K=K, b=b, p=str(p), delta=str(delta)))
    return dict(checks=tests, single_loss_component_fails=old_fails,
                previous_tv=str(tv), examples=examples)


def gate(letter, point, q):
    # Direct coordinate rule from the statement, independent of w.act.
    u, bit = letter
    rotated = point[-1:] + point[:-1]
    return tuple(((-1)**bit * value + (u if i == 0 else 0)) % q
                 for i, value in enumerate(rotated))


def product_image(word, point, q):
    for letter in reversed(word):
        point = gate(letter, point, q)
    return point


def rank_coin(rank, nbits):
    used = 0
    def take(width):
        nonlocal used
        out = (rank >> used) & ((1 << width) - 1)
        used += width
        assert used <= nbits
        return out
    def done():
        assert used == nbits
    return take, done


def windows(d, turns):
    L, q = d*turns, 4
    identity_points = [(0,)*d, (1,) + (0,)*(d-1)]
    bits = 2*(L-d) + L-1
    counts, midpoint = Counter(), Counter()
    seen = set()
    for rank in range(1 << bits):
        take, done = rank_coin(rank, bits)
        word = tuple(w._uniform(d, 2, turns, take))
        done()
        assert word not in seen
        seen.add(word)
        for start in range(L):
            shift = word[start:] + word[:start]
            for length in range(1, L+1):
                if all(product_image(shift[:length], x, q) == x for x in identity_points):
                    counts[start, length] += 1
        key = tuple(product_image(word[:L//2], x, q) for x in identity_points)
        midpoint[key] += 1
    for start in range(L):
        for length in range(1, L+1):
            expected = (1 << bits) if length == L else (
                (1 << bits)//(2*q**d) if length % d == 0 else 0)
            assert counts[start, length] == expected
    assert len(midpoint) == 2*q**d and len(set(midpoint.values())) == 1
    return dict(d=d, r=turns, tapes=len(seen), tested=len(seen)*L*L,
                midpoint_support=len(midpoint),
                count_by_length=[counts[0, j] for j in range(1, L+1)])


def calibrate():
    p = w.Parameters(k=1, m=1, w=2, bin_width=2, pairs=1, cap=1, turns=2)
    single = Counter()
    for rank in range(1 << 9):
        take, done = rank_coin(rank, 9)
        word = tuple(w._compressed(p, take))
        done()
        u = word[0][0]
        single[u] += 1
        assert all(product_image(word, (point,), 4) == (point,) for point in range(4))
    real, null = F(single[0], 1 << 9), F(1, 4)
    assert real != null
    signed = []
    aggregate = F(0)
    # r=1 contributes zero, tried counts r,Q run from one through four.
    for r in range(2, 5):
        for Q in range(1, 5):
            n = (r - 1)*Q
            values = [real**i * null**(n-i) for i in range(n+1)]
            if (r + Q) % 2:
                values = [1-v for v in values]
            delta = values[-1] - values[0]
            signed.append(delta)
            slot = sum(values[i+1]-values[i] for i in range(n))/16
            assert slot == delta/16
            pos, neg = values[-1]*(1-values[0]), values[0]*(1-values[-1])
            aggregate += (pos*slot-neg*slot)/16
    assert aggregate == sum(value*value for value in signed)/256
    assert aggregate > 0 and min(signed) < 0 < max(signed)
    return dict(single=list(single[i] for i in range(4)), trials=16, padding=16,
                calibrated=str(aggregate), signed=[str(x) for x in signed])


def mixed_carries():
    # k=2 production source, five turns. Force both signs within a column,
    # upper and lower modular wraps and overflow at non-identical boundaries.
    p = w.parameters(2, 80)
    word_tape, expected = [], [(0,)*p.d]
    summaries = []
    signs = []
    D, M, q = p.bin_width, p.modulus, p.q0
    for a in range(p.turns):
        if a+1 < p.turns:
            rows = [0, D-1, M-1, 0]
            rows = rows[a:] + rows[:a]
            cols = [1, 1, M-1, 0]
            for head in rows+cols:
                word_tape.extend(((6*p.w, head), (6*p.w, 0)))
            kept = [0]*p.m
            values, kept_signs, dropped = [], [], 0
            for i, g in enumerate(rows):
                for j, t in enumerate(cols):
                    value = g*t
                    e = (-1 if value % D == 0 else 1)
                    if j == 1 and i == 0:
                        e = 0
                    word_tape.extend([(1, int(e == 1)), (1, int(e == -1))]
                                     + [(1, 0)]*(2*p.pairs-2))
                    base = (value//D) % q
                    noisy = ((value+e)//D) % q
                    if noisy != base:
                        if kept[j] < p.cap:
                            kept_signs.append((noisy-base) % q)
                            kept[j] += 1
                            base = noisy
                        else:
                            dropped += 1
                    values.append(base)
            assert dropped and set(kept_signs) == {1, q-1}
            expected.append(tuple(values))
            summaries.append(dict(a=a, dropped=dropped, records=kept,
                                  positive=kept_signs.count(1), negative=kept_signs.count(q-1)))
        for j in range(p.d):
            if a*p.d+j < p.length-1:
                b = int((a*p.d+j) % 3 == 2)
                signs.append(b)
                word_tape.append((1, b))
    expected.append((0,)*p.d)
    signs.append(sum(signs) % 2)
    tape = iter(word_tape)
    def take(width):
        req, value = next(tape)
        assert req == width
        return value
    word = tuple(w.sample(2, take, length=80))
    assert next(tape, None) is None
    assert tuple(signs) == tuple(b for _, b in word)
    assert len(set(expected[1:-1])) > 1
    for t in range(p.length+1):
        a, j = divmod(t, p.d)
        endpoint = product_image(word[:t], (0,)*p.d, q)
        target = expected[a][:] if not j else expected[a+1][:j]+expected[a][j:]
        assert endpoint == target
    assert product_image(word, tuple(range(p.d)), q) == tuple(i % q for i in range(p.d))
    return dict(k=2, L=len(word), checked_prefixes=len(word)+1,
                summary=summaries, distinct_internal=len(set(expected[1:-1])),
                tape_bits=sum(width for width, _ in word_tape))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions")
    target = HERE / sys.argv[1]
    if target.parent != HERE or target.suffix != ".json" or target.exists():
        raise ValueError("use a new JSON filename in this script's directory")
    sources = [Path(__file__), HERE / "freeze-state-01.md", W2 / "freeze-f2q-01.md",
               W2 / "proof-f2q-01.md", W2 / "stream_f2q_v1.py"]
    payload = dict(python=platform.python_version(), sources={
        f.parent.name+"/"+f.name: sha256(f.read_bytes()).hexdigest() for f in sources},
        states=state_bounds(), windows=[windows(d, r) for d, r in ((1,4), (2,3), (3,2))],
        calibrated=calibrate(), mixed=mixed_carries())
    temp = target.with_suffix(".json.tmp")
    with temp.open("x", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, sort_keys=True)
        file.write("\n")
    temp.replace(target)
    print(target.name, sha256(target.read_bytes()).hexdigest())
