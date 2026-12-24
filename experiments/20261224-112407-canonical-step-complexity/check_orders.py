"""Exact finite tests of the common forced neighbor, required scores and margins."""
from collections import Counter
import json
from itertools import product
from fractions import Fraction as F
from contextlib import redirect_stdout
import io


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), default=str, sort_keys=True))


with redirect_stdout(io.StringIO()):
    from check_records import n, K, partitions, Power

ix = range(n)
kappa = min(f for row in K for f in row.values() if f)
assert kappa>0


def marked(t):
    A,B = Counter(),Counter()
    common = directed = fresh = 0
    for j,p in enumerate(partitions):
        for part in p:
            for y in ix:
                forced = sum(Power[t][x][y] for x in part)/len(part)
                for x in part:
                    A[x,j,y] = Power[t][x][y]/(n*len(partitions))
                    B[x,j,y] = forced/(n*len(partitions))
                    assert forced*len(part)>=Power[t][x][y]
                for x,xp in product(part,repeat=2):
                    a,b = A[x,j,y],A[xp,j,y]
                    d = B[x,j,y]
                    assert d==B[xp,j,y]
                    common += 1
                    if a:
                        assert d>0
                        sx,sp = a/(a+d),b/(b+d)
                        assert b/a==((1-sx)/sx)*(sp/(1-sp))
                        directed += 1
                    if a and a<=2*Power[t-1][x][y]/(n*len(partitions)):
                        assert b>=kappa*a/2
                        if b<=2*Power[t-1][xp][y]/(n*len(partitions)):
                            assert b<=2*a/kappa
                            fresh += 1
    assert sum(A.values())==sum(B.values())==1
    emit("marked",time=t,equal_laws=common,odds_identity=directed,regular_pairs=fresh)
    return A,B


def check(A,B,t):
    # Reweight the target law by a nonconstant bounded density.
    V = [x for x in A if A[x]+B[x]]
    omega = {x:(A[x]+B[x])/2 for x in V}
    theta = {x:A[x]/(2*omega[x]) for x in V}
    raw = {x:omega[x]*(1+sum(x)%3) for x in V}
    nu = {x:raw[x]/sum(raw.values()) for x in V}
    density = max(nu[x]/omega[x] for x in V)
    assert density<=3
    reg = weighted = excess = expected = 0
    cutoff = F(1,10)
    for x,y in product(V,repeat=2):
        a,b = A[x]*B[y],B[x]*A[y]
        g = F(x>y)+F(x==y,2)
        pay = (g*a+(1-g)*b)/2
        reg += max(a,b)/2-pay
        wrong = abs(g-(theta[x]>theta[y]))
        weighted += omega[x]*omega[y]*abs(theta[x]-theta[y])*wrong
        expected += nu[x]*nu[y]*abs(theta[x]-theta[y])*wrong
        if a+b:
            margin = abs(a-b)/(2*(a+b))
            assert abs(theta[x]-theta[y])<=2*margin
            if margin<cutoff:
                excess += nu[x]*nu[y]*abs(theta[x]-theta[y])*wrong
        else:
            assert theta[x]==theta[y]
    assert reg==2*weighted and expected<=density**2*weighted and excess<=2*cutoff
    emit("changed law",time=t,pairs=len(V)**2,regret=float(reg),growth=float(expected/weighted),
         max_bound=float(density**2))


for t in (1,2,4,8):
    A,B = marked(t)
    check(A,B,t)

g = F(1,4)
vals = [0,g**30,g**10,g**6,g**5,g**4,F(1),g**(-1),g**(-2)]
tested = saturated = 0
for x,y,d in product(vals, repeat=3):
    if not (x>=g**5 and g**6<=d<=g**(-1)):
        continue
    bound = lambda r:max(g**20,min(g**(-20),r))
    first = bound(d/x)
    second = bound(d/y) if y else g**(-20)
    new = x*first/second
    if y>=g**5:
        assert new==y
    else:
        assert new<=g**5
    tested += 1
    saturated += new!=y
emit("first crossing",cases=tested,clipped=saturated)
def log_threshold():
    # Calibrated odds on a dyadic scale, including endpoints with missing mass.
    odds = [F(2)**i for i in range(-32,33)]
    theta = [x/(1+x) for x in odds]
    tiny = maximal = sharp = 0
    for i,j in product(range(len(odds)),repeat=2):
        a,b = theta[i]*(1-theta[j]),theta[j]*(1-theta[i])
        margin = abs(a-b)/(2*(a+b))
        assert a/b==F(2)**(i-j)
        score_i,score_j = (max(-20,min(20,z-32)) for z in (i,j))
        if margin<=F(1,4):
            assert abs(score_i-score_j)<=8*margin
            tiny += 1
        if abs(score_i-score_j)>=4:
            assert margin>=F(1,8)
            sharp+=1
        maximal+=1
    emit("log comparison",pairs=maximal,small=tiny,large=sharp)


log_threshold()
