"""Exact small cases for selective response on three stationary snapshots."""
from fractions import Fraction as Q
from itertools import product

from check_prefix import emit
from check_scales import powers
from check_time import avg, I, states


def tv(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2


def run():
    comparisons = 0
    bounds = 0
    for t in (1,2,5,10):
        p = powers()[t]
        pp = powers()[2*t]
        delta = sum(tv(p[x],pp[x]) for x in states)/3
        for bit in product((0,1),repeat=9):
            def f(x,y):
                return bit[3*x+y]
            g = [[sum(p[u][v]*f(x,v) for v in states)
                  for u in states] for x in states]
            q = z = m = centered = Q(0)
            for x in states:
                mean = sum(p[x][u]*g[x][u] for u in states)
                m += (g[x][x]-mean)**2/3
                centered += sum(p[x][u]*(g[x][u]-mean)**2 for u in states)/3
                for u,v in product(states,repeat=2):
                    amp = g[x][u]-g[x][v]
                    assert abs(amp)<=1
                    # Forward, sign, inverse. The measured amplitude is
                    # the signed mean over the two starts and the terminal.
                    if t==1:
                        total = sum(p[w][y]*(2*f(x,y)-1)*(1-2*s)/2
                                    for s,w in enumerate((u,v)) for y in states)
                        assert total==amp
                    q += p[x][u]*p[x][v]*amp**2/3
                    z += p[x][u]*p[u][v]*amp**2/3
            assert z<=3*delta and q==2*centered and m<=2*delta
            comparisons += 1
            r = avg(I,[I[1],I[0],I[2]])
            gap = sum(r[x][u]*(g[x][x]-g[x][u])
                      for x,u in product(states,repeat=2))/3
            assert gap**2<=16*q+64*delta
            if z+q>0:
                a = (q+z)/2
                err = z/(q+z)
                assert a*(1-2*err)==(q-z)/2
                if err>Q(1,3):
                    assert q<3*z
                bounds += 1
    emit("two noncommuting heat baths, all deterministic pair tests",
         tests=comparisons, nonzero_response=bounds)


def abstain():
    total = 0
    choices = [(Q(a,5),Q(b,5)) for a in range(6) for b in range(6-a)]
    for (a,b),(c,d) in product(choices,repeat=2):
        response = (a+b+c+d)/2
        wrong = (b+c)/2
        completed = (a+(1-a-b)/2)-(c+(1-c-d)/2)
        assert completed==response-2*wrong
        total += 1
    emit("two labels and abstention, zero rate included", laws=total)


if __name__ == "__main__":
    run()
    abstain()
