"""Small independent checks on the rotation, public-seed elimination and entropy gap."""
import math
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from functools import reduce
import json

def emit(**data):
    print(json.dumps(data, sort_keys=True), flush=True)


def permutation_compose(x,y):
    return tuple(x[i] for i in y)


class Group:
    def __init__(self,n):
        self.items = list(permutations(range(n)))
        self.val = list(range(len(self.items)))
        self.size=len(self.items)
        self.mul = [[self.items.index(permutation_compose(x,y)) for y in self.items]
                    for x in self.items]
        self.inv=[r.index(0) for r in self.mul]
    def prod(self,z):
        return reduce(lambda a,b:self.mul[a][b], z, 0)
    def solve(self,goal,z,slot):
        l=self.inv[self.prod(z[:slot])]
        r=self.inv[self.prod(z[slot+1:])]
        z=list(z);z[slot]=self.prod([l,goal,r])
        return tuple(z)


def check_rotation(group):
    # Work in (G x J^3)^4 with G=J; evaluate actions on the rotated labels.
    # An affine action shifts by s and multiplies each entry on the left.
    def make(seed):
        tags = [[(seed+(j+2)*a+3*j*seed)%group.size for a in range(1,4)] for j in range(4)]
        b=[[(seed+1)%group.size if j==0 else group.inv[tags[j][j-1]]]+tags[j] for j in range(4)]
        return b
    def apply(b,vector):
        return [[group.mul[b[j][a]][vector[(j+1)%4][a]] for a in range(4)] for j in range(4)]
    cases=0
    for length in range(1,10):
        for seeds in product(range(2),repeat=length):
            letters=[make(i) for i in seeds]
            v=make(length+1)
            y=v
            for b in reversed(letters):
                y=apply(b,y)
            for j in range(4):
                for a in range(4):
                    listed=[b[(i+j)%4][a] for i,b in enumerate(letters)]
                    assert y[j][a]==group.prod(listed+[v[(j+length)%4][a]])
            cases+=1
    emit(test="rotation",group_order=group.size,cases=cases)


def full_window():
    # One physical track in the original construction, G=J=Z/2.
    # Exhaust all 2^13 inputs in each of four alignments.
    counts=[]
    for phase in range(4):
        histogram=Counter()
        for fields in product(range(2),repeat=13):
            x,*a=fields
            p=x
            for i in range(4):
                kind=(i+phase)%4
                if kind: p^=1-a[3*i+kind-1]
            y=tuple(sum(a[t::3])%2 for t in range(3))
            histogram[p,y]+=1
        assert len(histogram)==16 and set(histogram.values())=={512}
        counts.append(sum(histogram.values()))
    emit(test="local_bijection",phase_counts=counts,products=16,size=512)


def auxiliary(group, small):
    # Condition on every seed draw. Fix initial literals, including the old seed.
    # Enumerate both refresh orders and inspect the resulting final multiplicities.
    g=group
    cases=0
    for phase in range(4):
        role=[(i+phase)%4 for i in range(5)]
        fixed=[i for i in range(5) if role[i]==1]
        free=[i for i in range(5) if (role[i] in (0,2) if small else role[i]!=1)]
        initial_vals=list(product(g.val,repeat=len(fixed)+len(free))) if g.size==2 else [
            tuple((a*(b+2)+b*b)%g.size for b in range(5)) for a in range(3)]
        for vals in initial_vals:
            ini=[0]*5
            for j,v in zip(fixed+free,vals): ini[j]=v
            total=g.prod(ini)
            for order in [(0,1),(1,0)]:
                for fresh in product(g.val,repeat=2):
                    states=Counter({tuple(ini):1})
                    for start,seed in zip(order,fresh):
                        positions=list(range(start,start+4))
                        pivot,=[i for i in positions if i in fixed]
                        f=[i for i in positions if i in free]
                        new=Counter()
                        for state,weight in states.items():
                            for choices in product(g.val,repeat=len(f)-1):
                                t=list(state)
                                for j,v in zip(f,choices):t[j]=v
                                t[pivot]=seed
                                out=g.solve(total,t,f[-1])
                                new[out]+=weight
                        states=new
                    assert len(states)==g.size**(len(free)-1)
                    assert len(set(states.values()))==1
                    assert all(g.prod(y)==total for y in states)
                    assert all(len({y[j] for y in states})==1 for j in fixed)
                    cases+=1
    emit(test="seed_erasure",family="short" if small else "original",group_order=g.size,histories=cases)


def main_sequence(group, small):
    g=group
    cases=0
    for phase in range(4):
        role=[(i+phase)%4 for i in range(5)]
        piv=[i for i in range(5) if role[i]==0]
        active=[i for i in range(5) if role[i]<=1 or not small]
        masked=sorted(set(active)-set(piv))
        for x in range(g.size):
            word=[(i*x+i+1)%g.size if i in active else 0 for i in range(5)]
            total=g.prod(word)
            for order1 in [(0,1),(1,0)]:
                for order2 in [(0,1),(1,0)]:
                    hist=Counter({tuple(word):1})
                    for half,order in enumerate([order1,order2]):
                        for start in order:
                            win=range(start,start+4)
                            pivot,=[i for i in win if i in piv]
                            rows=[i for i in win if i in masked]
                            new=Counter()
                            for state,count in hist.items():
                                # The ideal half is uniform. In the genuine half
                                # use a deterministic sample of a fixed seed tape.
                                gen=(product(g.val,repeat=len(rows)) if half==0 else
                                     [tuple(g.inv[(j*x+start+1)%g.size] for j in rows)])
                                for values in gen:
                                    t=list(state)
                                    for j,v in zip(rows,values): t[j]=v
                                    out=g.solve(total,t,pivot)
                                    new[out]+=count
                            hist=new
                        assert len(hist)==g.size**((len(active) if half==0 else len(piv))-1)
                        assert len(set(hist.values()))==1
                        assert all(g.prod(z)==total for z in hist)
                        if half:
                            for j in masked: assert len({z[j] for z in hist})==1
                    cases+=1
    emit(test="main_half_invariant",family="short" if small else "original",
         group_order=g.size,cases=cases)


def sign_test(m,clock,small):
    # Signs of pivots are uniform; masked positions have mean b. Work with
    # raw product fibers and their conditional probabilities. This does
    # not use the eigenvalue lower bound to calculate the actual gap.
    w=m-3
    l=math.ceil(clock/w)
    b=1-Fraction(1,l)
    weights=[]
    for j in range(m):
        k=j%4
        p=Fraction(1,2) if k==0 else ((1+b)/2 if not small or k==1 else Fraction(1))
        weights.append([p,1-p])
    states={z:math.prod(ws[t] for ws,t in zip(weights,z))
            for z in product(range(2),repeat=m)}
    states={z:v for z,v in states.items() if v}
    assert sum(states.values())==1
    F={z:(-1)**z[0] for z in states}
    def apply_step(f):
        ans={z:f[z]*Fraction(1,2) for z in f}
        for i in range(w):
            key=lambda z:(z[:i],z[i+4:],sum(z[i:i+4])%2)
            v=Counter()
            mass=Counter()
            for z in f:
                k=key(z);v[k]+=states[z]*f[z];mass[k]+=states[z]
            for z in f:
                k=key(z);ans[z]+=v[k]/(2*w*mass[k])
        return ans
    g=F
    for _ in range(clock):
        g=apply_step(g)
    next_g=apply_step(g)
    gap=sum(states[z]*F[z]*(g[z]-next_g[z]) for z in states)
    beta=b**(1 if small else 3)
    lower=(1-beta)/(2*w)*(1-(1-beta**2)/(2*w))**(2*((clock+1)//2))
    assert gap>=lower>0
    emit(test="sign_identity",m=m,T=clock,family="short" if small else "original",
         exact_gap=str(gap),lower=str(lower))


def main():
    full_window()
    for n in (2,3):
        g=Group(n)
        check_rotation(g)
        for compact in (True,False):
            auxiliary(g,compact)
            main_sequence(g,compact)
    for m,T in ((5,8),(5,9),(6,13),(9,17)):
        for tiny in (True,False): sign_test(m,T,tiny)


if __name__=="__main__":
    main()
