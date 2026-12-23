"""Exact probability checks for the relative-variance proof."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, prod
import json
import sys


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def gate(a, b, t):
    assert len({a,b,t}) == 3
    return (min(a,b), max(a,b), t)


def alphabet(n):
    return [gate(a,b,t) for a,b in combinations(range(n),2) for t in range(n)
            if t not in (a,b)]


def apply(state,word):
    for a,b,t in reversed(word):
        if (state >> a) & (state >> b) & 1:
            state ^= 1 << t
    return state


def table(n, word):
    return tuple(apply(x, word) for x in range(1 << n))


def fibers(n):
    cells = defaultdict(list)
    for w in product(alphabet(n), repeat=4):
        cells[table(n, w)].append(w)
    return {w: cell for cell in cells.values() for w in cell}


def rows_native(M, cells):
    words = list(product(alphabet(3), repeat=M))
    pos = {w: i for i,w in enumerate(words)}
    w = M-3
    d = lcm(*(len(cell) for cell in cells.values()))
    rows = []
    for i, x in enumerate(words):
        row = Counter({i: w*d})
        for j in range(w):
            choices = cells[x[j:j+4]]
            for a in choices:
                y = x[:j]+a+x[j+4:]
                row[pos[y]] += d // len(choices)
        assert sum(row.values()) == 2*w*d
        rows.append(row)
    for i,row in enumerate(rows):
        for j,m in row.items():
            assert rows[j][i] == m
    tables = [table(3, x) for x in words]
    assert all(tables[i] == tables[j] for i,row in enumerate(rows) for j in row)
    return 2*w*d, rows


def power(rows, a, r):
    # Integer powers before dividing by the common row scale to the power r.
    for _ in range(r):
        a = [sum(w*a[j] for j,w in row.items()) for row in rows]
    return a


def square(a):
    return [v*v for v in a]


def minus(a,b):
    return [x-y for x,y in zip(a,b)]


def mult(c,a):
    return [c*x for x in a]


def variance(rows,B,a,r):
    return minus(mult(B**r,power(rows,square(a),r)),square(power(rows,a,r)))


def check_mixture(M, cells):
    """Integer moments on a common scale B**(2*(b+t+1))."""
    B, rows = rows_native(M, cells)
    words = list(product(alphabet(3), repeat=M))
    pos = {w: i for i,w in enumerate(words)}
    w = M-3
    n = len(words)
    b, t = 2, 1

    def scaled_redraw(f, j):
        if j == -1:
            return mult(B, f)
        def entry(x):
            cell = cells[x[j:j+4]]
            assert B % len(cell) == 0
            return B//len(cell)*sum(f[pos[x[:j]+a+x[j+4:]]] for a in cell)
        return list(map(entry, words))

    counts = Counter()
    for f in [[1]*n, list(range(n)), [v%7 for v in range(n)]]:
        A = variance(rows,B,power(rows,f,t+1),b)
        D = variance(rows,B,f,b+t+1)
        cond = []
        for j in range(-1,w):
            wt = w if j == -1 else 1
            g = scaled_redraw(f,j)
            assert scaled_redraw(g,j) == mult(B,g)
            Ac = variance(rows,B,power(rows,g,t),b)
            Dg = variance(rows,B,g,b+t)
            sq = power(rows,scaled_redraw(square(f),j),b+t)
            Dc = minus(mult(B**(b+t+1),sq),square(power(rows,g,b+t)))
            cond.append((wt,Ac,Dg,Dc))
        for i in range(n):
            avg = Q(0)
            a0, b0 = 0, 0
            for wt,Ac,Dg,Dc in cond:
                assert 0 <= Ac[i] <= Dg[i] <= Dc[i]
                if Dc[i]:
                    avg += wt * Q(Ac[i],Dc[i])
                a0 += wt * Ac[i]
                b0 += wt * (Dc[i]-Ac[i])
                counts["conditional"] += 1
            assert 0 <= A[i] <= D[i]
            assert 2*w*A[i] <= D[i]*avg
            assert 2*w*A[i] <= a0
            assert 2*w*(D[i]-A[i]) >= b0
            counts["mixtures"] += 1
            counts["zero_variance"] += int(D[i] == 0)
    report(test="native_mixture",M=M,wires=3,first=b,second=t+1,
           words=n,**counts)


def centers(order):
    # Starts are 1-based, with zero denoting a hold.
    used = set()
    good = set()
    for j in order:
        if j:
            if j not in used:
                good.add(j)
            used.update(range(j-3,j+4))
    return frozenset(good)


def check_schedules(w,t):
    weights = Counter()
    spans = {}
    for ss in product(range(w+1),repeat=t):
        first, last = centers(ss), centers(ss[::-1])
        for group in (first,last):
            assert all(abs(a-b)>=4 for a,b in combinations(group,2))
        weights[len(first),len(last)] += w**ss.count(0)
        for i in range(t):
            key = i, ss[:i]+ss[i+1:]
            lo,hi = spans.get(key,(t,0))
            spans[key] = min(lo,len(first)),max(hi,len(first))
    assert sum(weights.values()) == (2*w)**t
    assert all(weights[i,j]==weights[j,i] for i,j in list(weights))
    change = max(h-l for l,h in spans.values())
    assert change <= 4
    h = [min(w,j+3)-max(1,j-3)+1 for j in range(1,w+1)]
    formula = sum((1-Q(2*w-r,2*w)**t)/r for r in h)
    observed = Q(sum(i*m for (i,j),m in weights.items()), (2*w)**t)
    assert formula == observed
    report(test="center_counts",w=w,attempts=t,schedules=(w+1)**t,
           max_count_change=change,mean=observed)



def check_five(w, locations):
    # State indexes neighborhoods with no contact yet. Drop every
    # trajectory as soon as the first contact in any group is central.
    assert len(locations)==5 and min(b-a for a,b in zip(locations,locations[1:]))>=7
    h = [min(w,j+3)-max(1,j-3)+1 for j in locations]
    t = (w+3)**2
    acc = {(1<<len(h))-1: 1}
    for _ in range(t):
        new = Counter()
        for mask,mass in acc.items():
            same = 2*w
            for j,r in enumerate(h):
                if mask >> j & 1:
                    same -= r
                    new[mask ^ (1<<j)] += (r-1)*mass
            new[mask] += same*mass
        acc = new
    exact = Q(sum(acc.values()),(2*w)**t)
    infinite = prod(Q(r-1,r) for r in h)
    upper = infinite + sum(Q(2*w-r,2*w)**t for r in h)
    assert infinite <= exact <= upper < Q(463,1000)
    report(test="five_centers",w=w,attempts=t,locations=locations,
           infinite=infinite,no_center_rounded=float(exact),state_count=len(acc))


def check_sliding(b,s,N,nu):
    theta = 1 - nu/(8*b)
    q = 1-nu
    L = 2*b+s
    J = N-L
    assert 0<nu<1 and s<=b*nu/4 and J>L
    assert theta**L > q*(1+Q(s,b))
    coeff = [Q(0)]*(N+1)
    for j in range(J+1):
        for l in range(1,L+1):
            coeff[j+l] += theta**j * (1 if l<=b else -q)
    assert coeff[1]==1
    for t in range(1,J+2):
        assert coeff[t] > 0
        assert coeff[t] == sum((1 if l<=b else -q)*theta**(t-l)
                               for l in range(1,min(t,L)+1))
    assert min(coeff[J+2:]) >= -(b+s)*theta**(N-2*L+2)
    report(test="sliding_coefficients",b=b,s=s,horizon=N,nu=nu,
           prefix=J+1,negative_tail_terms=sum(a<0 for a in coeff))


def bad_slots(word,r):
    return {i for i,x in enumerate(word) if any(set(x).intersection(word[j])
            for j in range(max(0,i-r),min(len(word),i+r+1)) if i!=j)}


def check_radius():
    from itertools import permutations
    # Two four-gate cells with distinct disjoint supports within each.
    # A cross-window repeated gate and one far repeat check both radii.
    distinct = [gate(i,i+1,i+2) for i in range(0,30,3)]
    before = tuple(distinct[:4]+[distinct[9]]+distinct[4:7]+[distinct[1],distinct[9]])
    assert len(before)==10
    large = bad_slots(before,9)
    words = set()
    for a,b in product(permutations(before[:4]),permutations(before[5:9])):
        after = a+before[4:5]+b+before[9:]
        assert len(bad_slots(after,3)) <= len(large)
        words.add(after)
    assert len(words)==24**2
    report(test="radius_injection",M=len(before),gates=8,
           original_bad=len(large),reordered=len(words))


def check_packings(M,k):
    from math import comb
    count = sum(all(b-a>=4 for a,b in zip(L,L[1:]))
                for L in combinations(range(1,M-2),k))
    assert count == comb(M-3*k,k)
    if M<=8*k:
        assert count <= 13**k
    report(test="packings",M=M,k=k,count=count)



def check_noncommuting(cells):
    words = list(product(alphabet(3),repeat=8))
    ids = {x:i for i,x in enumerate(words)}
    den = lcm(*(len(c) for c in cells.values()))
    partitions = {}
    for j in range(5):
        sets = defaultdict(list)
        for i,x in enumerate(words):
            sets[x[:j], cells[x[j:j+4]][0], x[j+4:]].append(i)
        partitions[j+1] = tuple(sets.values())

    def scaled(f,j):
        if not j:
            return mult(den,f)
        y = [0]*len(words)
        for bucket in partitions[j]:
            value = (den//len(bucket))*sum(f[i] for i in bucket)
            for i in bucket:
                y[i] = value
        return y

    def operate(f,ss):
        for j in reversed(ss):
            f = scaled(f,j)
        return f

    f = [(ids[x]**2+3*ids[x]) % 101 for x in words]
    assert operate(f,[1,5]) == operate(f,[5,1])
    assert operate(f,[2,3]) != operate(f,[3,2])
    schedules = [(1,5,0,2,3),(3,2,0,5,1),(3,4,0,2),(1,0,5),(0,0)]
    checks = 0
    for ss in schedules:
        g = operate(f,ss)
        for j in centers(ss):
            assert scaled(g,j) == mult(den,g)
            checks += 1
        for j in centers(ss[::-1]):
            h = minus(mult(den,f),scaled(f,j))
            assert any(h)
            assert not any(operate(h,ss))
            checks += 1
    report(test="native_center_order",M=8,wires=3,words=len(words),
           fixed_schedules=len(schedules),operator_identities=checks)


def check_energy(cells):
    """Test the energy and path inequalities on every root at M=5."""
    M = 5
    w, b = M-3, M*M
    B, rows = rows_native(M,cells)
    n = len(rows)
    unit = B**b
    checked = 0
    for u in range(n):
        dist = {u: 0}
        queue = [u]
        for i in queue:
            for j in rows[i]:
                if j not in dist:
                    dist[j] = dist[i]+1
                    queue.append(j)
        g = power(rows,[int(i==u) for i in range(n)],b)
        assert sum(g) == unit
        energy = sum(x*(B*x-y) for x,y in zip(g,power(rows,g,1)))
        assert 0 <= b*energy <= g[u]*unit*B
        for y,l in dist.items():
            assert B*(g[u]-g[y])**2 <= 4*w*l*energy
            checked += 1
    report(test="native_energy",M=M,wires=3,roots=n,steps=b,path_bounds=checked)


def main():
    report(test="metadata",version=sys.version.split()[0],seed=None,
           base_commit="2fd03c2d382715024983f6dbe1bc3a86f889259d")
    cells = fibers(3)
    for M in (4,5,6):
        check_mixture(M,cells)
    check_noncommuting(cells)
    check_energy(cells)
    for w,t in [(1,5),(2,6),(4,5),(8,5),(12,4)]:
        check_schedules(w,t)
    check_five(29,[1,8,15,22,29])
    check_five(35,[4,11,18,25,32])
    for M,k in [(4,1),(8,2),(13,2),(21,3),(29,4)]:
        check_packings(M,k)
    check_radius()
    check_sliding(8,1,69,Q(1,2))
    check_sliding(12,1,117,Q(1,3))
    check_sliding(24,2,205,Q(1,3))


if __name__ == "__main__":
    main()
