"""Exact state checks, independent connected counts and weighted cycles."""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product, permutations
from math import comb, factorial
import check as c


def profile(w):
    components = [{i} for i in c.E]
    for g in w:
        i, j = [a for a in c.E if g[a] != a]
        u = next(s for s in components if i in s)
        v = next(s for s in components if j in s)
        if u != v:
            u.update(v)
            components.remove(v)
    return tuple(sorted((tuple(sorted(s)), sum(any(g[i] != i for i in s)
                                              for g in w)) for s in components))


def smoke(n, m):
    c.group(n)
    words = [w for w in product(c.T, repeat=m) if c.val(w) == c.E]
    prof = {w: profile(w) for w in words}
    counts = Counter(prof.values())
    if not words or m < 2:
        assert len(words) == int(m == 0)
        return dict(n=n, m=m, size=len(words))
    crossings = {}
    for width in sorted({2, min(m, 3), min(m, max(2, n.bit_length()))}):
        rows = 0
        for j in range(m-width+1):
            blocks = defaultdict(list)
            for w in words:
                blocks[w[:j], w[j+width:]].append(w)
            marginal = Counter()
            for group in blocks.values():
                assert len({c.val(w[j:j+width]) for w in group}) == 1
                rows += int(len({prof[w] for w in group}) > 1)
                # Each of k uniform inputs contributes 1/k per output.
                marginal.update(group)
            assert marginal == Counter(words)
        crossings[width] = rows
    if n > 2:
        assert min(crossings.values()) > 0
    return dict(n=n, m=m, size=len(words), profiles=len(counts),
                crossing_fibers=crossings, connected=sum(v for k,v in counts.items() if len(k)==1))


def connected(nmax, kmax):
    # Unrestricted walk on permutations, subtract the component of 0.
    all_words, conn = {0: [1]+[0]*kmax}, {}
    rows = []
    for n in range(1, nmax+1):
        c.group(n)
        a = {c.E: 1}
        w = [1]
        for j in range(2*kmax):
            b = Counter()
            for p, count in a.items():
                for x in c.T:
                    b[c.mul(p, x)] += count
            a = b
            if j % 2:
                w.append(a[c.E])
        all_words[n] = w
        conn[n] = [count-sum(comb(n-1,v-1)*comb(2*k,2*r)*conn[v][r]*all_words[n-v][k-r]
                              for v in range(1,n) for r in range(k+1))
                   for k,count in enumerate(w)]
        if n == 1:
            continue
        d = comb(n, 2)
        for k, count in enumerate(conn[n]):
            g = k+1-n
            if g < 0:
                assert count == 0
                continue
            bound = factorial(2*k) * Fraction(n)**(n-3) * d**(2*g) / factorial(2*g)
            assert 0 < count <= bound and (g or count == bound)
            rhs = sum(2*comb(n,v)*v*(n-v)**2*comb(2*k,2*r)*comb(2*k-2*r,2*s)*
                      v**(2*r)*conn[v][s]*conn[n-v][k-r-s]
                      for v in range(1,n) for r in range(1,k+1) for s in range(k-r+1))
            assert n*n*(n-1)*count == rhs
        rows.append(dict(n=n, connected=conn[n]))
    return rows


def cycles(n):
    edges = list(combinations(range(n), 2))
    examined = 0
    for flags in product(range(2),repeat=len(edges)):
        graph = {e for e,f in zip(edges, flags) if f}
        nbr = [{v for v in range(n) if tuple(sorted((i,v))) in graph} for i in range(n)]
        for h in ([1]*n, [1,2,3,4,5], [1,1,1,1,11]):
            # Multiply all reciprocal weights by lcm(h).
            s = 660
            z = [s//u for u in h]
            walks = total = heavy = 0
            for i,j in permutations(range(n),2):
                common = [z[v] for v in nbr[i] & nbr[j]]
                pairs = sum(common)
                walks += z[i]*z[j]*(pairs*pairs-sum(x*x for x in common))
                total += pairs
                if pairs >= 2*s:
                    heavy += pairs
            direct = sum(z[i]*z[j]*z[k]*z[l] for i,j,k,l in permutations(range(n),4)
                         if i in nbr[j] and j in nbr[k] and k in nbr[l] and l in nbr[i])
            assert walks == direct
            assert total * sum(h) >= s*((2*len(graph))**2-2*len(graph)*sum(h))
            assert heavy >= total-2*n*n*s
            assert 2*walks*sum(h)**2 >= s*s*heavy*heavy
            examined += 1
    return examined


if __name__ == '__main__':
    cases = [smoke(n,m) for n,m in [(2,4),(3,0),(3,2),(4,3),(3,4),(4,4),(4,6)]]
    assert [a['size'] for a in cases] == [1,1,3,0,27,120,3936]
    print(json.dumps(dict(smoke=cases, connected_half_lengths_0_to_12=connected(7,12),
                          weighted_graphs=cycles(5)), indent=2))
