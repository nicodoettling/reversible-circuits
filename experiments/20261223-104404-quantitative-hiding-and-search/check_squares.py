"""Symbolic checks for the square-only comparison. No commuting moves."""
from collections import Counter
from itertools import combinations, product
from check_prefix import emit
from check_pairs import act, reduce_free as red


def q(left, s, right):
    return red(left), red(s), red(right)


def mixed():
    u, v, p = (9,10), (11,12), (13,)
    trials = 0
    for a,b,c,e in product(range(4), repeat=4):
        observed = Counter()
        for i,j,k in product(range(2), repeat=3):
            word = (p*4 + u + (a,) + (b,)*(4*i) + (b,) + p*(4*j)
                    + (c,) + (c,)*(4*k) + (e,) + v)
            for bit in (i,j,k):
                word += p*4 + p*(4*(1-bit))
            assert len(word) <= 60
            word += p*(64-len(word))
            for s in range(len(word)-3):
                observed[q(word[:s], word[s:s+4], word[s+4:])] += (-1)**(i+j+k)
        expected = Counter()
        expected[q(u,(a,b,c,e),v)] += 1
        expected[q(u+(a,b),(c,e),v)] -= 1
        expected[q(u,(a,b),(c,e)+v)] -= 1
        expected[q(u+(a,b),(),(c,e)+v)] += 1
        assert observed == expected
        trials += 1
    emit("optional groups with separators", trials=trials, windows=trials*8*61)


def seam(u,a,b,v):
    return q(u+(a,), (a,b), (b,)+v)


def cut():
    u, v = (9,10), (11,12)
    cases = 0
    for a,b in product(range(5), repeat=2):
        residuals = []
        for z in range(5):
            letters = u+(a,a,z,z,b,b)+v
            signed = Counter()
            starts = [i for i in range(len(letters)-3) if i+3 >= 4 and i <= 5]
            assert len(starts) == 5
            for i in starts:
                for t in (i,i+2):
                    signed[q(letters[:t], letters[t:t+2], letters[t+2:])] += 1
                signed[q(letters[:i+2], (), letters[i+2:])] -= 1
            signed[seam(u,a,z,v)] -= 2
            signed[seam(u,z,b,v)] -= 2
            signed[seam(u,z,z,v)] += 1
            residuals.append(signed)
            cases += 1
        assert all(m == residuals[0] for m in residuals)
    emit("cut identity before equating the diagonal", cases=cases, placements=cases*5)


def verify_unique():
    n = 9
    gates = [(i,j,k) for i,j in combinations(range(n),2)
             for k in range(n) if k not in (i,j)]
    u = ((0,1,2), (2,3,4), (4,5,6), (6,7,8))
    # Targets are forced. Check even the larger set of all pair prefixes/suffixes.
    full = tuple(sum(((x>>i)&1)<<x for x in range(1<<n)) for i in range(n))
    table = {}
    for pair in product(gates,repeat=2):
        table.setdefault(act(full,pair), []).append(pair)
    found = [prefix+(c,e) for c,e in product(gates,repeat=2)
             for prefix in table.get(act(full,u+(e,c)),())]
    assert found == [u]
    for i, t in enumerate(act(full,u)):
        if i in (2,4,6,8):
            assert t == full[i] ^ (full[i-2] & full[i-1])
        else:
            assert t == full[i]
    emit("unique triangular word", gates=len(gates), words=len(gates)**4,
         inputs=1<<n, survivors=len(found))


def contexts():
    cases = collapse = 0
    for a,b,c,e in product(range(4),repeat=4):
        for u,v in (((),()), ((a,b),(c,e)), ((a,), (b,c,e)), ((b,c,b),(a,))):
            L, R = u+(a,), (e,c,b)+v
            assert red(L+(a,b,c,e)+R) == red(u+v)
            assert q(L,(a,b),(c,e)+R) == seam(u,a,b,v)
            assert q(L+(a,b),(c,e),R) == q(u+(b,), (c,e), (e,c,b)+v)
            assert q(L+(a,b),(),(c,e)+R) == q(u+(b,), (), (b,)+v)
            cases += 1
            x, y = u+(a,), (b,c,e)+v
            assert seam(x,a,b,y) == q(u,(a,b),(c,e)+v)
            assert seam(x,b,b,y) == q(u+(a,b),(),(c,e)+v)
            x, y = u+(a,b,c), (e,)+v
            assert seam(x,c,e,y) == q(u+(a,b),(c,e),v)
            assert seam(x,c,c,y) == q(u+(a,b),(),(c,e)+v)
            assert q(u+(b,a,a,b),(),(c,e,e,c)+v) == q(u,(),v)
            collapse += 1
    emit("context substitutions", suffix=cases, collapsed=collapse)


def words():
    # All parity-allowed context lengths in the four nested identities.
    cases = 0
    for s in range(0,21,2):
        for i,j,k in product(range(2),repeat=3):
            main = 4 + s + 4*(i+j+k)
            tail = 12 + 4*(3-i-j-k)
            total = 4 + main + tail + 4
            assert total <= 64 and total % 2 == 0
            cases += 1
    for s in range(0,13,2):
        assert s+6+4-4 <= 20
        assert s+1+3 <= 20
    emit("frame sizes", fillings=cases, maximum=8+20+4+12+12)


if __name__ == "__main__":
    mixed()
    cut()
    verify_unique()
    contexts()
    words()
