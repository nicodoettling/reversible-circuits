"""Exact finite checks for time shifts and the conditional energy identity."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from check_prefix import emit


def scalar():
    tests = spectra = 0
    for j in range(1,13):
        for m in range(1,10):
            for x in map(lambda t:Q(t,12),range(13)):
                left = x**j*sum(comb(j+i-1,i)*(1-x)**i for i in range(m))
                right = (1-x)**m*sum(comb(m+a-1,a)*x**a for a in range(j))
                assert left+right==1
                tests += 1
    for T in range(1,29):
        for k in range(17):
            x = Q(k,16)
            assert T*x**(2*T)*(1-x) <= x**T*(1-x**T)
            assert T*(1-x)-1+x**T == (1-x)**2*sum(
                (T-1-j)*x**j for j in range(T-1))
            spectra+=1
    emit("backward difference polynomial, energy and spectrum", cases=tests,
         spectral=spectra)


n = 3
states = range(n)
I = [[Q(a==b) for b in states] for a in states]


def avg(r,s):
    return [[(v+w)/2 for v,w in zip(x,y)] for x,y in zip(r,s)]


def mm(A,B):
    return [[sum(A[i][k]*B[k][j] for k in states) for j in states] for i in states]


def control():
    # Two noncommuting heat baths on partitions of a three-point space.
    redraw = []
    for a,b in [(0,1),(1,2)]:
        redraw.append(avg(I,[I[b if z==a else a if z==b else z] for z in states]))
    assert mm(*redraw) != mm(*redraw[::-1])
    K = avg(I,avg(*redraw))
    pw = [I]
    for _ in range(17):
        pw.append(mm(K,pw[-1]))
    def dist(a,b):
        return sum(abs(a[x][y]-b[x][y]) for x,y in product(states,repeat=2))/(2*n)
    names = joint = marked = 0
    for T in (1,2,4,8):
        P = pw[T]
        dt = dist(P,pw[T+1])
        db = sum(dist(P,mm(R,P)) for R in redraw)/2
        assert dt<=db/2
        # The optimal unmarked quadratic comparison is obtained by exhaustive tests.
        beta = [mm(R,P) for R in redraw]
        clock_sq = 0
        triples = list(product(states,repeat=3))
        for test in range(1<<9):
            f = [[(test>>(n*x+y))&1 for y in states] for x in states]
            g = [[sum(P[u][v]*f[x][v] for v in states) for u in states] for x in states]
            direct = sum(g[x][x]**2 for x in states)/n
            late = sum(P[x][u]*g[x][u]**2 for x,u in product(states,repeat=2))/n
            clock_sq = max(clock_sq,abs(late-direct))
            for kernel,cost in ((P,3*T),(K,12*T+8),(redraw[0],4*(12*T+8))):
                ev = sum(P[x][u]*kernel[u][v]*(g[x][u]-g[x][v])**2
                         for x,u,v in triples)/n
                assert ev<=cost*dt
                joint+=1
            if T<=4:
                # The signed energy difference uses the original h on the two words.
                D = sum(P[x][u]*K[u][v]*(f[x][u]-f[x][v])**2
                        for x,u,v in triples)/(2*n)
                W = sum(P[x][u]*P[x][v]*(f[x][u]-f[x][v])**2
                        for x,u,v in triples)/(2*n)
                assert W<=T*D+20*T**3*db
                marked+=1
            names+=1
        assert dist(P,pw[2*T])<=clock_sq<=2*T*db and db*db<=48*clock_sq
    emit("two continuations, conditional changes and marked comparisons",
         tests=names, conditional=joint, energy=marked)
def coincidence():
    count = 0
    for w in range(1,4):
        for v in product((Q(0),Q(1,2),Q(1)),repeat=2*w):
            p = [[v[2*i+b] for b in (0,1)] for i in range(w)]
            usual = (sum(v)/(2*w))**2
            shared = sum(p[i][a]*p[j][a if i==j else b]
                         for i,j in product(range(w),repeat=2)
                         for a,b in product((0,1),repeat=2))/(4*w*w)
            assert shared-usual == sum((a-b)**2 for a,b in p)/(4*w*w)
            count += 1
    emit("reuse a coin exactly on a collision of starts", cases=count)


if __name__ == "__main__":
    scalar()
    control()
    coincidence()
