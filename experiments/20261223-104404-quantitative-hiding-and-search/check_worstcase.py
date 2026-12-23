"""Finite controls for the SAT comparison, without using any security assumption."""
from check_prefix import emit
from fractions import Fraction as Q
from itertools import product

def predicates():
    count = noninjective = 0
    labels = range(4)
    for yr in product(labels,repeat=3):
        hit = set(yr)
        for sat in labels:
            if sat in hit:
                continue
            # A perfect implementation on SAT cannot coincide with any zero image.
            for y in labels:
                py = tuple(int(z==y) for z in yr)
                assert any(py)==(y in hit)
                if y==sat:
                    assert not any(py)
            arms = [set((y,tuple(int(a==y) for a in yr)) for y in yr),
                    set((y,(0,0,0)) for y in yr)]
            assert arms[0].isdisjoint(arms[1])
            count += 1
            noninjective += len(hit)<len(yr)
    emit("Preimage predicate, all three-tape maps to four strings", cases=count,
         noninjective=noninjective)

def trial():
    checks = margins = 0
    # z=0 means an inner pair with a guaranteed path. 1 means unequal.
    # True ordinary output probabilities are p0 and p1 for the two outer laws.
    grid = [Q(i,16) for i in range(17)]
    for p0,p1,err,noise in product(grid,grid,grid,grid):
        other = min(1,p0+noise)
        unsat = (1-err)*p1+err*other
        sat = other
        assert abs(unsat-p1)<=err and abs(sat-p0)<=noise
        checks+=1
        gap = abs(p0-p1)
        if gap and max(err,noise)<=gap/4:
            mid = (p0+p1)/2
            assert (sat-mid)*(unsat-mid)<0
            assert min(abs(sat-mid),abs(unsat-mid))>=gap/4
            margins += 1
    assert margins
    emit("Input SAT versus UNSAT and the two means", probability_grid=17,
         cases=checks, separated=margins)

def quantitative():
    for i in range(1,100):
        g = Q(1,2**i)
        n = 128*2**(2*i)
        assert Q(1,4*n)/(g/8)**2 <= Q(1,3)
    emit("Variance bound for independent binary trials", exponents=[1,99])

if __name__ == "__main__":
    predicates()
    trial()
    quantitative()
