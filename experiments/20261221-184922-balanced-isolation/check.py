"""Exact finite controls for balanced isolation of a full tape."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from json import dumps
from math import comb


def emit(kind, **values):
    print(dumps(dict(test=kind, **values), sort_keys=True))


def probability(c,jmax,m):
    integral = Q(0)
    grid = Q(0)
    for j in range(1,jmax+1):
        a = Q(1,2**j)
        # Integrate the polynomial a*(1-a-a*t)**(c-1) coefficient by coefficient.
        integral += sum(a*comb(c-1,i)*(1-a)**(c-1-i)*(-a)**i/(i+1)
                        for i in range(c))/jmax
        for u in range(m):
            t = Q(u,m)
            p = a*(1+t)
            q = Q(m*m//(m+u),m)
            grid += q*p*(1-p)**(c-1)/(m*jmax)
    assert c*integral == (1-Q(1,2**jmax))**c/jmax
    assert abs(grid-integral)*c <= Q(c+1,m)
    assert abs(c*grid-Q(1,jmax)) <= Q(c+1,m)+Q(c,jmax*2**jmax)
    return c*grid


def conditional():
    # The first bit is the most significant tape bit.
    y = (0,0,1,2,0,2,2,2)
    counts = Counter(y)
    for jmax,m in [(4,16),(8,128),(16,1024)]:
        probs = {c:probability(c,jmax,m) for c in set(counts.values())}
        joint,real = Counter(),Counter()
        for z,value in enumerate(y):
            real[value,z//4] += Q(1,8)
            joint[value,z//4] += probs[counts[value]]/8
        weight = sum(joint.values())
        tv = sum(abs(real[x]-joint[x]/weight) for x in real)/2
        err = max(abs(p-Q(1,jmax)) for p in probs.values())
        assert tv <= 2*jmax*err
        emit("unequal fibers", j=jmax, m=m, success=str(weight),
             conditional_tv=str(tv), max_error=str(err))


def small_hash():
    # Every linear map on two bits with two output bits.
    matrices = [tuple(((a&z).bit_count()%2)*2+(b&z).bit_count()%2
                      for z in range(4)) for a,b in product(range(4),repeat=2)]
    for k in (1,2,3,4):
        cases = 0
        for subset in combinations(range(4),k):
            good = [f for f in matrices if len({f[z] for z in subset}) == k]
            assert Q(len(good),16) >= 1-Q(comb(k,2),4)
            for f in good:
                for pad in product(range(2),repeat=k):
                    hist = Counter(tuple(table[f[z]]^mask for z,mask in zip(subset,pad))
                                   for table in product(range(2),repeat=4))
                    assert len(hist) == 2**k and set(hist.values()) == {2**(4-k)}
                    cases += 1
        emit("injective table with fixed other pads", k=k,cases=cases)


def formulas():
    for d in (1,2,3):
        size = 1 << d
        balance = Counter()
        for truth in product(range(2),repeat=size):
            # One excluded-assignment clause per false input.
            bad = [v for v in range(size) if not truth[v]]
            valid = [x for x in range(size)
                     if all(any((x^v)>>i & 1 for i in range(d)) for v in bad)]
            assert valid == [i for i in range(size) if truth[i]]
            sat = [int(any(x>>(d-1) == b for x in valid) or len(valid)>=2)
                   for b in range(2)]
            assert (sat[0] != sat[1]) == (len(valid) == 1)
            for guess in range(2):
                score = sat[guess]-sat[1-guess]
                assert score == (0 if len(valid)!=1 else
                                 2*int(valid[0]>>(d-1)==guess)-1)
            balance[tuple(sat)] += 1
        emit("two formulas and ties", tape_bits=d,
             distribution={str(u):c for u,c in balance.items()})


if __name__ == "__main__":
    for c in (1,2,3,4,5,8,11,16):
        value = probability(c,8,64)
        emit("finite grid and integral", c=c, scales=8, grid=64, success=str(value))
    conditional()
    small_hash()
    formulas()
