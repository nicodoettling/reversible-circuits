"""Exact positive checks for three independent arguments in the note."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import comb, factorial
import json
import sys


def report(**fields):
    print(json.dumps(fields, sort_keys=True, default=str))


def gate(a, b, t):
    assert len({a, b, t}) == 3
    return (*sorted((a,b)), t)


def rename(word, pi):
    return tuple(gate(pi[a], pi[b], pi[t]) for a,b,t in word)


def run(word, x):
    for a,b,t in reversed(word):
        if (x >> a) & (x >> b) & 1:
            x ^= 1 << t
    return x


def types(word, n):
    return [tuple(2 if t == i else int(i in (a,b)) for a,b,t in word)
            for i in range(n)]


def multiplicity(word, n):
    s = 1
    for v in Counter(types(word, n)).values():
        s *= factorial(v)
    return s


def inverse(pi):
    y = [0]*len(pi)
    for i, j in enumerate(pi):
        y[j] = i
    return tuple(y)


def relabeling_test(n, x, y, j, mhost):
    assert x != y and len(x) == len(y)
    assert x[:j] == y[:j] and x[j+4:] == y[j+4:]
    assert all(run(x,z) == run(y,z) for z in range(1 << n))
    d = n*comb(n-1,2)
    m = len(x)
    w, L = mhost-3, mhost-m+1
    fibers = [defaultdict(list), defaultdict(list)]
    for pi in permutations(range(n)):
        for b, a in enumerate((x,y)):
            u = rename(a, pi)
            assert rename(u,inverse(pi)) == a
            assert all(types(a,n)[i] == types(u,n)[pi[i]] for i in range(n))
            fibers[b][u].append(pi)
    for b,a in enumerate((x,y)):
        h = multiplicity(a,n)
        assert all(len(v) == h for v in fibers[b].values())
        assert len(fibers[b])*h == factorial(n)
    sizes = [len(f) for f in fibers]
    same = x in fibers[1]
    assert set(fibers[0]) == set(fibers[1]) if same else not set(fibers[0]) & set(fibers[1])
    scale = min(sizes)/(Q(2) if same else Q(1))
    # Coefficient before the release law at each fixed permutation and cut.
    # Common-redraw coefficients must cancel for that very permutation.
    coefficients = Counter()
    canceled = Counter()
    total = Q()
    for b in (0,1):
        for v, pis in fibers[b].items():
            branch = scale/sizes[b]
            for pi in pis:
                atom = Q(1,d**m*w)*branch/len(pis)
                for J in range(L):
                    coefficients[b,pi,J] += atom
                    common = (pi,J, v[:j],v[j+4:])
                    canceled[common] += atom * (-1 if b else 1)
                    if b == 0:
                        total += atom
    assert all(v == 0 for v in canceled.values())
    assert len(coefficients) == 2*factorial(n)*L
    assert set(coefficients.values()) == {total/(factorial(n)*L)}
    assert total == scale * L / (d**m*w)
    report(test='wire_relabeling', n=n, length=m, host=mhost, edit=j+1,
           orbit_sizes=sizes, same_orbit=same, scale=scale,
           signed_weight=total, individual_coefficients=len(coefficients))


def orbit_checks():
    a,b,c,h = gate(0,1,2), gate(0,2,1),gate(1,2,0),gate(1,2,3)
    relabeling_test(3,(a,)*4,(b,)*4,0,4)
    relabeling_test(4,(a,)*4,(a,a,b,b),0,8)
    relabeling_test(5,(a,b,b,c,c,h),(a,a,a,h,h,h),1,9)
    relabeling_test(6,(a,)*4,(gate(3,4,5),)*4,0,8)
    x = tuple(gate(3*i,3*i+1,3*i+2) for i in range(4))
    assert all(run(x,s)==run(x[::-1],s) for s in range(1<<12))
    assert multiplicity(x,12) == 16
    for n in (12,26,100,1000):
        d = n*comb(n-1,2)
        orbit = factorial(n)//multiplicity(x,n)
        assert orbit == factorial(n)//(16*factorial(n-12))
        report(test='disjoint_four', n=n, orbit=orbit,
               original_loss=d**4, improved_loss=Q(2*d**4,orbit))


def contact_checks():
    for m in range(4,17):
        w = m-3
        tau = m*m
        hs = []
        bounds = []
        for i in range(w):
            h = sum(abs(i-j)<4 for j in range(w))
            hs.append(h)
            stay, center, neighbor = Q(1), Q(), Q()
            for step in range(tau):
                center += stay/(2*w)
                neighbor += stay*(h-1)/(2*w)
                stay *= 1-Q(h,2*w)
            assert stay == (1-Q(h,2*w))**tau
            assert center == (1-stay)/h and neighbor == (h-1)*center
            assert stay+center+neighbor == 1
            q = stay + Q(13,12)*neighbor
            if m >= 8:
                assert 4 <= h <= 7 and q <= Q(15,16)
            bounds.append(q)
        report(test='first_contact', M=m, windows=w, counts=hs,
               exact_bound_check=all(z<=Q(15,16) for z in bounds),
               ratio_decimal=round(float(max(bounds)),10))


def control():
    # Uniform prefixes in a coset of size d, conditional on the schedule.
    # Aggregate complete schedules by refreshed subsets of the three sites.
    for d, m in [(1,4),(3,4),(3,5),(3,6),(3,8),(4,8),(4,10)]:
        w, tau = m-3, m*m
        ratios = []
        for i in range(w):
            masks = [sum(1 << k for k in range(3) if j<=i+k<j+3)
                     for j in range(w)]
            states = {(0,0): 1}  # 0 untouched, 1 first at i, 2 neighbor
            for _ in range(tau):
                nxt = Counter()
                for (branch,mask), count in states.items():
                    nxt[branch,mask] += count*w
                    for j,add in enumerate(masks):
                        b = branch or ((1 if i==j else 2) if abs(i-j)<4 else 0)
                        nxt[b,mask|add] += count
                states = nxt
            assert sum(states.values()) == (2*w)**tau
            assert all(mask==7 for b,mask in states if b==1)
            neighbors = sum(v for (b,_),v in states.items() if b==2)
            if not neighbors or d==1:
                continue
            # Fixed nonloop edge. When a coordinate is jointly refreshed,
            # its new pair has relative density d on equal entries, 0 elsewhere.
            for eq in range(7):
                load = sum(v*d**mask.bit_count() for (b,mask),v in states.items()
                           if b==2 and mask & ~eq == 0)
                assert 12*load <= 13*neighbors
                ratios.append(Q(load,neighbors))
        report(test='coset_schedule_control', d=d, M=m,
               equality_patterns=len(ratios),
               max_relative_load=max(ratios,default=None))


def longer_blocks():
    assert sum(Q(6,5)**k/factorial(k) for k in range(4)) > Q(16,5)
    ratios = []
    for m in range(16,129):
        w = m-3
        r = m//6
        tau, rem = divmod(m**3,r)
        assert tau >= 6*m*m and rem < r and r*tau + rem == m**3
        assert 6*(1-Q(1,5*w))**tau <= Q(13,144*w*2**m)
        ratio = w*Q(5,8)**m
        assert ratio < Q(13,864)
        if ratios:
            assert ratio < ratios[-1]
        ratios.append(ratio)
    report(test='longer_blocks', minimum=16,maximum=128,
           verified=len(ratios), largest_ratio=max(ratios))


def triangle():
    # Deliberately tiny table for verifying distribution identities only.
    values = (0,3,5,9)
    space = tuple(range(32))
    delta = 16
    assert delta not in {x^y^z for x,y,z in product(values,repeat=3)}
    labels = tuple(range(3))
    def fill(i,j,x,y):
        t = [0]*3
        t[i],t[j],t[3-i-j] = x,y,delta^x^y
        return tuple(t)
    honest = []
    for i in labels:
        table = Counter(fill(i,(i+1)%3,x,y) for x,y in product(values,space))
        assert table == Counter(fill(i,(i+2)%3,x,y) for x,y in product(values,space))
        honest.append(table)
    assert not set.intersection(*(set(t) for t in honest))
    for pi in permutations(labels):
        for i in labels:
            assert Counter({tuple(t[k] for k in pi):v for t,v in honest[i].items()}) == honest[pi.index(i)]
    law = {}
    mixtures = [Counter() for _ in labels]
    for i,j in permutations(labels,2):
        law[i,j] = Counter(fill(i,j,x,y) for x,y in product(values,repeat=2))
        assert set(law[i,j]) == set(honest[i]) & set(honest[j])
        # Each orientation writes the auxiliary output using a shifted free lane.
        k = (i+1)%3
        shifted = Counter(fill(i,k,x,y if k==j else y^x^delta)
                          for x,y in product(values,repeat=2))
        assert shifted == law[i,j]
        mixtures[i].update(law[i,j])
    for i,j in combinations(labels,2):
        assert law[i,j] == law[j,i]
        keys = set(mixtures[i]) | set(mixtures[j])
        tv = Q(sum(abs(mixtures[i][t]-mixtures[j][t]) for t in keys),2*sum(mixtures[i].values()))
        assert tv == Q(1,2)
    a,b = gate(0,1,2),gate(0,2,1)
    words = set()
    for t in set().union(*honest):
        word = tuple(g for x in t for k in range(5) for g in [(a,b)[(x>>k)&1]]*2)
        assert all(run(word,z)==z for z in range(8))
        words.add(word)
    assert len(words) == len(set().union(*honest))
    report(test='three_samplers', table=values, mask=delta,
           support_sizes=[len(t) for t in honest], pair_sizes=[len(t) for t in law.values()],
           common_outputs=0, optimal_consistent_radius='1/2',
           identity_words=len(words), length=30, all_state_checks=len(words)*8)


if __name__ == '__main__':
    report(python=sys.version.split()[0], random=False)
    orbit_checks()
    contact_checks()
    control()
    triangle()
    longer_blocks()
