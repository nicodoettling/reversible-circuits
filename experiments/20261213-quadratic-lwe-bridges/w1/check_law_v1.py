"""L1/E1 exact finite diagnostics. See w1 plan and evidence for scope."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
from random import Random
import json
import platform
import sys

import c1_exact_v1 as exact
import c1_law_v1 as law
from literal_v1 import Data, clock_image, data_image


def digest(obj):
    return sha256(repr(obj).encode()).hexdigest()


def emit(payload):
    root = Path(__file__).parent
    target = root / sys.argv[1]
    if target.parent != root or target.suffix != ".json" or target.exists():
        raise ValueError("use a new JSON filename in the script directory")
    record = {
        "python": platform.python_version(),
        "programs": {name: sha256((root / name).read_bytes()).hexdigest()
                     for name in sorted({Path(__file__).name, Path(sys.argv[0]).name,
                                         "c1_law_v1.py", "c1_exact_v1.py", "literal_v1.py"})},
        "data": payload,
    }
    tmp = target.with_suffix(".json.tmp")
    with tmp.open("x", encoding="utf-8") as file:
        json.dump(record, file, indent=2, sort_keys=True)
        file.write("\n")
    tmp.replace(target)
    print(target.name, sha256(target.read_bytes()).hexdigest())


class Source:
    """Bound even expected-time routines during diagnostic draws."""

    def __init__(self, seed):
        self.bits = Random(seed).getrandbits
        self.used = 0

    def __call__(self, width):
        self.used += width
        if width < 1 or self.used > 20_000_000:
            raise RuntimeError("diagnostic source guard")
        return self.bits(width)


def cp1():
    # Integrate out oracle positions other than x. They never affect the events.
    traces = [(name, b, weight) for b in (0, 1)
              for name, weight in (("A", F(21, 2200)), ("C", F(1, 11)))]
    traces.append(("D", None, F(879, 1100)))
    total = sum(m for _, _, m in traces)
    assert total == 1
    surviving = [(name, b, x, m/2) for name, b, m in traces
                 for x in (0, 1) if name != "C" or b == x]
    normalizer = sum(m for _, _, _, m in surviving)
    assert normalizer == F(10, 11)
    def prob(test):
        return sum(m for name, b, x, m in surviving if test(name, b, x))/normalizer
    pa = prob(lambda name, b, x: name == "A" and b == 0)
    pc = prob(lambda name, b, x: name == "C" and b == 0)
    pd = prob(lambda name, b, x: name == "D")
    assert (pa, pc, pd) == (F(21, 2000), F(1, 20), F(879, 1000))
    x_inc, e_inc, f_inc = 2*pc, pa+pc, pa
    assert max(x_inc, e_inc, f_inc) == F(1, 10)
    hits = prob(lambda name, b, x: name == "A" and b == x)
    after = hits / prob(lambda name, b, x: b == x)
    assert hits == F(21, 2000) > F(1, 100) and after == F(21, 221)
    return dict(posterior=list(map(str, (pa, pc, pd))),
                incidences=list(map(str, (x_inc, e_inc, f_inc))),
                matching=str(hits), after=str(after), false_product="1/100")


def clock():
    m = law.Model(1, 1, 2)
    zero = (0,)*7
    accepted = []
    for row in product(range(7), repeat=7):
        direct = clock_image(row, zero) == zero
        assert direct == law.clock_ok(m, row)
        if direct:
            accepted.append(row)
    assert accepted == [law.complete(m, 1, j, ()) for j in range(7)]
    for length in range(23):
        if length % 7:
            try:
                law.sample(1, lambda width: 0, length)
            except ValueError:
                pass
            else:
                raise AssertionError("accepted impossible length")
            assert law.weight(m, (0,)*length) == 0
            e0 = (1,) + zero[1:]
            assert clock_image((0,)*length, zero) != clock_image((0,)*length, e0)
            a, b = (clock_image((0,)*length, z) for z in (e0, zero))
            assert tuple((x-y) % 7 for x, y in zip(a, b)) != e0
        else:
            assert law.endpoint(m, law.fallback(m, length//7)) == law.endpoint(m, ())
    assert law.sample(1, lambda width: 0, 0) == ()
    assert exact.exact(1, lambda width: 0, 0) == ()
    assert law.weight(m, ()) == 1
    return dict(checked=7**7, clock_schedules=accepted, lengths=list(range(23)))


def points(q, table):
    m = law.Model(1, 1, q)
    clock_tests = [(0,)*7, tuple(range(7)), (6,)*7,
                   *((0,)*j + (1,) + (0,)*(6-j) for j in range(7))]
    checked = 0
    for i, c in product(range(7), range(q)):
        for t in clock_tests:
            for u, z, v in table.points:
                pt = t, (u,), (z,), v
                a, b, d = data_image(i, c, u, z, v, q)
                out = law.act(m, (i, c), pt)
                assert out == (clock_image((i,), t), (a,), (b,), d)
                assert law.act(m, (i, c), out, True) == pt
                checked += 1
        for pos in range(7):
            t = (0,)*pos + (7,) + (0,)*(6-pos)
            pt = t, (1,), (1,), 1
            assert law.act(m, (i, c), pt) == law.act(m, (i, c), pt, True) == pt
    assert table.evaluate(((2, 1), (3, 1))) != table.evaluate(((3, 1), (2, 1)))
    positive = tuple(zip((2, 3, 4, 5), (1,)*4))
    negative = tuple(zip((3, 2, 5, 4), (1,)*4))
    assert law.endpoint(m, positive)[-1] == 1
    assert law.endpoint(m, negative)[-1] == q-1
    assert table.elements[table.evaluate(positive)][0] == 1
    assert table.elements[table.evaluate(negative)][0] == q-1
    return dict(q=q, valid_point_tests=checked, invalid_point_tests=7*7*q,
                group_data_permutations=len(table.elements))


def one_turn(q, table=None):
    m = law.Model(1, 1, q)
    words, mid = set(), []
    for j in range(7):
        row = tuple((j+i) % 7 for i in range(7))
        direct = (set(table.returns(row)) if table is not None else
                  {tuple(zip(row, (vals[i] for i in row)))
                   for a, b, x in product(range(q), repeat=3)
                   for vals in [(a, a, b, x, b, x, b*x % q)]})
        decoded = {law.word_from_free(m, row, digits) for digits in product(range(q), repeat=3)}
        assert decoded == direct and len(decoded) == law.weight(m, row) == q**3
        assert not words.intersection(decoded)
        words.update(decoded)
        if table is not None:
            for cut, counts in enumerate(table.cuts(row)):
                hist = Counter(table.evaluate(word[:cut]) for word in direct)
                assert hist == counts and sum(counts.values()) == q**3
                if cut == 3:
                    mid.append([len(counts), min(counts.values()), max(counts.values())])
    tapes = Counter()
    for digit in range(8):
        for abc in product(range(q), repeat=3):
            values = iter((digit,) + abc)
            word = law.statistical(m, 1, lambda width: next(values))
            assert law.endpoint(m, word) == law.endpoint(m, ())
            tapes[word] += 1
    assert set(tapes) == words and len(words) == 7*q**3
    assert tapes[law.fallback(m, 1)] == 1 + q**3
    tv = sum(abs(F(count, 8*q**3)-F(1, len(words))) for count in tapes.values())/2
    assert tv == (1-F(1, len(words)))/8
    return dict(q=q, words=len(words), count_tapes=sum(tapes.values()),
                exhausted=q**3, strict_tv=str(tv), data_cut_3=mid)


def fixtures(r):
    # Deterministic subfamilies. The separate two-turn run covers all schedules.
    m = law.Model(1, 1, 2)
    samples = {}
    bases = {tuple((h+j) % 7 for j in range(7)) for h in range(7)}
    bases.update(tuple(x if j % 2 == 0 else y for j in range(7))
                 for x in range(7) for y in range(7))
    for base in sorted(bases):
        for j in range(7):
            row = law.complete(m, r, j, base*(r-1))
            signature = (len(law.classes(m, row)), int(6 in row), law.rank(m, row))
            samples.setdefault(signature, row)
    assert any(not y and dim for _, y, dim in samples)
    assert any(y for _, y, _ in samples)
    assert any(not y and not dim for _, y, dim in samples)
    return tuple(samples[key] for key in sorted(samples))


def multi(table, r):
    m = law.Model(1, 1, table.q)
    records = []
    for indices in fixtures(r):
        direct_clock = clock_image(indices, (0,)*7)
        assert direct_clock == (0,)*7 and law.clock_ok(m, indices)
        cuts = tuple(table.cuts(indices))
        count = law.weight(m, indices)
        assert all(sum(hist.values()) == count for hist in cuts)
        assert table.fibers(indices)[0] == count
        labels = law.classes(m, indices)
        if table.q == 2 and r == 2:
            direct = set(table.returns(indices))
            decoded = set()
            for v in product(range(2), repeat=len(indices)-len(labels)):
                word = law.fill(m, indices, v)
                if 6 in indices or law.endpoint(m, word)[-1] == 0:
                    decoded.add(word)
            assert direct == decoded and len(direct) == count
            for cut, hist in enumerate(cuts):
                assert Counter(table.evaluate(w[:cut]) for w in direct) == hist
        for offset in range(len(indices)):
            rotated = indices[offset:] + indices[:offset]
            assert law.weight(m, rotated) == count
        records.append(dict(row=indices, d=len(labels), Y=6 in indices,
                            rho=law.rank(m, indices), W=count,
                            cut_fingerprint=digest([sorted(hist.items()) for hist in cuts])))
    return dict(q=m.q, r=r, records=records)


def masks():
    m = law.Model(1, 1, 2)
    all_masks = set()
    for value in range(16):
        all_masks.add(frozenset(exact.exclude(m, 1, value)))
    assert len(all_masks) == 16
    results = []
    for r in (1, 2, 3):
        prefix = 0
        seen = set()
        for u, v, mass in exact.masks(m, r):
            if mass:
                c = comb(m.M - 1, u)
                for digit in range(c):
                    block = exact.exclude(m, r, prefix + digit)
                    assert int(("Y", 0) in block) == v and len(block) == u+v
                    seen.add(frozenset(block))
                assert frozenset(exact.exclude(m, r, prefix+mass-1)) in seen
            prefix += mass
        assert len(seen) == (16 if r == 1 else 15)
        assert prefix == sum((7 - sum(1 if key[0] == "Y" else 2 for key in block))
                             ** ((r-1)*7) for block in all_masks)
        results.append(dict(r=r, Z=prefix, positive_masks=len(seen)))
    for stop in range(2, 18):
        w = (stop - 1).bit_length()
        for x in range(stop):
            tape = iter((*range(stop, 1 << w), x))
            assert exact.uniform(stop, lambda width: next(tape)) == x
    return results

def programs():
    result = []
    for k in (1, 2):
        m = law.Model.at(k)
        assert m.n == (m.N - 1).bit_length()
        assert m.L % m.p == 0 and m.n*m.n <= m.L < m.n*m.n + m.p
        r = m.L//m.p
        fixed = law.fallback(m, r)
        for width_value in (lambda w: 0, lambda w: (1 << w)-1):
            word = law.sample(k, width_value)
            assert len(word) == m.L and law.endpoint(m, word) == law.endpoint(m, ())
        assert law.sample(k, lambda w: (1 << w)-1) == fixed
        assert law.statistical(m, r, lambda w: 0, cap=0) == fixed
        attempts = 1 + (r-1)*m.p
        for rejected in (0, attempts//2, attempts-1):
            supplied = iter([0]*rejected + [m.p]*k)
            assert law.sample(k, lambda w: next(supplied)) == fixed
        for seed in (1907, 52013):
            for mode in ("strict", "cap40", "exact", "valid_digits"):
                src = Source(seed)
                if mode == "strict":
                    word = law.sample(k, src)
                elif mode == "cap40":
                    word = law.statistical(m, r, src, cap=40)
                elif mode == "valid_digits":
                    # Intentionally restricted tape, used for correctness alone.
                    def valid(width):
                        return src(width) % m.p if width != m.w else src(width)
                    word = law.sample(k, valid)
                else:
                    word = exact.exact(k, src)
                assert len(word) == m.L and law.endpoint(m, word) == law.endpoint(m, ())
                if mode != "strict":
                    assert word != fixed
                result.append(dict(k=k, n=m.n, L=m.L, r=r, mode=mode, seed=seed, bits=src.used,
                                   fallback_word=word == fixed, sha256=digest(word)))
    return result


def composite():
    m = law.Model(2, 1, 4)
    assert m.p == 9
    checks = Counter()
    for r in (2, 3, 9):
        for first, second, j in product(range(m.p), repeat=3):
            free = (first,)*m.p + (second,)*((r-2)*m.p)
            row = law.complete(m, r, j, free)
            assert law.clock_ok(m, row)
            assert law.weight(m, row) >= m.q**(len(row)-m.M)
            word = law.fill(m, row, (0 for _ in row))
            assert law.endpoint(m, word) == law.endpoint(m, ())
            checks[str(r)] += 1
    return checks


def short_exact():
    m = law.Model(1, 1, 2)
    raw = []
    for seed in (1907, 52013):
        for r in (0, 1, 2, 3, 7):
            src = Source(seed)
            seen = set()
            for _ in range(32):
                word = exact.exact_turns(m, r, src)
                seen.add(word)
                assert len(word) == r*m.p and law.endpoint(m, word) == law.endpoint(m, ())
            raw.append(dict(seed=seed, r=r, bits=src.used, distinct=len(seen)))
    source = Source(1907)
    statuses = Counter()
    for _ in range(1000):
        word = exact.trial(m, 2, source)
        if word is None:
            statuses["reject"] += 1
            continue
        assert law.endpoint(m, word) == law.endpoint(m, ())
        indices = tuple(i for i, c in word)
        if 6 in indices:
            statuses["has_Y"] += 1
        else:
            statuses["no_Y"] += 1
    assert min(statuses["reject"], statuses["has_Y"], statuses["no_Y"]) > 0
    return dict(draws=raw, first_thousand=statuses)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    tables = [Data(2), Data(4)]
    emit(dict(cp1=cp1(), clock=clock(), points=[points(t.q, t) for t in tables],
              one=[one_turn(t.q, t) for t in tables] + [one_turn(16)],
              multi=[multi(t, r) for t in tables for r in (2, 3)],
              masks=masks(), composite=composite(), short_exact=short_exact(),
              programs=programs()))
