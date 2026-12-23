"""Arithmetic of the prefix guess, fiber entropy gain and staggered extractor."""
from fractions import Fraction as Q
from itertools import product
from math import log2
from check_prefix import emit

def sign(k):
    return 1-2*(k.bit_count()%2)

def test(n):
    count = positive = 0
    N = 2**n
    for func in product(range(2),repeat=N):
        for i in range(1,n+3):
            for variant in range(6):
                gap2 = inv = 0
                for y in range(2):
                    pre = [x for x in range(N) if func[x]==y]
                    if not pre:
                        continue
                    d = len(pre).bit_length()+1
                    assert d>=1+log2(len(pre))
                    # Conditional on fixed other rows. Prefixes need not be distinct.
                    v = {x:sum(((x&((variant+k+1)%N)).bit_count()%2)<<k for k in range(i-1))
                         for x in pre}
                    def phase(x,a):
                        b = ((v[x]+3*a+5*y+variant)**2)%9
                        return Q(b-4,4)
                    coeff = [sum(sign(x&a)*phase(x,a) for a in range(N))/N for x in pre]
                    inv += Q(len(pre),N*2**(i-1))*sum(c*c for c in coeff)
                    if i<=d:
                        gap2 += sum(coeff)/N
                assert 1>=inv>=gap2**2/2
                count += 1
                positive += gap2!=0
    emit("Prefix guessing and orthogonal full-fiber success", input_bits=n,
         cases=count, with_gap=positive)

def columns():
    checks = 0
    for n in range(1,21):
        h = n+2
        J, L = 4*n*h, 2*h**5
        assert J*L*(2*n+1)//2-n*(J+h)*L==n*h*L>0
        events = {}
        for j in range(1,J+1):
            ids = [j-i for i in range(h+1)]
            assert len(set(ids))==h+1
            for i,r in enumerate(ids):
                assert 1-h<=r<=J and events.get(r,-1)<i
                events[r]=i
                checks += 1
        assert len(events)==J+h
    emit("Every target block is independent of other positions, with true prefix only",
         lengths=[1,20], positions=checks)

def hashing():
    # Keep a subprobability, without rescaling to conditional probabilities.
    count = 0
    for weights in product((0,1,2),repeat=4):
        p = [Q(w,8) for w in weights]
        for bits in (1,2):
            mean = 0
            for rows in product(range(4),repeat=bits):
                law = [Q(0)]*2**bits
                for x in range(4):
                    v = sum(((x&r).bit_count()%2)<<i for i,r in enumerate(rows))
                    law[v] += p[x]
                mean += sum((z-sum(p)/2**bits)**2 for z in law)
            assert mean/4**bits == (1-Q(1,2**bits))*sum(w*w for w in p)
            count += 1
    emit("Subprobability collision identity for binary linear hashing", cases=count)

if __name__ == "__main__":
    test(1)
    test(2)
    test(3)
    columns()
    hashing()
