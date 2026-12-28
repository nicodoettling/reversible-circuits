"""Finite audit of the thermal and posterior calculations with exact probabilities."""
from fractions import Fraction as Q
from math import comb,prod
from itertools import product
from decimal import Decimal as D, localcontext
import json

def emit(**v):
    print(json.dumps(v,sort_keys=True),flush=True)

def compositions(total,n):
    if n==1:yield (total,);return
    for i in range(total+1):
        for v in compositions(total-i,n-1):yield (i,)+v

def swap():
    cases=shifts=classes=0
    with localcontext() as ctx:
        ctx.prec=55
        log={i:D(i).ln() for i in range(1,31)}
        for m in range(1,6):
            slots=range(m)
            for c in compositions(5,m):
                p=list(Q(j,5) for j in c)
                classes+=1
                u=Q(1,m)
                def dec(z):
                    return D(z.numerator)/D(z.denominator)
                def natural(z):
                    return log[z.numerator]-log[z.denominator]
                q=[(x+u)/2 for x in p]
                W=sum(dec(x-y)*natural(y/u) for x,y in zip(p,q))
                div=sum(dec(x)*natural(x/u) for x in p if x)
                assert div/4-D('1e-49')<=W<=div+D('1e-49')
                for mask in range(1<<m):
                    f=[mask>>i&1 for i in slots]
                    gap=sum((x-u)*y for x,y in zip(p,f))
                    if gap<0:continue
                    cases+=1
                    change=0
                    for shift in range(m):
                        def perm(i,s):
                            j=(i+shift)%m
                            if s and f[i] and not f[j]:return j,0
                            k=(i-shift)%m
                            if not s and not f[i] and f[k]:return k,1
                            return i,s
                        A=B=0
                        for i,s in product(slots,[0,1]):
                            j,t=perm(i,s)
                            assert perm(j,t)==(i,s)
                            if s>t:A+=p[i]
                            if s<t:B+=p[i]
                        assert A+B<=1
                        change+=A-B
                        shifts+=1
                    assert change==m*gap
                    if gap:
                        delta=Q(1,8)
                        while delta>gap/4:delta/=2
                        assert gap/8<=delta<=gap/4
                        assert 4*delta*(gap/2-delta)>=gap**2/8
                        a=gap
                        r=sum(f)
                        g=D(r)*dec(a).exp()
                        tilt=g/(g+D(m-r))
                        energy=dec(a)*(dec(gap+Q(r,m))-tilt)
                        assert energy+D('1e-49')>=dec(gap)**2/4
    emit(classes=classes,swaps=shifts,oriented_scores=cases)

def path():
    base=[Q(3,8),Q(1,8),Q(3,8),Q(1,8)]
    def test(mu):
        counts=0
        total=back=diff=0
        values=[[1,4,3,7],[2,5,8,1],[9,1,1,9]]
        def prob(i,x,y):
            side=x^(1<<(i%2))
            if y not in (x,side):return 0
            return Q(values[i][y],values[i][x]+values[i][side])
        for z in product(range(4),repeat=4):
            fw=prod(prob(i,z[i],z[i+1]) for i in range(3))
            if not fw:continue
            counts+=1
            rv=prod(prob(i,z[i+1],z[i]) for i in range(3))
            expw=prod(Q(values[i][z[i]],values[i][z[i+1]]) for i in range(3))
            assert rv==fw*expw
            total+=mu[z[0]]*fw*expw
            back+=mu[z[-1]]*rv
            diff+=sum((mu[x]-mu[y])*rv for x,y in zip(z,z[1:]))
        assert total-back==diff and back==1
        return dict(trajectories=counts,exponential_mean=str(total))
    a=test([Q(1,4)]*4)
    assert a['exponential_mean']=='1'
    emit(equilibrium=a,perturbed=test(base))

def gates():
    for op in [lambda a,b:2*a+2*b-3,lambda a,b:2*a+2*b-1,
               lambda a,b:2*a-1,lambda a,b:1-2*a]:
        data={}
        for a,b in product([0,1],repeat=2):
            z=Q(2)**(30*op(a,b))
            data[a,b,1]=z/(1+z)
            data[a,b,0]=1/(1+z)
            assert data[a,b,1]+data[a,b,0]==1
            assert min(data[a,b,1],data[a,b,0])<=Q(1,1<<30)
        # Vanishing three-way interaction in log weights.
        assert prod(x for v,x in data.items() if sum(v)%2)==prod(x for v,x in data.items() if not sum(v)%2)
    q=Q(1,16);d=1-2*q
    coeff=[Q(15,196)-Q(45,98)*j/7+Q(192,49)*j*(j-1)/42-
               Q(128,49)*j*(j-1)*(j-2)/210 for j in range(8)]
    assert min(coeff)==1-max(coeff)==Q(15,1372)
    # Expand in the monomial basis.
    poly=[sum(coeff[j]*comb(7,j)*comb(7-j,k-j)*(-1)**(k-j)
              for j in range(k+1)) for k in range(8)]
    assert not any(poly[4:])
    for x in (q,1-q):
        assert sum(c*x**j for j,c in enumerate(poly))==x
        assert sum(c*j*x**(j-1) for j,c in enumerate(poly) if j)==0
    for i in range(201):
        p=Q(i,200);z=(p-q)/d
        assert sum(c*p**j for j,c in enumerate(poly))==q+d*(3*z*z-2*z**3)
    emit(gate_types=4,coefficients=[str(x) for x in coeff],polynomial=[str(x) for x in poly])

def clock():
    for t in range(1,301):
        den=2**t
        near=[Q(comb(t,i),den) for i in range(t+1)]
        prev=[Q(comb(t-1,i),den//2) for i in range(t+1)]
        assert all(x<=2*y for i,(x,y) in enumerate(zip(near,prev)) if 4*i<=3*t)
        assert sum(abs(x-y) for x,y in zip(near,prev))==max(prev)
    emit(clocks=300)
if __name__=="__main__":
    gates()
    path()
    swap()
    clock()
