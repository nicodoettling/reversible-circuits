"""Exact small tables, interpolation with corrupt answers, and weight checks."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from check_step import emit


def solve(M,b):
    # Positive definite normal equations.
    size=len(b)
    from math import lcm
    vals=[list(r)+[s] for r,s in zip(M,b)]
    scale=lcm(*(x.denominator for r in vals for x in r))
    rows=[[int(x*scale) for x in r] for r in vals]
    prev=1
    for i in range(size):
        p=rows[i][i]
        assert p>0
        for j in range(i+1,size):
            f=rows[j][i]
            for k in range(i+1,size+1):
                rows[j][k],remainder=divmod(p*rows[j][k]-f*rows[i][k],prev)
                assert remainder==0
        prev=p
    # Back substitution with the common denominator det.
    x=[0]*size
    for i in reversed(range(size)):
        r=rows[i]
        x[i],rem=divmod(r[-1]*prev-sum(r[j]*x[j] for j in range(i+1,size)),r[i])
        assert rem==0
    return [Q(a,prev) for a in x]



def decode(obs,d,eta):
    deg=5*d
    N=2*deg+1
    gram=[[eta**2*int(i==j) for i in range(N)] for j in range(N)]
    rhs=[Q(0)]*N
    for s,weight in enumerate(obs,1):
        p=[s**i for i in range(deg+1)]
        row=p+[-weight*v for v in p[:-1]]
        for j in range(N):
            rhs[j]+=weight*p[-1]*row[j]
            for k in range(N):
                gram[j][k]+=row[j]*row[k]
    return solve(gram,rhs)[deg]


def line(d,delta):
    H=1<<(14+2*d.bit_length())
    tables=[[2*(17*i+5+j)+1 for j in range(2)] for i in range(d)]
    target=tuple(i%2 for i in range(d))
    raw={w:1+sum((i+1)*v for i,v in enumerate(w)) for w in product(range(2),repeat=d)}
    p={w:Q(c,sum(raw.values())) for w,c in raw.items()}
    f={w:Q(2+sum(w),5+d) for w in raw}
    y=tuple(1-v for v in target)
    eta=Q(1,2**(200*d))
    obs=[]
    for s in range(1,16*d+1):
        weights={w:prod(Q(tables[i][c]+2*s*(c==target[i]),H)
                        for i,c in enumerate(w)) for w in raw}
        alpha=(1-delta)*f[y]+delta*sum(p[w]*f[w]*weights[w] for w in raw)
        beta=1-delta+delta*sum(p[w]*weights[w] for w in raw)
        val=alpha/beta
        obs.append(Q(int(s%3==0)) if s%4==0 else (val//eta)*eta)
    estimated=decode(obs,d,eta)
    error=abs(estimated-f[target])
    assert error<Q(1,2**(40*d))
    emit("noisy rational interpolation",D=d,delta=str(delta),queries=16*d,bad=4*d,
         correct_bits_at_least=40*d,root_posterior=str(f[y]),
         target_posterior=str(f[target]))


def report():
    H=4
    bases=[1,3,5,7]
    assert Counter({u:sum(2*max(i,j)-1==u for i,j in product(range(1,H+1),repeat=2))
                    for u in bases})==Counter({u:u for u in bases})
    prob=[Q(1,6),Q(1,3),Q(1,2)]
    forward=[Q(0),Q(1,2),Q(2,3)]
    assert sum(a*b for a,b in zip(prob,forward))==Q(1,2)
    original=sum(a*abs(b-Q(1,2)) for a,b in zip(prob,forward))
    for delta in [Q(1,2),Q(1,64)]:
        total=Q(0)
        obs=defaultdict(Q)
        conditional=defaultdict(Q)
        for v,y,u in product(range(3),range(3),product(bases,repeat=3)):
            chance=(1-delta)*(v==y)+delta*prob[y]*u[v]/H
            mass=prob[v]*chance/H**3
            total+=mass
            obs[y,u]+=mass
            conditional[y,u]+=mass*forward[v]
        assert total==1
        for (y,u),mass in obs.items():
            a=(1-delta)*forward[y]+delta*sum(prob[v]*forward[v]*u[v]/H for v in range(3))
            b=(1-delta)+delta*sum(prob[v]*u[v]/H for v in range(3))
            assert conditional[y,u]/mass==a/b
        assert all(sum(m for (z,u),m in obs.items() if z==y)==prob[y] for y in range(3))
        adv=sum(abs(conditional[z]-obs[z]/2) for z in obs)
        assert original*(1-delta)<=adv<=original
        emit("channel",posterior_identities=len(obs),delta=str(delta),
             original_excess=str(original),reported_excess=str(adv))


if __name__=="__main__":
    from collections import Counter, defaultdict
    report()
    for d,eps in product((1,2,3),(Q(1,2),Q(1,128))):
        line(d,eps)
