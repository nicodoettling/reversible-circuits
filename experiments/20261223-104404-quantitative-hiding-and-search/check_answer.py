"""Direct optimization over all answers for the two- and three-history games."""
from fractions import Fraction as Q
from itertools import product
from check_prefix import emit


def laws():
    for a,b,c in product(range(3),repeat=3):
        K=[[Q(0) for _ in range(3)] for _ in range(3)]
        for (i,j),k in zip(((0,1),(0,2),(1,2)),(a,b,c)):
            K[i][j]=K[j][i]=Q(k,8)
        for i in range(3):
            K[i][i]=1-sum(K[i])
        yield K


def game(number):
    cases=0
    strict=0
    for K in laws():
        for x in range(3):
            u=K[x] if number==3 else [sum(K[x][z]*K[z][i] for z in range(3)) for i in range(3)]
            choices=[]
            for ids in product(range(3),repeat=number):
                mass=Q(1)
                for i in ids:
                    mass*=u[i]
                if mass:
                    choices.append((ids,mass))
            for f in product((Q(0),Q(1,2),Q(1)),repeat=3):
                g=[sum(p*r for p,r in zip(row,f)) for row in K]
                m=sum(p*r for p,r in zip(u,g))
                A=sum(p*(r-m)**2 for p,r in zip(u,g))
                B=sum(u[i]*K[i][y]*(f[y]-g[i])**2 for i,y in product(range(3),repeat=2))
                N=2*(2*number+1)
                pay=[[Q(1,2)+(2*number*(a-m)*(z-m)-(z-m)**2)/N for z in f] for a in g]
                assert all(0<=p<=1 for row in pay for p in row)
                hon=sum(u[i]*K[i][y]*pay[i][y] for i,y in product(range(3),repeat=2))
                opt=sum(mass*max(sum(pay[i][y] for i in ids)/number for y in range(3))
                        for ids,mass in choices)
                assert hon==Q(1,2)+((2*number-1)*A-B)/N
                assert opt<=Q(1,2)+number*A/N
                assert (hon-opt)*N>=(number-1)*A-B
                strict+=int(opt<Q(1,2)+number*A/N)
                cases+=1
    emit("honest and optimized common payoffs",arms=number,cases=cases,strict_upper_bound=strict)


def growth():
    fib=[0,1]
    for _ in range(101):
        fib.append(fib[-1]+fib[-2])
    cases=0
    for r in range(3,102):
        assert fib[r-2]>=2**((r-3)//2)
        for d in (Q(0),Q(1,2**21),Q(1,4)):
            for e in (Q(0),Q(1,2**40),Q(1,8)):
                a,b=d,Q(0)
                for _ in range(3,r+1):
                    a,b=b,max(Q(0),a+b-e)
                assert b>=fib[r-2]*(d-e)-fib[r-1]*e
                assert d<=b/fib[r-2]+3*e
                cases+=1
    emit("Fibonacci estimate with nonnegative increments",cases=cases)


def holds():
    prob_change=Q(1,2)*(1-Q(3,4*24))
    assert 2*prob_change==Q(62,64)<Q(63,64)
    for n in (26,64,1000,10000,100000):
        p=Q(1)
        for k in (3,6,9):
            for i in range(3):
                p*=Q(n-k-i,n-i)
        if n>=1000:
            assert p>Q(3,4)
        emit("probability of four disjoint gates",width=n,numerator=p.numerator,
             denominator=p.denominator,max_fraction_changes=str(prob_change))


if __name__=="__main__":
    game(2)
    game(3)
    growth()
    holds()
