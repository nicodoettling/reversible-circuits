"""Exact path and conditional-energy identities on tiny heat baths."""
from check_time import avg, mm, I, states
from check_prefix import emit
from fractions import Fraction as Q
from itertools import product


def path():
    # Reversible, noncommuting partition refreshes and a half-hold.
    heat = [avg(I,[I[1],I[0],I[2]]),avg(I,[I[0],I[2],I[1]])]
    K = avg(I,avg(*heat))
    P = I
    transitions = paths = tests = sym = 0
    triples = list(product(states,repeat=3))
    pairs = list(product(states,repeat=2))
    n = len(states)
    def accumulate(hist,key,val):
        hist[key] = hist.get(key,0)+val
    for t in range(1,5):
        P = mm(P,K)
        # Compare actual and reference laws of each half-step at every shift.
        first = {}
        last = {}
        outer = {}
        for z in product(states,repeat=2*t+1):
            p = Q(1,n)
            for x,y in zip(z,z[1:]):
                p *= K[x][y]
            if not p:
                continue
            paths += 1
            accumulate(outer,(z[0],z[t],z[2*t]),p)
            for j in range(t):
                accumulate(last,(j,z[j],z[t+j],z[t+j+1]),p)
                accumulate(first,(j,z[j+1],z[t+j+1],z[j]),p)
        for x,u,v in triples:
            assert outer.get((x,u,v),0)==P[u][x]*P[u][v]/n
            for j in range(t):
                assert last.get((j,x,u,v),0)==P[x][u]*K[u][v]/n
                assert first.get((j,x,u,v),0)==P[x][u]*K[x][v]/n
                transitions += 2
        for s in range(1<<9):
            h = [[(s>>(3*x+u))&1 for u in states] for x in states]
            W = D1 = D2 = pair = 0
            for x,u,v in triples:
                a = P[x][u]/n
                W += a*P[x][v]*(h[x][u]-h[x][v])**2/2
                D1 += a*K[x][v]*(h[x][u]-h[v][u])**2/2
                D2 += a*K[u][v]*(h[x][u]-h[x][v])**2/2
                pair += a*P[x][v]*(h[u][x]-h[x][v])**2
            assert W<=pair<=4*t*t*(D1+D2)
            if all(h[x][u]==h[u][x] for x,u in pairs):
                assert D1==D2
                sym+=1
            # The centered signed score has exactly zero conditional mean.
            b = [[sum(P[u][v]*h[x][v] for v in states) for u in states] for x in states]
            for x in states:
                mean = sum(P[x][u]*b[x][u] for u in states)
                assert sum(P[x][u]*(b[x][u]-mean) for u in states)==0
            tests += 1
    emit("sliding stationary pairs", paths=paths, half_step_atoms=transitions,
         scores=tests, symmetric=sym)


def component():
    # Every pair of laws sharing a mass 1/w. Compare their means by a common draw.
    cases = 0
    for w in range(2,7):
        for a,b,c in product(range(5),repeat=3):
            p,q = (Q(c+(w-1)*k,4*w) for k in (a,b))
            assert (p-q)**2<=2*w*(p*(1-p)+q*(1-q))
            cases+=1
    emit("a common endpoint component", pairs=cases)


if __name__ == "__main__":
    path()
    component()
