"""Exact finite comparisons for short-window interleaving and reverse martingales."""
from check_persistent import eval_word, rec
from check_prefix import emit
from collections import defaultdict, Counter
from itertools import product
from fractions import Fraction as Q
from math import sqrt


def crossing():
    classes = defaultdict(list)
    for U in product(range(3),repeat=4):
        classes[eval_word(U)].append(U)
    counts,groups,swaps = 0,0,0
    for m in (5,6):
        words = list(product(range(3),repeat=m))
        for cut in range(1,m):
            def record(w):
                return rec(w[:cut]),rec(w[cut:])
            for k in range(m-3):
                if not k<cut<k+4:
                    continue
                pre = defaultdict(list)
                post = defaultdict(list)
                for X in words:
                    U = X[k:k+4]
                    pre[record(X),U].append(X)
                    post[rec(X[:k]),rec(X[k+4:])].append((X[:k],X[k+4:]))
                for (cx,U),xs in pre.items():
                    a,b=xs[0][:k],xs[0][k+4:]
                    for V in classes[eval_word(U)]:
                        fine = {(X,X[:k]+V+X[k+4:]) for X in xs}
                        reconstructed = {(A+U+B,A+V+B)
                                         for A,B in post[rec(a),rec(b)]}
                        assert fine==reconstructed
                        assert len({record(Y) for X,Y in fine})==1
                        counts+=len(fine)
                        groups+=1
                for X in words:
                    for i in range(k,k+3):
                        if i==cut-1 or set(X[i:i+2])!={0,1}:
                            continue
                        Y=X[:i]+X[i:i+2][::-1]+X[i+2:]
                        assert record(X)==record(Y)
                        assert eval_word(X[k:k+4])==eval_word(Y[k:k+4])
                        swaps+=1
    emit("crossing word records with a single cut",lengths=[5,6],symbols=3,
         components=groups,proposal_edges=counts,compatible_swaps=swaps)


def measures():
    n=3
    runs=maximal=shift=0
    for a,b in product((0,1,2),repeat=2):
        K=[[Q(1)-Q(a,8),Q(a,8),Q(0)],
           [Q(a,8),Q(1)-Q(a+b,8),Q(b,8)],
           [Q(0),Q(b,8),Q(1)-Q(b,8)]]
        for initial in ([Q(1),Q(0),Q(0)],[Q(2,7),Q(1,7),Q(4,7)]):
            def step(h):
                return [sum(x*y for x,y in zip(row,h)) for row in K]
            prob=[initial]
            for _ in range(5):
                prob.append(step(prob[-1]))
            for test in product((-1,0,1),repeat=n):
                h=[test]
                for _ in range(5):
                    h.insert(0,step(h[0]))
                second = [sum(p*y*y for p,y in zip(v,f)) for v,f in zip(prob,h)]
                moments = Counter()
                for x in range(n):
                    moments[x,abs(h[0][x])]+=initial[x]
                for t in range(1,6):
                    nxt=Counter()
                    incr=0
                    for (x,z),p in moments.items():
                        for y,r in enumerate(K[x]):
                            if p*r:
                                nxt[y,max(z,abs(h[t][y]))]+=p*r
                                incr+=p*r*(h[t-1][x]-h[t][y])**2
                    assert second[t]-second[t-1]==incr
                    moments=nxt
                    maximal+=1
                    C=W=0
                    for x,y in product(range(n),repeat=2):
                        v,u=prob[t-1][x],prob[t][y]
                        C+=K[x][y]*(sqrt(v)*h[t-1][x]-sqrt(u)*h[t][y])**2
                        W+=K[x][y]*h[t][y]**2*(sqrt(v)-sqrt(u))**2
                    assert C<=1.5*W+3*float(incr)+1e-12
                    shift+=1
                assert sum(p*z*z for (_,z),p in moments.items())<=4*second[-1]
                runs+=1
    emit("path martingale maximal bound and spatial substitution",laws=runs,
         increments=maximal,comparisons=shift,tolerance=1e-12)


def norms():
    # Averages within {0,1} and {2,3}, K lazy symmetric, theta uniform.
    count = 0
    for k in (0,1,2):
        K = [[0 for _ in range(4)] for _ in range(4)]
        for i,j,r in ((0,1,2),(1,2,k),(2,3,2)):
            K[i][j]=K[j][i]=Q(r,8)
        for i in range(4):
            K[i][i]=1-sum(K[i])
        def step(h):
            return [sum(x*y for x,y in zip(row,h)) for row in K]
        def norm(h):
            return sum(x*x for x in h)/4
        def energy(h):
            return sum(K[i][j]*(h[i]-h[j])**2
                       for i,j in product(range(4),repeat=2))/4
        for a,b in product(range(-2,3),repeat=2):
            h=[a,-a,b,-b]
            f=[h]
            for _ in range(24):
                g=step(f[-1])
                assert energy(g)<=energy(f[-1])<=4*(norm(f[-1])-norm(g))
                f.append(g)
            for s in range(1,13):
                assert energy(f[2*s])*s<=4*norm(f[s])
                # Within each fiber the unnormalized gap comparison has Q=1.
                assert norm(f[s])*s<=4*norm(h)
                count+=1
    emit("centered score decay and energy monotonicity",cases=count,
         states=4,largest_delay=12)


if __name__=="__main__":
    crossing()
    measures()
    norms()
