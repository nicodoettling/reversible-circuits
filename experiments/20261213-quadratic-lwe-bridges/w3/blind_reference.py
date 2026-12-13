"""Tiny, deterministic brute-force references. Run only under coordinator limits."""
import collections
import itertools
import json
import math
import operator
import os
import pathlib
import sys
import tempfile
from fractions import Fraction as F

Counter = collections.Counter
cart = itertools.product


class Clock:
    def __init__(self, b, a, q):
        self.b, self.a, self.q = b, a, q
        self.p = 2*b + 4*a + 1
        self.D = b + 2*a + 1
        self.labels = tuple(cart(range(self.p), range(q)))
        self.kind = [(name, j) for name, count in zip("VvSZszW", [b,b,a,a,a,a,1])
                     for j in range(count)]
        self.slice_size = self.p**(self.p-1) * q**self.D

    def clock(self, tags):
        """Apply literal actions from the right on zero."""
        p = self.p
        t = [0]*p
        for i in reversed(tags):
            t = t[-1:] + t[:-1]
            t[0] = (t[0] + i) % p
            t[1] = (t[1] - i - 1) % p
        return tuple(t)

    def data(self, word):
        """Apply primitive gates separately to zero and each z basis vector."""
        b, a, q = self.b, self.a, self.q
        ws = []
        for basis in range(-1, a):
            v, z, w = [0]*b, [int(j == basis) for j in range(a)], 0
            for i, c in reversed(word):
                if i < b:
                    v[i] += c
                elif i < 2*b:
                    v[i-b] -= c
                elif i < 2*b+a:
                    w += c*z[i-2*b]
                elif i < 2*b+2*a:
                    z[i-2*b-a] += c
                elif i < 2*b+3*a:
                    w -= c*z[i-2*b-2*a]
                elif i < 2*b+4*a:
                    z[i-2*b-3*a] -= c
                else:
                    w -= c
            if basis == -1:
                v0 = tuple(x % q for x in v)
                z0 = tuple(x % q for x in z)
            ws.append(w % q)
        return v0, tuple((y-ws[0]) % q for y in ws[1:]), z0, ws[0]

    def direct(self, word):
        return self.clock([i for i, c in word]), self.data(word)

    def formula(self, word):
        p, q = self.p, self.q
        t = [0]*p
        v, A, Z, W = [0]*self.b, [0]*self.a, [0]*self.a, 0
        for r, (i, c) in enumerate(word):
            t[r % p] += i
            t[(r+1) % p] -= i+1
            name, j = self.kind[i]
            if name in "vsz":
                c = -c
            if name in "Vv":
                v[j] += c
            elif name in "Ss":
                A[j] += c
            elif name in "Zz":
                Z[j] += c
                W += A[j]*c
            else:
                W -= c
        return (tuple(x % p for x in t),
                (tuple(x % q for x in v), tuple(x % q for x in A),
                 tuple(x % q for x in Z), W % q))

    def preimage_zero(self, data):
        v, A, Z, W = data
        neg = lambda vec: tuple(-x % self.q for x in vec)
        return neg(v), neg(A), neg(Z), (sum(map(operator.mul, A, Z))-W) % self.q

    def inverse(self, h, g):
        T, data = g
        return tuple(-T[(j+h) % self.p] % self.p for j in range(self.p)), self.preimage_zero(data)

    def identity(self, h, g):
        return h % self.p == 0 and g == self.direct(())

    def expected_count(self, h):
        if h == 0:
            return 1
        if h % self.p != 0:
            return 0
        if h == self.p:
            return self.p * self.q**(h-self.D)
        return None

    def check_iid(self, h, histogram):
        t = Counter()
        for (T, _), n in histogram.items():
            t[T] += n
        assert len(t) == self.p**min(self.p-1, h)
        assert len(set(t.values())) == 1
        if h < self.p:
            return
        rho = F(self.p-1, self.p)**(h-self.p)
        lo, hi = max(0, 1-self.D*rho), (1+(self.q-1)*rho)**self.D
        masses = [F(self.slice_size*n, len(self.labels)**h) for n in histogram.values()]
        if len(histogram) < self.slice_size:
            masses.append(F(0))
        assert lo <= min(masses) and max(masses) <= hi


class Signed:
    def __init__(self, d, q):
        self.d, self.q = d, q
        self.labels = tuple(cart(range(q), range(2)))
        assert q > 2

    def direct(self, word):
        """Compute actions on zero and e0 using the actual affine maps."""
        d, q = self.d, self.q
        points = []
        for start in range(2):
            x = [start] + [0]*(d-1)
            for u, b in reversed(word):
                x = x[-1:] + x[:-1]
                if b:
                    x = [-v for v in x]
                x[0] += u
            points.append(tuple(v % q for v in x))
        y, e = points
        j = len(word) % d
        delta = (e[j]-y[j]) % q
        assert delta in (1, q-1) and all(y[l] == e[l] for l in range(d) if l != j)
        return y, (1 if delta == 1 else -1)

    def formula(self, word):
        y, sign = [0]*self.d, 1
        for j, (u, b) in enumerate(word):
            y[j % self.d] += sign*u
            sign *= (-1)**b
        return tuple(x % self.q for x in y), sign

    def inverse(self, h, g):
        y, sign = g
        return tuple(-sign*y[(j+h) % self.d] % self.q for j in range(self.d)), sign

    def identity(self, h, g):
        return h % self.d == 0 and g == self.direct(())

    def expected_count(self, h):
        if h == 0:
            return 1
        return 0 if h % self.d else 2**(h-1)*self.q**(h-self.d)

    def check_iid(self, h, histogram):
        assert len(set(histogram.values())) == 1
        support = 1 if not h else 2*self.q**min(h, self.d)
        assert len(histogram) == support


def exhaustive(model, last):
    """All literal words including zero and impossible lengths."""
    histograms = []
    results = []
    for m in range(last+1):
        all_endpoints = Counter()
        ids = set()
        cuts = [Counter() for h in range(m+1)]
        for word in cart(model.labels, repeat=m):
            g = model.direct(word)
            assert g == model.formula(word)
            all_endpoints[g] += 1
            if model.identity(m, g):
                ids.add(word)
                for h in range(m+1):
                    cuts[h][model.direct(word[:h])] += 1
        model.check_iid(m, all_endpoints)
        histograms.append(all_endpoints)
        count = model.expected_count(m)
        if count is not None:
            assert count == len(ids)
        assert all(w[r:] + w[:r] in ids for w in ids for r in range(m))
        reversed_bad = sum(w[::-1] not in ids for w in ids)
        cut_profiles = []
        for h, counts in enumerate(cuts):
            recomputed = Counter()
            # At infeasible m, matching translation/sign alone is insufficient.
            period = model.p if isinstance(model, Clock) else model.d
            if m % period == 0:
                for g, n in histograms[h].items():
                    r = histograms[m-h][model.inverse(h, g)]
                    if r:
                        recomputed[g] = n*r
            assert recomputed == counts
            if counts and isinstance(model, Signed) and 0 < h < m:
                e = min(h, model.d) + min(m-h, model.d) - model.d
                assert len(counts) == 2*model.q**e and len(set(counts.values())) == 1
            cut_profiles.append([len(counts), max(counts.values(), default=0)])
        results.append(dict(length=m, words=sum(all_endpoints.values()),
                            endpoints=len(all_endpoints), ids=len(ids),
                            bad_reversals=reversed_bad, cut_support_and_largest_count=cut_profiles))
    return results


def clockwise_seven():
    """At k=1, p=7, q=16, all identity words at one period by meet-in-middle."""
    c = Clock(1, 1, 16)
    p, q = c.p, c.q
    tag_fiber = [tags for tags in cart(range(p), repeat=p) if not any(c.clock(tags))]
    assert set(tag_fiber) == {tuple((r+t) % p for r in range(p)) for t in range(p)}
    ids = set()
    sizes = []
    for tags in tag_fiber:
        needed = collections.defaultdict(list)
        for coeffs in cart(range(q), repeat=3):
            prefix = tuple(zip(tags[:3], coeffs))
            needed[c.preimage_zero(c.data(prefix))].append(prefix)
        n = len(ids)
        for coeffs in cart(range(q), repeat=4):
            suffix = tuple(zip(tags[3:], coeffs))
            for prefix in needed.get(c.data(suffix), ()):
                word = prefix + suffix
                assert c.identity(p, c.direct(word)) and c.direct(word) == c.formula(word)
                ids.add(word)
        sizes.append(len(ids)-n)
    assert sizes == [q**(p-c.D)]*p and len(ids) == c.expected_count(p)
    assert all(w[r:]+w[:r] in ids for w in ids for r in range(p))
    assert all(w[::-1] not in ids for w in ids)
    cut_profiles = []
    for h in range(p+1):
        counts = Counter(c.direct(w[:h]) for w in ids)
        cut_profiles.append([len(counts), max(counts.values())])
    N = p**p * q**3
    n = (N-1).bit_length()
    m = p*((n*n+p-1)//p)
    assert (n, m) == (32, 1029)
    for tags in [(0,)*m, tuple(j % p for j in range(m))]:
        assert not any(c.clock(tags))
    return dict(p=p, q=q, length=p, checked_tag_words=p**p,
                coefficient_joins=p*(q**3+q**4), ids=len(ids), by_rotation=sizes,
                cut_support_and_largest_count=cut_profiles, scheduled_length=m,
                scheduled_constant_to_cyclic_weight_ratio=q**(c.D-1))


def missing_center():
    """Independent coefficient fibers on small words. Always test data zero."""
    cases = []
    for q, tags in [(4, (0,1,2,3)), (4, (0,2,1,3)),
                    (2, (0,1,2,3,0,0,1,2,3,3))]:
        c = Clock(0,1,q)
        d0 = c.data(())
        count = linear_ok = 0
        for coeffs in cart(range(q), repeat=len(tags)):
            word = tuple(zip(tags, coeffs))
            endpoint = c.direct(word)
            assert endpoint == c.formula(word)
            linear_ok += endpoint[1][:3] == d0[:3]
            count += endpoint[1] == d0
        clock_ok = len(tags) % c.p == 0 and not any(c.clock(tags))
        if len(tags) == 4:
            expected = sum(math.gcd(q, x) for x in range(q)) if tags[1] == 1 else q*q
            assert count == expected and not clock_ok
        else:
            assert clock_ok and 0 < count < linear_ok
        cases.append(dict(q=q, tags=tags, clock_ok=clock_ok,
                          zero_linear=linear_ok, zero_data=count))
    return cases


def signed_sixteen():
    """At k=2, all sign words at one period and single nonzero u probes."""
    f = Signed(16, 8)
    d, q = f.d, f.q
    ids, cut_signs = 0, [Counter() for h in range(d+1)]
    for bits in cart(range(2), repeat=d):
        word = tuple((0, bit) for bit in bits)
        g = f.direct(word)
        assert g == f.formula(word)
        if f.identity(d, g):
            ids += 1
            for h in range(d+1):
                cut_signs[h][sum(bits[:h]) % 2] += 1
    assert ids == f.expected_count(d)
    assert all(len(s) == 2 and len(set(s.values())) == 1 for s in cut_signs[1:-1])
    for j in range(d):
        for u in range(1, q):
            word = tuple((u if i == j else 0, i % 2) for i in range(d))
            assert f.direct(word) == f.formula(word) and not f.identity(d, f.direct(word))
    n = (q**d-1).bit_length()
    m = d*((n*n+d-1)//d)
    pair = tuple(((1 if i == 0 else -1 if i == d else 0) % q, int(i < 2)) for i in range(2*d))
    assert f.identity(2*d, f.direct(pair)) and not f.identity(2*d, f.direct(pair[::-1]))
    scheduled = pair*(m//(2*d))
    assert len(scheduled) == m and f.direct(scheduled) == f.formula(scheduled)
    assert f.identity(m, f.direct(scheduled))
    return dict(d=d, q=q, length=d, sign_words=2**d, zero_u_ids=ids,
                nonzero_probes=d*(q-1), scheduled_length=m, reversal_failure_at=2*d)


def cp_one():
    """CP-1 from mathematical-proof-audit. Enumerate prior traces and oracle bits."""
    branches = []
    for x, e0, e1, f0, f1 in cart(range(2), repeat=5):
        for tag, b, prior in [('D',None,F(879,1100))] + [
                (k,b,p) for b in range(2) for k,p in [('A',F(21,2200)), ('C',F(1,11))]]:
            if tag == 'C' and x != b:
                continue
            trace = set() if tag == 'D' else {('e',b), ('f',b) if tag == 'A' else ('x',None)}
            branches.append((prior/32, x, trace))
    z = sum(p for p,x,t in branches)
    assert z == F(10,11)
    def prob(event):
        return sum(p for p,x,t in branches if event(x,t))/z
    ix, ie, iff = [prob(lambda x,t: key in t) for key in [('x',None), ('e',0), ('f',0)]]
    assert (ix,ie,iff) == (F(1,10), F(121,2000), F(21,2000))
    first = prob(lambda x,t: ('e',x) in t)
    both = prob(lambda x,t: ('e',x) in t and ('f',x) in t)
    assert first == F(221,2000) and both == F(21,2000) > ix*ix and both/first < ix
    return dict(vk=str(z), incidence=list(map(str,[ix,ie,iff])), first=str(first),
                both=str(both), conditional=str(both/first), invalid_bound=str(ix*ix))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    if len(sys.argv) != 2:
        raise SystemExit("blind_reference.py FRESH_RESULT_NAME.json")
    out = pathlib.Path(sys.argv[1])
    if out.name != sys.argv[1] or out.suffix != '.json':
        raise ValueError("use a fresh bare name in the script directory")
    out = pathlib.Path(__file__).resolve().with_name(out.name)
    if out.exists():
        raise FileExistsError(out)
    result = {"python":sys.version, "seed":None, "command":sys.argv, "CP-1":cp_one(),
              "C1-b1-a0-q2":exhaustive(Clock(1,0,2), 6),
              "C1-b0-a1-q2":exhaustive(Clock(0,1,2), 5),
              "F2-d1-q4":exhaustive(Signed(1,4), 3),
              "F2-d2-q3":exhaustive(Signed(2,3), 6),
              "F2-d3-q3":exhaustive(Signed(3,3), 4),
              "C1-no-center":missing_center(), "C1-k1":clockwise_seven(),
              "F2-k2":signed_sixteen()}
    with tempfile.NamedTemporaryFile(mode="w", dir=out.parent, delete=False) as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    os.rename(f.name, out)
    print("ok", out.name)


if __name__ == "__main__":
    main()
