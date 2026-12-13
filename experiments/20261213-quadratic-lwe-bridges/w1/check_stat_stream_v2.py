"""O1 v2 bounded checks. J016 tape correction in checkpoint-04.md."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
import json
import platform
import sys

import c1_law_v1 as core
import c1_stat_stream_v1 as stream


def fixture():
    # p=9. Two ordinary A classes, and a single B and X coordinate.
    m = core.Model(k=2, a=1, q=4)
    turns = 5
    rows = [(i, i, 4, 5, 6, 7, 8, 4, 5) for i in range(4)]
    rows.append((0, 1, 2, 3, 8, 5, 6, 7, 4))
    target = tuple(sum(col) % m.p for col in zip(*rows, strict=True))
    free = tuple(i for row in rows[:-1] for i in row)
    summary = stream._summarize(m, turns, target, iter(free).__next__, 4*m.p)
    assert summary is not None
    assert summary.last_a == (38, 39)
    assert target[:2] == (6, 7)
    assert len(summary.other) == 33 and len(summary.fixed) == 35
    for pos in range(turns*m.p):
        if pos % m.p in (0, 1):
            assert pos not in summary.fixed
            assert tuple(stream._allowed(m, summary, pos)) == (0, 1, 2, 3)
        else:
            assert summary.fixed[pos] == rows[pos//m.p][pos % m.p]
    return m, target, free, summary


def exact_columns():
    m, target, free, summary = fixture()
    b = 5*(m.p-1).bit_length()
    params = tuple(stream._moduli(b))
    results = []
    for j in (0, 1):
        choices = [x for x in product(range(4), repeat=5) if sum(x) % m.p == target[j]]
        # Direct literal candidate sets conditional on each prefix.
        all_counts = [Counter(x[:i] for x in choices) for i in range(6)]
        tests = transitions = 0
        for h in range(6):
            pos = h*m.p + j
            for z in range(m.p):
                ref = sum(sum(x) % m.p == z for x in product(range(4), repeat=5-h))
                assert stream._ways(m, summary, params, pos, z) == ref
                tests += 1
        for actual in choices:
            pr = F(1)
            for i in range(5):
                a, b0 = all_counts[i][actual[:i]], all_counts[i+1][actual[:i+1]]
                pr *= F(b0, a)
            assert pr == F(1, len(choices))
        # For each possible first slot, compare every dyadic tape at low
        # precision with an explicit grid projection of the direct completions.
        ctr = Counter()
        for d in range(256):
            result = stream._choose(m, summary, params, j, target[j], 8, lambda width: d)
            assert result == choices[(d*len(choices))//256][0]
            ctr[result] += 1
            transitions += 1
        direct = Counter(item[0] for item in choices)
        tv = sum(abs(F(ctr[i], 256)-F(direct[i], len(choices))) for i in range(4))/2
        assert tv <= F(len(choices), 256)
        assert len(set(direct.values())) > 1
        results.append(dict(column=j, target=target[j], ways=len(choices),
                            first_counts=dict(direct), grid_counts=dict(ctr),
                            grid_tv=str(tv), exact_count_checks=tests, transitions=transitions))
    assert results[0]["ways"] == 136 and results[1]["ways"] == 155
    return dict(columns=results, moduli=params, product_size=136*155)


def restriction():
    # Ensure sign and last-incidence restrictions eliminate unavailable classes.
    m, _, _, _ = fixture()
    final = (0, 4, 5, 8, 3, 5, 4, 5, 6)
    row0 = (0, 1, 8, 2, 3, 3, 0, 0, 0)
    target = tuple((x+y) % 9 for x,y in zip(row0, final))
    summary = stream._summarize(m, 2, target, iter(row0).__next__, 36)
    assert summary.last_a == (9, 13)
    # Construct a second summary with a free A slot strictly after class 0.
    final2 = (0, 4, 5, 8, 3, 5, 1, 5, 6)
    target2 = tuple((x+y) % 9 for x,y in zip(row0, final2))
    summary2 = stream._summarize(m, 2, target2, iter(row0).__next__, 36)
    assert summary2.last_a == (9, 15)
    assert 13 not in summary2.fixed
    assert tuple(stream._allowed(m, summary2, 13)) == (1, 3)
    assert tuple(stream._allowed(m, summary2, 1)) == (0, 1, 2, 3)
    choices = []
    for i, j in product(range(4), repeat=2):
        if (i+j) % 9 != target2[4]:
            continue
        proposed = list(row0)
        proposed[4] = i
        candidate = stream._summarize(m, 2, target2, iter(proposed).__next__, 36)
        if candidate == summary2:
            choices.append((i,j))
    count = stream._ways(m, summary2, tuple(stream._moduli(8)), 4, target2[4])
    assert len(choices) == count
    return dict(target=target2, allowed_at_13=[1,3], column_4_pairs=choices)


def reconstruction():
    checks = []
    m = core.Model(2, 1, 4)
    for turns in (2, 5, 17, 33):
        last_a = (turns*m.p-2, turns*m.p-1)
        fixed = {last_a[0]: 0, last_a[1]: 1, 1: 4, 2: 5, 3: 8}
        summary = stream._Summary(turns*m.p, last_a, fixed, {1:4, 2:5, 3:8})
        bits = turns*(m.p-1).bit_length()
        moduli = tuple(stream._moduli(bits))
        multiplier = 1
        for modulus in moduli:
            assert gcd(multiplier, modulus) == 1
            multiplier *= modulus
        assert multiplier > 1 << bits
        # Explicit integer recursion in the reverse convolution convention.
        dp = [1]+[0]*8
        for _ in range(turns):
            dp = [sum(dp[(s-i) % 9] for i in range(4)) for s in range(9)]
        computed = [stream._ways(m, summary, moduli, 0, z) for z in range(9)]
        assert computed == dp and sum(dp) == 4**turns
        checks.append(dict(turns=turns, moduli=moduli, max_count=max(dp),
                           product_bits=multiplier.bit_length()))
    return checks


def direct_data(word, point, q):
    # Independent p=9 action in reverse order.
    left, right, z, v = point
    for i, c in reversed(word):
        if i == 0:
            left += c
        elif i == 1:
            right += c
        elif i == 2:
            left -= c
        elif i == 3:
            right -= c
        elif i == 4:
            v += c*z
        elif i == 5:
            z += c
        elif i == 6:
            v -= c*z
        elif i == 7:
            z -= c
        elif i == 8:
            v -= c
        else:
            raise AssertionError("bad tag")
    return left % q, right % q, z % q, v % q


def direct_clock(word, t):
    for i, _ in reversed(word):
        t = ((t[-1]+i) % 9, (t[0]-i-1) % 9) + t[1:-1]
    return t


def forced():
    m, target, free, summary = fixture()
    J, r = 0, 7
    first = tuple(range(9))
    first_c = (3, 0, 2, 0, 1, 1, 0, 0, 0)
    out = []
    for name in ("normal", "missing", "overflow"):
        if name == "normal":
            residual = target
            proposed = free
        elif name == "missing":
            residual = (0,)*9
            proposed = (0,)*36
        else:
            # All classes present, but already 4p non-A tags before last row.
            residual = tuple((4*8+j) % 9 for j in range(9))
            proposed = (8,)*36
        second = tuple((J+r*j-first[j]-residual[j]) % 9 for j in range(9))
        prefix = tuple(zip(first, first_c)) + tuple((i, 0) for i in second)
        assert core.endpoint(m, prefix)[-1] == 1
        ta = stream._summarize(m, 5, residual, iter(proposed).__next__, 36)
        assert bool(ta) == (name == "normal")
        if name == "overflow":
            assert stream._summarize(m, 5, residual, iter(proposed).__next__, 45)
        for mode in ("zero", "max", 1009, 1019):
            prec = m.k + (r*m.p).bit_length() + 8
            width = (m.p-1).bit_length() + prec
            requests = [(width, J)]
            for i,c in prefix:
                requests.extend(((width,i),(m.w,c)))
            requests.extend((width,i) for i in proposed)
            script = iter(requests)
            rng = Random(mode if type(mode) is int else 0)
            extra = []
            def take(w):
                record = next(script, None)
                if record is not None:
                    bits, val = record
                    assert bits == w
                    return val
                extra.append(w)
                if mode == "zero":
                    return 0
                if mode == "max":
                    return (1 << w)-1
                return rng.getrandbits(w)
            word = tuple(stream._stream(m, r, take))
            assert next(script, None) is None
            assert len(word) == r*m.p and word[:18] == prefix
            assert core.endpoint(m, word) == core.endpoint(m, ())
            for point in product(range(4), repeat=4):
                assert direct_data(word, point, 4) == point
            for z in range(10):
                t = tuple(int(i == z) for i in range(9))
                assert direct_clock(word, t) == t
            tail = word[18:]
            if name == "normal":
                observed = tuple(i for i, _ in tail)
                obtained = stream._summarize(m, 5, residual, iter(observed).__next__, 36)
                assert obtained == summary
                assert extra == [m.w]*30 + [20+prec, m.w]*10
            else:
                assert not extra
                assert tuple(c for _, c in tail[:9]) == (3,0,0,0,3,3,0,0,1)
            out.append(dict(mode=mode, reason=name, extra=sum(extra),
                            digest=sha256(bytes(i*4+c for i,c in word)).hexdigest()))
    return out


def minimal():
    m = core.Model(1,1,2)
    assert tuple(stream._stream(m,0,lambda width: 0)) == ()
    words = set()
    for digit in range(7):
        for abc in product(range(2),repeat=3):
            pair = []
            for rank in (0, (1 << 15)-1):
                values = iter(zip((15,1,1,15,1),
                                  (digit,abc[0],abc[1],rank,abc[2]), strict=True))
                def take(width):
                    width0, val = next(values)
                    assert width == width0
                    return val
                word = tuple(stream._stream(m, 1, take))
                assert next(values, None) is None
                assert core.endpoint(m, word) == core.endpoint(m, ())
                words.add(word)
                pair.append(word)
            assert pair[0] == pair[1]
    assert len(words) == 56
    candidates = []
    for L in range(15):
        if L % 7:
            try:
                stream.sample(1, lambda w: 0, length=L)
            except ValueError:
                candidates.append(L)
            else:
                raise AssertionError("impossible length accepted")
        else:
            assert len(tuple(stream.sample(1, lambda w: 0, length=L))) == L
    return dict(words=len(words), rejected=candidates, draw_widths=[15,1,1,15,1],
                extreme_rank_checks=2*len(words))


def production():
    examples = []
    for k in (1, 2):
        m = core.Model.at(k)
        for L in (m.p, 2*m.p, m.L):
            r = L//m.p
            t = min(r,1+k.bit_length()**2)
            for mode in ("zero", "max", 1009, 1019):
                rng = Random(mode if type(mode) is int else 0)
                used = Counter()
                def take(width):
                    used[width] += 1
                    if mode == "zero":
                        return 0
                    if mode == "max":
                        return (1 << width)-1
                    return rng.getrandbits(width)
                word = tuple(stream.sample(k, take, length=None if L == m.L else L))
                assert len(word) == L and core.endpoint(m, word) == core.endpoint(m, ())
                u = (m.p-1).bit_length()
                precision = k + L.bit_length()+8
                controls = 1+L-m.p
                if t == 1:
                    assert used[m.w] == m.p-m.M
                    # At t=1, rank and digit requests have the same width.
                    assert used[u+precision] == controls + m.a*m.k
                    assert len(used) == 2
                else:
                    assert used[u+precision] == controls
                    assert used[m.w] in (L-m.M, L-t*m.p)
                total = sum(w*n for w,n in used.items())
                assert total <= controls*(u+precision)+wbits(m,L,t,precision)
                examples.append(dict(k=k, L=L, t=t, mode=mode, bits=total,
                                     frequencies=dict(used), normal=(used[m.w] == L-m.M),
                                     digest=sha256(repr(word).encode()).hexdigest()))
    return examples


def wbits(m,L,t,precision):
    return (L-m.M)*m.w + t*m.p*(t*(m.p-1).bit_length()+precision)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions")
    root = Path(__file__).resolve().parent
    result = root / sys.argv[1]
    if result.parent != root or result.suffix != ".json" or result.exists():
        raise ValueError("use a new JSON filename in this script's directory")
    sources = (Path(__file__).name, "c1_law_v1.py", "c1_stat_stream_v1.py", "freeze-stream-01.md")
    raw = dict(source={name:sha256((root/name).read_bytes()).hexdigest() for name in sources},
               python=platform.python_version(), seeds=[1009,1019],
               minimal=minimal(), columns=exact_columns(), restriction=restriction(),
               crt=reconstruction(), forced=forced(), production=production())
    temp = result.with_suffix(".json.tmp")
    with temp.open("x", encoding="utf-8") as file:
        json.dump(raw, file, indent=2, sort_keys=True)
        file.write("\n")
    temp.replace(result)
    print(result.name, sha256(result.read_bytes()).hexdigest())

