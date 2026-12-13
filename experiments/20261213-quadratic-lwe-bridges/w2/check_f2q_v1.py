"""Exact F2Q controls. Run with -B and a fresh result name in an authorized job."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import json
import random
import sys

from stream_f2q_v1 import Parameters, _compressed, _draw, _uniform, act, parameters, sample

ROOT = Path(__file__).resolve().parent
BASE = "4b5cb79bf83783255d84557a24dc89490fa559d1"
SEEDS = (121301, 121302)


def inverse(g):
    out = [None] * len(g)
    for i, j in enumerate(g):
        out[j] = i
    return tuple(out)


def cycles(g):
    unseen, sizes = set(range(len(g))), []
    while unseen:
        x = next(iter(unseen))
        size = 0
        while x in unseen:
            unseen.remove(x)
            x = g[x]
            size += 1
        sizes.append(size)
    return tuple(sorted(sizes))


def sign_decode(word, d, q):
    running = [0] * d
    parity = 0
    data = []
    for t, (u, b) in enumerate(word):
        running[t % d] = (running[t % d] + (-1)**parity * u) % q
        parity ^= b
        if t % d == d - 1:
            data.append(tuple(running))
    assert len(word) % d == 0 and not any(running) and not parity
    return tuple(data[:-1])


def free_tape(rank, d, turns, q):
    # Explicit indexed coins. The output signs are stored last.
    w, L = (q - 1).bit_length(), d * turns
    sigma = 1
    for t in range(L):
        a, l = divmod(t, d)
        old = 0 if a == 0 else (rank >> (w * ((a - 1) * d + l))) % q
        new = 0 if a == turns - 1 else (rank >> (w * t)) % q
        b = int(sigma < 0) if t == L - 1 else (rank >> (w * (L - d) + t)) % 2
        yield (sigma * (new - old)) % q, b
        sigma *= (-1)**b


def from_rank(rank, count):
    pos = 0
    def take(w):
        nonlocal pos
        z = (rank >> pos) % (1 << w)
        pos += w
        assert pos <= count
        return z

    def done():
        assert pos == count
    return take, done


def group_checks(d, q=4):
    # Use full permutation tables, in increasing lexicographic point order.
    letters = list(product(range(q), range(2)))
    alphabet = range(len(letters))
    points = list(product(range(q), repeat=d))
    loc = {p: i for i, p in enumerate(points)}

    def independent_gate(letter, point):
        u, b = letter
        z = [(-1)**b * point[(i - 1) % d] for i in range(d)]
        z[0] += u
        return tuple(v % q for v in z)

    steps = []
    for g in letters:
        table = []
        for x in points:
            y = independent_gate(g, x)
            assert y == act(g, x, q) and act(g, y, q, inverse=True) == x
            table.append(loc[y])
        steps.append(tuple(table))
    assert len(set(steps)) == len(letters)
    identity = tuple(range(len(points)))
    states, index, adj = [identity], {identity: 0}, []
    for g in states:
        row = []
        for h in steps:
            composition = tuple(g[i] for i in h)
            if composition not in index:
                index[composition] = len(states)
                states.append(composition)
            row.append(index[composition])
        adj.append(tuple(row))
    assert len(states) == 2 * d * q**d
    assert any(adj[adj[0][i]][j] != adj[adj[0][j]][i] for i in alphabet for j in alphabet)
    inv = [index[inverse(g)] for g in states]
    shapes = [cycles(g) for g in states]
    odd = sum((len(points) - len(c)) % 2 for c in shapes)
    assert (odd > 0) == (d == 1)

    # Build affine labels by generating all triples independently of the BFS.
    params = {}
    for v, a, r in product(points, range(2), range(d)):
        h = tuple(loc[tuple((v[i] + (-1)**a * x[(i-r) % d]) % q
                           for i in range(d))] for x in points)
        assert index[h] not in params
        params[index[h]] = (v, a, r)

    def evaluate(seq):
        state = 0
        for g in seq:
            state = adj[state][g]
        return state

    dp = [[1] + [0] * (len(states) - 1)]
    for t in range(1, 4 * d + 2):
        layer = [0] * len(states)
        for g, count in enumerate(dp[-1]):
            for next_g in adj[g]:
                layer[next_g] += count
        assert sum(layer) == len(letters)**t
        for g, (v, a, r) in params.items():
            allowed = t % d == r and not any(v[t:])
            assert layer[g] == (2**(t-1) * q**max(0, t-d) if allowed else 0)
        assert bool(layer[0]) == (t % d == 0)
        dp.append(layer)

    counts = [layer[0] for layer in dp]
    cut_reports, literal_reports = [], []
    for turns in range(5):
        L = turns * d
        total = counts[L]
        cuts = []
        for t in range(L + 1):
            weights = [dp[t][i] * dp[L-t][inv[i]] for i in range(len(states))]
            support = sum(bool(x) for x in weights)
            expected = (1 if t in (0, L) else
                        2 if turns == 1 else 2 * q**min(t, L-t, d))
            assert support == expected and sum(weights) == total
            assert set(weights) - {0} == {total // support}
            cuts.append([support, total // support])
        cut_reports.append(dict(L=L, support_and_weight=cuts))
        if L > 6:
            continue
        direct = {w for w in product(alphabet, repeat=L) if evaluate(w) == 0}
        assert len(direct) == total
        signs = Counter()
        mult, windows, prefix, stats, fixed = Counter(), Counter(), Counter(), Counter(), Counter()
        freq = [Counter() for _ in range(L)]
        raw_first = Counter()
        joint = Counter()
        for seq in direct:
            word = tuple(letters[i] for i in seq)
            internal = sign_decode(word, d, q)
            signs[tuple(b for u, b in word)] += 1
            if len(internal) > 1:
                joint[internal[:2]] += 1
            for i, j in enumerate(seq):
                freq[i][j] += 1
                assert seq[i:] + seq[:i] in direct
            mult[seq.count(0)] += 1
            stats["all_even_counts"] += all(n % 2 == 0 for n in Counter(seq).values())
            stats["any_cyclic_repeat"] += L > 1 and any(x == seq[i-1] for i,x in enumerate(seq))
            stats["drop_b_then_closed"] += evaluate(tuple(2*(i//2) for i in seq)) == 0
            stats["delete_neg_then_closed"] += evaluate(tuple(i for i in seq if not i % 2)) == 0
            if L >= 2:
                stats["adjacent_return_01"] += evaluate(seq[:2]) == 0
                raw_first[seq[0], seq[1]] += 1
            if L > d:
                stats["first_d_closes"] += evaluate(seq[:d]) == 0
            for t in range(L+1):
                prefix[t, evaluate(seq[:t])] += 1
            mid = evaluate(seq[:L//2])
            fixed[shapes[mid].count(1)] += 1
            windows[str(shapes[evaluate(seq[:min(3, L)])])] += 1
        assert len(signs) == 2**max(0,L-1)
        assert set(signs.values()) == {q**max(0, L-d)}
        for t in range(L+1):
            for i in range(len(states)):
                assert prefix[t, i] == dp[t][i] * dp[L-t][inv[i]]
        if turns >= 2:
            assert all(len(f) == len(letters) and set(f.values()) == {total // len(letters)}
                       for f in freq)
            assert stats["first_d_closes"] * 2 * q**d == total
        if joint:
            assert len(joint) == q**(2*d) and set(joint.values()) == {total // q**(2*d)}

        # Two independent programs on every possible tape must each cover
        # the directly enumerated literal words exactly once.
        unused = direct.copy()
        jobs = max(0, L-1) + max(0, L-d) * (q-1).bit_length()
        assert 1 << jobs == total
        for rank in range(total):
            take, done = from_rank(rank, jobs)
            drawn = tuple(2*u+b for u,b in _uniform(d, 2, turns, take))
            done()
            direct.remove(drawn)
            indexed = tuple(2*u+b for u,b in free_tape(rank, d, turns, q))
            unused.remove(indexed)
        assert not direct and not unused
        literal_reports.append(dict(L=L, count=total, multiplicity0=dict(mult),
                                    stats=dict(stats), fixed_points_mid=dict(fixed),
                                    prefix3_cycles=dict(windows), first_two_support=len(raw_first),
                                    first_two_boundaries=len(joint),
                                    frequencies=[sorted(f.values()) for f in freq]))
    return dict(d=d, q=q, N=len(points), group_order=len(states), odd=odd, counts=counts,
                all_cuts=cut_reports, literal=literal_reports)


def tiny_complete():
    # m=k=1, q0=4, M=8, D=2, r=3, one fair-bit difference. Each
    # description takes 8 bits. Each of the first two turns uses one bit.
    p = Parameters(1, 1, 2, 2, 1, 1, 3)
    counts, y0 = Counter(), Counter()
    for rank in range(1 << 18):
        take, done = from_rank(rank, 18)
        word = tuple(_compressed(p, take))
        done()
        y = []
        for z in [rank, rank >> 9]:
            a, t, e = z & 7, (z >> 3) & 7, ((z >> 6) & 1) - ((z >> 7) & 1)
            y.append(((a*t+e) % 8) // 2)
        assert sign_decode(word, 1, 4) == ((y[0],), (y[1],))
        assert tuple(b for u,b in word[:2]) == (rank >> 8 & 1, rank >> 17 & 1)
        counts[word] += 1
        y0[tuple(y)] += 1
    assert len(counts) == 64 and sum(counts.values()) == 1 << 18
    assert all(n == y0[tuple(z[0] for z in sign_decode(w,1,4))]//4 for w,n in counts.items())
    pairs = [i*j for i in counts.values() for j in counts.values()]
    gap = F(sum(abs(n-2**12) for n in counts.values()), 2**19)
    gap2 = F(sum(abs(n-2**24) for n in pairs), 2**37)
    assert gap2 > gap > 0
    # Replacing a second observation of one cumulative vector changes the
    # telescoping sum even on legal tapes.
    u = ((0*0 + 0) % 8)//2
    v = ((0*0 - 1) % 8)//2
    assert (u - v) % 4 == 1
    return dict(parameters=vars(p), tapes=2**18, bridge_count=len(counts),
                code_hist={str(group): n for group,n in sorted(y0.items())},
                two_call_support=len(pairs), tv=str(gap), tv2=str(gap2),
                mismatched_noise_shift=(u-v)%4)


def carry_and_hybrid():
    # m=2, k=1, q0=4, M=8, one pair, cap one. Test the actual
    # description constructor on every weighted input modulo the error sum.
    p = Parameters(1, 2, 2, 2, 1, 1, 3)
    wt = {-1:1, 0:2, 1:1}
    weighted = [(e, prod(wt[t] for t in e)) for e in product(wt, repeat=4)]
    capped, full = Counter(), Counter()
    calls = bad = 0
    odd_carry = {t: Counter() for t in range(8)}
    p0_column = []
    for rows in product(range(8), repeat=2):
        raw_zero = 0
        # z is a single-column challenge, rounded to the all-zero column.
        for t in range(8):
            for err in product(wt, repeat=2):
                z = tuple((r*t+e) % 8 for r,e in zip(rows, err))
                mass = prod(wt[u] for u in err)
                raw_zero += mass * int(max(z) < 2)
                carry = tuple(raw//2 != (r*t % 8)//2 for raw,r in zip(z, rows))
                odd_carry[t][carry] += mass
        p0_column.append(F(raw_zero, 8*4**2))
        for cols in product(range(8), repeat=2):
            raw = tuple(r*t % 8 for r in rows for t in cols)
            base = tuple(x//2 for x in raw)
            for err, mass in weighted:
                noisy = tuple(((z+e) % 8)//2 for z,e in zip(raw, err))
                kept = list(noisy)
                for j in range(2):
                    if kept[j] != base[j]:
                        kept[j+2] = base[j+2]
                kept = tuple(kept)
                capped[kept] += mass
                full[noisy] += mass
                bad += mass * (kept != noisy)
                bits = tuple(b for e in err for b in (int(e == 1), int(e == -1)))
                tape = iter(rows + cols + bits)
                desc = _draw(p, lambda width: next(tape))
                assert next(tape, None) is None
                assert tuple(desc.at(p,i,j) for i,j in product(range(2),repeat=2)) == kept
                calls += 1
    total = sum(full.values())
    assert total == 8**4 * 4**4 == sum(capped.values())
    assert calls == 8**4 * 3**4
    cap_tv = F(sum(abs(capped[z] - full[z]) for z in capped.keys() | full.keys()), 2*total)
    assert 0 < cap_tv <= F(bad,total)
    for t in (1, 3, 5, 7):
        assert odd_carry[t] == Counter({(False,False):576, (True,False):192,
                                       (False,True):192, (True,True):64})
    assert odd_carry[0][True, True] > 0
    # At t=0 all raw products are zero, so they cannot be uniform.
    assert {a * 0 % 8 for a in range(8)} == {0}
    assert [sum((x//2 != ((x+e)%8)//2) for x in range(8)) for e in wt] == [4,0,4]

    # Replacing one column at a time, keeping siblings on the same A.
    null = F(1,16)
    levels = [sum(x**i * null**(2-i) for x in p0_column) / 64 for i in range(3)]
    assert levels[2] == F(full[0,0,0,0],total) and levels[0] == F(1,256)
    shared = sum(x**4 for x in p0_column)/64
    assert shared > levels[2]**2
    def hybrid(j, boundaries):
        return prod(levels[max(0,min(2,j-2*i))] for i in range(boundaries))

    # Three turns, two internal boundaries per call. Three calls give
    # 12 challenge slots with four unused indices. Use opposite signs of
    # the test bias for even counts in the self-calibration check.
    calib = F(0)
    gaps = []
    for Q in range(1,5):
        laws = [hybrid(j,2*Q) for j in range(4*Q+1)]
        if Q % 2 == 0:
            laws = [1-a for a in laws]
        gap = laws[-1]-laws[0]
        assert gap
        padded = sum(laws[j+1]-laws[j] for j in range(4*Q)) / 16
        assert padded == gap/16
        zpos, zneg = laws[-1]*(1-laws[0]), laws[0]*(1-laws[-1])
        calib += (zpos-zneg)*padded/4
        gaps.append(gap)
    assert calib == sum(x*x for x in gaps)/64 and calib > 0
    return dict(parameters=vars(p), calls=calls, tape_mass=total,
                cap_mismatch=str(F(bad,total)), cap_tv=str(cap_tv), support=len(capped),
                single_matrix_zero_hybrids=list(map(str,levels)),
                shared_A_zero_twice=str(shared), fresh_A_zero_twice=str(levels[2]**2),
                odd_column_carries={str(x):n for x,n in sorted(odd_carry[1].items())},
                q1234_signed_gaps=list(map(str,gaps)), calibration_adv=str(calib))


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i, k-1):
                yield (i, *tail)


def states():
    tests = 0
    # General joint P[S,X] and posterior P[Z|S]. Both denominator four.
    for K, ns in product((2, 3), (1, 2)):
        for prior in compositions(4, K*ns):
            for cond in product(tuple(compositions(4, K)), repeat=ns):
                joint = [[sum(prior[s*K+x]*cond[s][z] for s in range(ns))
                          for z in range(K)] for x in range(K)]
                tv = F(sum(abs(K*joint[x][z] - 16*int(x == z))
                           for x in range(K) for z in range(K)), 32*K)
                for mask in range(1 << ns):
                    selected = [s for s in range(ns) if mask >> s & 1]
                    mass = F(sum(sum(prior[s*K:s*K+K]) for s in selected),4)
                    assert mass <= F(len(selected),K) + 2*tv
                    tests += 1
    # Stop on the first one among the first three bits or at the cap.
    tails = {}
    for tape in product(range(2), repeat=6):
        end = next((i+1 for i,b in enumerate(tape[:3]) if b),3)
        history = tape[:end]
        erased = sum(history) % 2
        for key in (history, erased):
            tails.setdefault(key, Counter())[tape[end:end+3]] += 1
    assert all(len(tab) == 8 and len(set(tab.values())) == 1 for tab in tails.values())
    v = [3,3,2]
    single_tv = 1 - F(sum(min(x*x,8) for x in v),64)
    assert single_tv == F(11,16) and F(2,8)+single_tv < 1
    return dict(checks=tests, stopped_histories_and_merged_states=len(tails),
                one_state_tv=str(single_tv), one_loss_fails=str(single_tv+F(2,8)),
                tape_rewind_agree="1", independent_agree="1/8")


def cp1():
    # Exact KeyGen mass before selection. Condition only on vk=1 below.
    traces = [(t,b,F(m,d)) for t,m,d in [("A",21,2200),("C",1,11)] for b in (0,1)]
    traces.append(("D",None,F(879,1100)))
    total, selected, matched, residual = (F(0) for _ in range(4))
    posterior, incidence = Counter(), Counter()
    for t,b,mass in traces:
        for x,e0,e1,f0,f1 in product(range(2), repeat=5):
            if t == "C" and b != x:
                continue
            z = mass/32
            total += z
            posterior[t,b] += z
            if t != "D":
                incidence["e"+str(b)] += z
                incidence["x" if t == "C" else "f"+str(b)] += z
                if x == b:
                    selected += z
                    if t == "A":
                        matched += z
                        residual += z
    assert total == F(10,11) and posterior["D",None]/total == F(879,1000)
    for b in (0,1):
        assert posterior["A",b]/total == F(21,2000)
        assert posterior["C",b]/total == F(1,20)
        assert incidence["e"+str(b)]/total == F(121,2000)
        assert incidence["f"+str(b)]/total == F(21,2000)
    assert max(incidence.values())/total == F(1,10)
    assert matched/total == F(21,2000) > F(1,100)
    assert selected/total == F(221,2000) and residual/selected == F(21,221) < F(1,10)
    return dict(posterior={str(k):str(v/total) for k,v in posterior.items()},
                incidence={str(k):str(v/total) for k,v in incidence.items()},
                selected=str(selected/total), matched=str(matched/total),
                residual=str(residual/selected), vk=str(total))


def special_tape(p, mode):
    # Width and value pairs. These deliberately induce full-column overflow
    # at both signs of a bin boundary, including through zero modulo M.
    for a in range(p.turns):
        if a < p.turns-1:
            for base in (1, p.bin_width-1):
                for i in range(p.m):
                    for j in range(p.k):
                        yield 6*p.w, base if mode == "up" and not j else 0
            for i,j in product(range(p.m), repeat=2):
                force = mode != "late" or i > 0
                for _ in range(p.m):
                    yield 1, int(mode == "up")
                    yield 1, int(mode != "up" and force)
        for t in range(p.d):
            if a*p.d+t < p.length-1:
                yield 1, (a+t) % 2


def tape_source(p, seed):
    if isinstance(seed, int):
        return random.Random(seed).getrandbits
    if seed == "zeros":
        return lambda w: 0
    if seed == "max":
        return lambda w: (1 << w)-1
    if seed not in ("up", "down", "late"):
        raise ValueError(seed)
    stream = special_tape(p, seed)
    def take(w):
        width, value = next(stream)
        assert width == w
        return value
    return take


def production_case(k, seed, length=None, statistical=False):
    p = parameters(k, length)
    assert p.m == k*k and p.d == k**4 and 4*k <= p.q0 < 8*k
    assert p.n == p.d * (p.q0-1).bit_length() and p.bin_width == p.q0**5
    assert p.length == (p.n**2 if length is None else length)
    reference = tape_source(p, seed)
    actual = tape_source(p, seed)
    spent = Counter()
    def take(w):
        spent[w] += 1
        return actual(w)

    # Read a second tape independently to evaluate dense matrices.
    signs, Y = [], [(0,)*p.d]
    changed = retained = 0
    for a in range(p.turns):
        if statistical:
            new = []
            for t in range(p.d):
                if a < p.turns-1:
                    new.append(reference(p.w))
                if a*p.d+t < p.length-1:
                    signs.append(reference(1))
            if new:
                Y.append(tuple(new))
            continue
        if a < p.turns - 1:
            rows = [[reference(6*p.w) for _ in range(k)] for _ in range(p.m)]
            cols = [[reference(6*p.w) for _ in range(k)] for _ in range(p.m)]
            z = []
            counts = [0]*p.m
            for i,j in product(range(p.m), repeat=2):
                x = sum(rows[i][l]*cols[j][l] for l in range(k))
                e = sum(reference(1)-reference(1) for _ in range(k*k))
                old, new = (x//p.bin_width) % p.q0, ((x+e)//p.bin_width) % p.q0
                counts[j] += int(old != new)
                changed += int(old != new)
                retained += int(old != new and counts[j] <= k)
                z.append(new if counts[j] <= k else old)
            Y.append(tuple(z))
        signs.extend(reference(1) for _ in range(p.d - int(a == p.turns-1)))
    if p.turns:
        signs.append(sum(signs)%2)
        Y.append((0,)*p.d)
    if seed in ("up","down","late"):
        first = int(seed == "late")
        target = 1 if seed == "up" else p.q0 - 1
        expected = tuple(target if first <= i < first+k else 0
                         for i in range(p.m) for _ in range(p.m))
        assert all(y == expected for y in Y[1:-1])
        assert retained == k*p.m*(p.turns-1) and changed > retained
    word = tuple(sample(k, take, length=length, statistical=statistical))
    assert len(word) == len(signs) == p.length
    assert all(0 <= u < p.q0 and b == s for (u,b),s in zip(word,signs))
    assert sign_decode(word,p.d,p.q0) == tuple(Y[1:-1])
    if seed == "zeros":
        assert all(letter == (0,0) for letter in word)
    fair = max(0,p.length-1)
    expected_spent = Counter({1:fair})
    if statistical:
        expected_spent[p.w] += p.d*max(0,p.turns-1)
    else:
        expected_spent[1] += 2*p.m*p.d*max(0,p.turns-1)
        expected_spent[6*p.w] += 2*k*p.m*max(0,p.turns-1)
    assert expected_spent == spent
    # A direct right-to-left point action. Independent of sign decoding.
    points = 0
    if k == 2 or seed == SEEDS[0] or length is not None:
        x = tuple((j*j+j+1) % p.q0 for j in range(p.d))
        z = x
        for letter in reversed(word):
            z = act(letter, z, p.q0)
        assert z == x
        points = 1
    return dict(k=k, L=p.length, turns=p.turns, n=p.n, q=p.q0, seed=seed,
                law="uniform" if statistical else "capped", carries=changed,
                retained=retained, coin_bits=sum(w*v for w,v in spent.items()),
                point_checks=points, hash=sha256(bytes(2*u+b for u,b in word)).hexdigest())


def production():
    invalid = ((0,None), (1,None), (2,-16), (2,1), (2,2), (2,17), (2,True), (True,None))
    for k,L in invalid:
        try:
            sample(k, lambda w: 0, length=L)
        except ValueError:
            pass
        else:
            raise AssertionError((k,L))
    results = [production_case(k, seed, statistical=flag)
               for k,seed,flag in product((2,3),SEEDS,(False,True))]
    results.extend(production_case(2, mode) for mode in ("zeros","max","up","down","late"))
    results.extend(production_case(2, SEEDS[0], L, flag)
                   for L,flag in product((0,16,32,48),(False,True)))
    results.append(production_case(5, SEEDS[1], 3*5**4))
    return dict(invalid=invalid, cases=results)


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise ValueError("use python3 -B check_f2q_v1.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent != ROOT or dest.suffix != ".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    inputs = ("freeze-f2q-01.md", "proof-f2q-01.md", "stream_f2q_v1.py", "check_f2q_v1.py")
    report = dict(base=BASE, python=sys.version, seeds=SEEDS,
                  command="python3 -B check_f2q_v1.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in inputs},
                  group=[group_checks(d) for d in (1,2,3)],
                  tiny=tiny_complete(), carry=carry_and_hybrid(),
                  states=states(), cp1=cp1(), production=production())
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name, sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
