"""Exact finite checks for suffix variances, midpoint overlap and a resampled bridge."""
from check_prefix import emit
from check_time import avg, mm, states, I
from fractions import Fraction as Q
from itertools import product
from math import comb


def powers():
    r = avg(avg(I,[I[1],I[0],I[2]]),avg(I,[I[0],I[2],I[1]]))
    K = avg(I,r)
    p = [I]
    for _ in range(20):
        p.append(mm(p[-1],K))
    return p


def counts():
    tests = 0
    for t in range(1,21):
        for j in range(1,t+1):
            for q in range(t-j+1):
                ratio = Q(1)
                for a in range(j):
                    ratio *= Q(2*(t-q-a),t-a)
                assert ratio == Q(2**j*comb(t-j,q),comb(t,q))
                tests += 1
    emit("binomial comparison", ratios=tests)


def overlap():
    p = powers()
    cases = tests = 0
    for l in range(2,9):
        b = l//2
        a = l-b
        for r in states:
            joint = []
            for x,y in product(states,repeat=2):
                ind = p[l][r][x]*p[l][r][y]
                assert ind
                mass = sum(p[a][r][u]*p[b][u][x]*p[b][u][y] for u in states)
                post = Q(0)
                for u in states:
                    prior = p[a][r][u]
                    if not prior:
                        continue
                    post += (prior*p[b][u][x]/p[l][r][x])*(prior*p[b][u][y]/p[l][r][y])/prior
                assert mass==post*ind
                joint.append((x,y,ind,mass))
                cases += 1
            for f in product((-1,0,1),repeat=3):
                vl = sum((f[x]-f[y])**2*ind for x,y,ind,mass in joint)/2
                vb = sum((f[x]-f[y])**2*mass for x,y,ind,mass in joint)/2
                assert vl>=vb>=0
                for c in (1,2,4,8):
                    xi = sum(max(0,ind-c*mass) for x,y,ind,mass in joint)
                    assert vl<=c*vb+2*xi
                    tests += 1
    emit("Bayes overlap", coefficients=cases, variance_tests=tests)


def bridge():
    p = powers()
    cases = 0
    for t in range(1,5):
        for j in range(2*t):
            for x,z,w in product(states,repeat=3):
                real = ref = all_ratios = 0
                for u,v in product(states,repeat=2):
                    num = p[j][u][z]*p[1][z][w]*p[2*t-1-j][w][v]
                    den = p[2*t][u][v]
                    assert den
                    mass = p[t][x][u]*p[t][x][v]
                    prior = p[t][x][u]*den
                    real += mass*num/den
                    ref += prior*num/den
                    all_ratios += max(0,mass-2*prior)*num/den
                assert ref==p[t+j][x][z]*p[1][z][w]
                assert max(0,real-2*ref)<=all_ratios
                cases+=1
    emit("fresh conditional path, edge references and comparison", atoms=cases)


def cubes():
    cases = 0
    for m in range(1,4):
        n = 1<<m
        for f in product((-1,0,1),repeat=n):
            diff = sum((f[z]-f[z^(1<<i)])**2 for z in range(n) for i in range(m))
            assert 4*(n*sum(v*v for v in f)-sum(f)**2)<=n*diff
            cases+=1
    emit("product-cube variance with sparse sibling support", cases=cases)


if __name__ == "__main__":
    counts()
    overlap()
    bridge()
    cubes()
