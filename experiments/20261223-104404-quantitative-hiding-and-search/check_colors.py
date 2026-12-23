"""Exact controls for component interleavings and signed common transcripts."""
from itertools import permutations, product, combinations
from math import factorial
from fractions import Fraction as Q
from collections import Counter
from check_prefix import emit


def shapes(n,prev=1):
    if n==0:
        yield ()
    for i in range(prev,n+1):
        for r in shapes(n-i,i):
            yield (i,)+r


def interleave():
    checks=orders=energies=0
    for n in range(1,7):
        words=list(permutations(range(n)))
        for parts in shapes(n):
            labels=[]
            for j,m in enumerate(parts):
                labels.extend([j]*m)
            def inter(w):
                out=[]
                for c in [labels[a] for a in w]:
                    out.append(labels.index(c)+sum(labels[b]==c for b in out))
                return tuple(out)
            mass=Counter(inter(w) for w in words)
            assert len(set(mass.values()))==1
            orders+=len(mass)
            size=[parts[c] for c in labels]
            for k in range(1,min(3,n)+1):
                fall=factorial(n)//factorial(n-k)
                for slots in combinations(range(n),k):
                    count=Counter(tuple(w[i] for i in slots) for w in mass)
                    for items in permutations(range(n),k):
                        v=count[items]
                        weight=1
                        for z in items:
                            weight*=size[z]
                        assert v*fall<=weight*len(mass)
                        if weight==1:
                            assert v*fall==len(mass)
                        checks+=1
            val={w:sum((i+1)*(v+1) for i,v in enumerate(w))%7 for w in mass}
            mean=Q(sum(val.values()),len(mass))
            var=sum((x-mean)**2 for x in val.values())/len(mass)
            dif=0
            for w in mass:
                for i in range(n-1):
                    if labels[w[i]]!=labels[w[i+1]]:
                        other=w[:i]+(w[i+1],w[i])+w[i+2:]
                        dif+=(val[w]-val[other])**2
            assert var<=Q(2*n*n*dif,len(mass))
            energies+=1
    emit("component permutations and singleton marginals",comparisons=checks,distinct_orders=orders,
         variance_examples=energies)


def law():
    # The second queried coordinate depends on the first answer and on the history.
    words=list(product((0,1),repeat=4))
    def obs(i,y):
        a=y[i]
        return a,y[(i+1+a)%4]
    def p(i,y):
        return Q(1,16)+Q(1 if y[i] else -1,256)
    def m(y):
        return sum(p(j,y) for j in range(4))/4
    comparisons=0
    for i in range(4):
        for z in product((0,1),repeat=2):
            honest=sum(p(i,y) for y in words if obs(i,y)==z)
            got=Q()
            for j in range(4):
                signed=Counter()
                for y in words:
                    signed[obs(i,y),obs(j,y)]+=p(i,y)+p(j,y)-m(y)
                assert min(signed.values())>0 and sum(signed.values())==1
                got+=sum(v for (z1,z2),v in signed.items() if z1==z)/4
            assert got==honest
            comparisons+=1
    emit("adaptive answers with two changing partitions",cells=16,marginals=comparisons)


def empirical():
    cases=0
    for a,b,c in product((Q(1,4),Q(1,2),Q(3,4)),repeat=3):
        e=cost=mass=Q()
        for i,j,k in product((0,1),repeat=3):
            p=(a if i else 1-a)*(b if j else 1-b)*(c if k else 1-c)
            r=i+j-k
            e+=p*r
            if r not in (0,1):
                cost+=p
            else:
                mass+=p*r
        assert e==a+b-c and abs(mass-e)<=2*cost
        cases+=1
    emit("empirical signed update including failed draws",cases=cases)


def exponents():
    for a in range(1,100):
        alpha=Q(a,100)
        assert alpha/2-2*alpha/10>alpha/20>alpha/100
        assert (6-alpha+alpha/100-8+alpha/4)/2<-1+alpha
        assert alpha/100-alpha/4<0
    emit("strict exponent margins on a rational grid",cases=99)


if __name__=="__main__":
    interleave()
    law()
    empirical()
    exponents()
