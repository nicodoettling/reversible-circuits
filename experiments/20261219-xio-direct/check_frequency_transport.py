"""Q142: exact finite tests of frequency selection and protected transport."""
from collections import Counter
from itertools import combinations
import json


def compose(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    z = [None] * len(p)
    for i, j in enumerate(p):
        z[j] = i
    return tuple(z)


def dist(p, q):
    return sum(a != b for a, b in zip(p, q))


def cycle(n, labels):
    p = list(range(n))
    for a, b in zip(labels, labels[1:] + labels[:1]):
        p[a] = b
    return tuple(p)


def apply(word, n, forbidden=()):
    p = tuple(range(n))
    for gate in word:
        blocked = tuple(x if x in forbidden or y in forbidden else y
                        for x, y in enumerate(gate))
        assert sorted(blocked) == list(range(n))
        p = compose(blocked, p)
    return p


def check_classes():
    # Exhaust all admissible counts, expressed in units of 1/128.
    cases = 0
    for w in (1, 2, 4, 8, 16, 32, 64):
        for p in range(129):
            for f in range(129):
                if p * w >= 128 and abs(f-p) * 2 > p:
                    continue
                r = 128 // w
                while 2*r <= f:
                    r *= 2
                assert p <= 4*r
                if p * w >= 128:
                    assert 2*p >= r
                cases += 1
    return cases


def passes(w, signed_count, t):
    return 2*w*signed_count > t


def threshold_case():
    # Identity and NOT have equal total frequency. The observed NOT
    # surplus is exactly at the bound allowed for an incorrect answer.
    w, k = 8, 4096*9
    positive = (20, 17)
    negative = (12, 15)
    observed = ((10, 6), (9, 7))
    for i, (a, b) in enumerate(observed):
        assert a + b == 16 and positive[i] + negative[i] == 32
        assert abs(2*(a-b) - (positive[i]-negative[i])) * 4*w <= 64
    t = k*w*4
    totals = [(a-b) * (t//32) for a, b in observed]
    assert 2*w*totals[1] == t
    accepted = [passes(w, z, t) for z in totals]
    assert accepted == [True, False]
    return accepted


def choose(words, size, target):
    # The same 16 entries repeat. All prefix lengths are multiples of 16.
    # This is not a claim that arbitrary iid prefixes work at these small K.
    w, k = 8, 16
    block = [(s, apply(word, size)) for s, word in words]
    scales = Counter()
    choices = []
    for x in range(size):
        votes = Counter()
        counts = Counter()
        for sign, p in block:
            votes[p[x]] += sign
            counts[p[x]] += 1
        assert votes[target[x]] == 2
        assert not any(v for y, v in votes.items() if y != target[x])
        selected = []
        for j in range(4):
            q, t = k*w >> j, k*w << j
            assert q*t == (k*w)**2
            for i in range(q):
                y = block[i % 16][1][x]
                count = counts[y] * (k*w//16)
                if j and count < (k << j):
                    continue
                if j < 3 and count >= (k << (j+1)):
                    continue
                if any(block[l % 16][1][x] == y for l in range(i)):
                    continue
                signed_count = votes[y] * (t//16)
                if passes(w, signed_count, t):
                    selected.append((j, i))
        assert len(selected) == 1
        j, i = selected[0]
        assert block[i][1][x] == target[x]
        scales[j] += 1
        choices.append(i)
    return choices, scales


def check_routes(n, width, rotations):
    size = 1 << n
    step = 1 << (n-width)
    identity = tuple(range(size))
    prefixes = range(1 << width)

    def toggle(j, mask):
        return tuple(v ^ ((1 << j) if v & mask == mask else 0) for v in identity)

    base = [toggle((i+1) % n, 1 << i) for i in range(n)]
    base.extend([toggle(n-1, 3), toggle(0, 0), toggle(n-2, 0)])
    masks = [toggle(0, 1 << ((i % (n-1))+1)) for i in range(7)]
    data = Counter()
    scales = Counter()
    for off in range(rotations):
        body = base[off:] + base[:off]
        p = apply(body, size)
        words = [(1, [g] + body) for g in masks] + [(1, body), (1, body)]
        words += [(-1, [g] + body) for g in masks]
        chosen, hist = choose(words, size, p)
        scales.update(hist)
        data["different_selected_indices"] += len(set(chosen))
        composed = [identity] * (n-width)
        best_errors = 0
        for c in prefixes:
            sources = list(range(step*c, step*(c+1)))
            trails = {}
            for x in sources:
                z = x
                seen = {z // step}
                for g in words[chosen[x]][1]:
                    z = g[z]
                    seen.add(z // step)
                assert z == p[x]
                trails[x] = seen
            held = []
            for a, b in combinations([v for v in prefixes if v != c], 2):
                bad = {x for x in sources if trails[x] & {a, b}}
                forbidden = {x for x in identity if x // step in (a, b)}
                actual = ideal = identity
                for i in sorted(set(chosen)):
                    z = apply(words[i][1], size, forbidden)
                    for x in sources:
                        if chosen[x] != i:
                            continue
                        front = a*step + (x % step)
                        back = b*step + (x % step)
                        triple = cycle(size, [front, x, back])
                        lift = compose(z, compose(triple, inv(z)))
                        actual = compose(lift, actual)
                        if x not in bad:
                            assert z[x] == p[x]
                            ideal = compose(cycle(size, [front, p[x], back]), ideal)
                assert dist(actual, ideal) <= 3*len(bad)
                data["helper_choices"] += 1
                data["bad_records"] += len(bad)
                data["wrong_transports"] += dist(actual, ideal)
                factors = []
                for j in range(n-width):
                    swap = tuple(x ^ (1 << j) if x // step == a else x for x in identity)
                    swap0 = tuple(x ^ (1 << j) if x // step == c else x for x in identity)
                    goal = compose(p, compose(swap0, inv(p)))
                    got = compose(actual, compose(swap, inv(actual)))
                    assert dist(got, goal) <= 10 * len(bad)
                    factors.append(got)
                held.append((len(bad), factors))
            best, factors = min(held)
            assert best*len(held) <= sum(u for u, _ in held)
            best_errors += best
            composed = [compose(q, r) for q, r in zip(factors, composed)]
        for j, got in enumerate(composed):
            target = compose(p, compose(toggle(j, 0), inv(p)))
            assert dist(got, target) <= 10 * best_errors
            correction = compose(target, inv(got))
            assert compose(correction, got) == target
            data["moved_in_repairs"] += dist(got, target)
            data["full_conjugates"] += 1
    return dict(bits=n, prefix=width, trials=rotations, scales=dict(scales), counts=data)


if __name__ == "__main__":
    print(json.dumps(dict(threshold=threshold_case(), classes=check_classes(), routes=[
        check_routes(4, 2, 7), check_routes(6, 3, 9), check_routes(7, 5, 2)]), indent=2))
