"""Exact small checks on separated clocks and surviving choices."""
from check_prefix import emit
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb


def drift():
    states = transitions = 0
    for m in range(4,26):
        for a,b in combinations(range(m),2):
            v = b-a+30
            delta = sigma = 0
            for i in range(m-3):
                ix = i<=a<i+4
                iy = i<=b<i+4
                for pos in range(i,i+4):
                    if ix and iy:
                        nxt = 0
                    elif ix:
                        nxt = b-pos+30
                    elif iy:
                        nxt = pos-a+30
                    else:
                        nxt = v
                    delta += nxt-v
                    sigma += (nxt-v)**2
                    transitions += 1
            assert delta <= 0 and sigma >= 2
            states += 1
    emit("meeting drift", states=states, choices=transitions)


def isolation():
    cases = 0
    for gap in (1,2,3):
        for order in permutations(range(7),5):
            marks = sum(any(abs(u-v)<=gap for u in order[:j]) for j,v in enumerate(order))
            bad = sum(any(u != v and abs(u-v)<=gap for u in order) for v in order)
            assert bad <= 3*marks
            cases += 1
    emit("isolated arrivals", layouts=cases)


def clock():
    cases = 0
    # Conditional on an auxiliary count, iid starts in all extensions/truncations.
    for h in range(6):
        for d in range(6):
            hist = {}
            for seq in product(range(3),repeat=max(h,d)):
                reply = seq[:h][:d]+seq[h:d]
                hist[reply] = hist.get(reply,0)+1
            assert len(hist)==3**d and max(hist.values())==min(hist.values())
            cases += len(hist)
    emit("fixed counts and uniform starts", sequences=cases)


def residual():
    cases = 0
    for n in range(1,11):
        for p in (Q(1,7),Q(1,2),Q(3,5)):
            weights = [p**h.bit_count()*(1-p)**(n-h.bit_count()) for h in range(1,1<<n)]
            denominator = sum(weights)
            for j in range(n+1):
                # If only the first j bits are known, the character sum over
                # all undisclosed bits vanishes unless the support fits.
                w = Q(0)
                for h, mass in enumerate(weights,1):
                    sign = sum((-1)**((z&h).bit_count()) for z in range(0,1<<n,1<<j))
                    w += mass*abs(sign)/2**(n-j)
                assert w/denominator == (1-p)**n*((1-p)**(-j)-1)/(1-(1-p)**n)
                cases += 1
    emit("exact residual for literal disclosure", cases=cases)


def levels():
    samples = inequalities = 0
    for n in range(1,4):
        N=1<<n
        for support in range(1,1<<N):
            def sign(z):
                return (-1)**z.bit_count()
            # Uniform density on an arbitrary subset, minus one.
            g = [Q(N*((support>>z)&1),support.bit_count())-1 for z in range(N)]
            coeff = [sum(v*sign(h&z) for z,v in enumerate(g))/N for h in range(N)]
            assert coeff[0]==0
            samples += 1
            for rho in [Q(1,3),Q(1,2),Q(2,3)]:
                q = float(1+rho**2)
                norm2 = sum(v*v*rho**(2*h.bit_count()) for h,v in enumerate(coeff))
                normq = (sum(float(abs(v))**q for v in g)/N)**(2/q)
                assert float(norm2) <= normq + 1e-12
                for x in [Q(1,7),Q(1,3),Q(3,5)]:
                    a = x*x/rho**2
                    high = sum(abs(v)*x**h.bit_count() for h,v in enumerate(coeff)
                               if h.bit_count()>=2)
                    assert high**2 <= ((1+a)**n-1-n*a)*norm2
                    inequalities += 1
    emit("cube smoothing and higher-order sum", densities=samples, cases=inequalities,
         float_tolerance=1e-12)


if __name__ == "__main__":
    drift()
    isolation()
    clock()
    residual()
    levels()
