"""Exact small-support classification for the two-letter reduction."""
from collections import Counter
from itertools import combinations, product
from check_prefix import emit


def commute(a, b):
    return a[2] not in b[:2] and b[2] not in a[:2]


def act(inputs, word):
    state = list(inputs)
    for x, y, z in reversed(word):
        state[z] ^= state[x] & state[y]
    return tuple(state)


def normal(word):
    # Shortlex minimum over commuting exchanges and adjacent cancellation.
    seen = {word}
    queue = [word]
    for v in queue:
        for i in range(len(v)-1):
            a, b = v[i:i+2]
            if not commute(a, b):
                continue
            u = v[:i] + (() if a == b else (b, a)) + v[i+2:]
            if u not in seen:
                queue.append(u)
                seen.add(u)
    return min(seen, key=lambda x: (len(x), x))


def verify_support(n=12):
    letters = [(i, j, k) for i, j in combinations(range(n), 2)
               for k in range(n) if k not in (i, j)]
    probes = [x for x in range(1 << n) if x.bit_count() == 2]
    base = tuple(sum(((x >> i) & 1) << j for j, x in enumerate(probes)) for i in range(n))
    full = tuple(sum(((x >> i) & 1) << x for x in range(1 << n)) for i in range(n))
    buckets = {}
    for u in product(letters, repeat=2):
        sig = act(base, u)
        if sig in buckets:
            buckets[sig].append(u)
        else:
            buckets[sig] = [u]
    same = candidates = 0
    for bucket in buckets.values():
        u = bucket[0]
        if all(normal(v) == normal(u) for v in bucket):
            same += len(bucket)**2
            continue
        classes = {}
        for v in bucket:
            candidates += 1
            q = act(full, v)
            assert classes.setdefault(q, normal(v)) == normal(v)
        same += sum(count*count for count in Counter(normal(v) for v in bucket).values())
    emit("two-letter classes", width=n, gates=len(letters), probes=len(probes),
         pair_words=len(letters)**2, buckets=len(buckets),
         full_evaluations=candidates, length_four_identities=same)
    target = ((0, 1, 2), (3, 4, 5))
    match = act(full, target)
    candidates = valid = 0
    bad = []
    for c, d in product(letters, repeat=2):
        sig = act(base, target + (d, c))
        for a, b in buckets.get(sig, ()):
            candidates += 1
            w = a, b, c, d
            if act(full, w) == match:
                valid += 1
                if normal(w) != target:
                    bad.append(w)
    emit("two disjoint gates", width=n, quadruples=len(letters)**4,
         candidates=candidates, exact_representatives=valid, exceptions=len(bad),
         first=bad[:3])
    assert not bad


def reduce_free(word):
    out = []
    for a in word:
        if out and out[-1] == a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def formal_mixed():
    # Keep four-slot averages as formal symbols with reduced exterior.
    # This never identifies two different reduced products.
    def key(u, v, w):
        return reduce_free(u), reduce_free(v), reduce_free(w)

    p = (9,)
    prefix = p*4 + (6, 7)
    suffix = (8, 7)
    cases = 0
    for a, b, c, d in product(range(4), repeat=4):
        terms = Counter()
        for i, j, k in product(range(2), repeat=3):
            word = (prefix + (a,) + (b,)*(4*i) + (b,) + p*(4*j)
                    + (c,) + (c,)*(4*k) + (d,) + suffix)
            word += p*(64-len(word))
            for s in range(len(word)-3):
                terms[key(word[:s], word[s:s+4], word[s+4:])] += (-1)**(i+j+k)
        expected = Counter()
        expected[key(prefix, (a,b,c,d), suffix)] += 1
        expected[key(prefix+(a,b), (c,d), suffix)] -= 1
        expected[key(prefix, (a,b), (c,d)+suffix)] -= 1
        expected[key(prefix+(a,b), (), (c,d)+suffix)] += 1
        assert terms == expected
        cases += 1
    emit("mixed difference", words=cases, placements=cases*8*61)


def touching_pairs():
    z = 9
    cases = 0
    for a, b, x, y in product(range(4), repeat=4):
        terms = Counter()
        for t, weight in ((z, 1), (a, -1)):
            word = (x, x, x, a, t, t, b, y, y, y)
            starts = [i for i in range(len(word)-3) if i+3 >= 4 and i <= 5]
            assert len(starts) == 5
            for i in starts:
                for j in (i, i+2):
                    u, v = word[j:j+2]
                    if u == v or z in (u,v):
                        continue
                    terms[reduce_free(word[:j]), (u,v), reduce_free(word[j+2:])] += weight
        expected = Counter()
        if a != b:
            expected[(x,), (a,b), (y,)] -= 2
        assert terms == expected
        cases += 1
    emit("touching pairs", words=cases, placements=cases*2*5)


def gather():
    # Use distinct tokens for free letters, so any lost information is visible.
    cases = intermediates = 0
    for size in (12, 16, 23, 24):
        for i in range(size-3):
            left = i >= size-i-4
            region = range(0,i-1,2) if left else range(i+4,size-1,2)
            for slots in combinations(region,2):
                v = list(range(size))
                for s in slots:
                    v[s:s+2] = [-10-s]*2
                target = list(range(i,i+4))
                original = v[:]
                free = [x for x in v if x >= 0]
                for idx, s in enumerate(reversed(slots) if left else slots):
                    dest = i-2*(idx+1) if left else i+4+2*idx
                    step = 1 if left else -1
                    assert v[s] == v[s+1] == -10-s
                    v[s:s+2] = [-1]*2
                    for j in range(s,dest,step):
                        k = j+2 if left else j-1
                        a = v[k]
                        v[j:j+2] = [a]*2
                        assert [x for l,x in enumerate(v) if x >= 0 and
                                l not in (j,j+1)] == free
                        v[j+step:j+step+2] = [-1]*2
                        intermediates += 1
                        assert [x for x in v if x >= 0] == free
                if left:
                    assert v[i-4:i+4] == [-1]*4 + target
                else:
                    assert v[i:i+8] == target + [-1]*4
                restored = iter(x for x in v if x >= 0)
                recovered = [x if x < 0 else next(restored) for x in original]
                assert recovered == original
                cases += 1
    emit("gather", layouts=cases, intermediate_triples=intermediates)


if __name__ == "__main__":
    verify_support()
    formal_mixed()
    touching_pairs()
    gather()
