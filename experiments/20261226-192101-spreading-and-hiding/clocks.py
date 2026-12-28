"""Exact coefficient checks for the two recovery arguments."""
from collections import Counter
import itertools
import json
from fractions import Fraction


def mul(x,y):
    p=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            p[i+j]+=a*b
    return p


def check_clocks():
    polynomials=atoms=ties=cases=0
    for b in range(1,6):
        for h in (4*b,8*b):
            now=[1]
            for k in range(1,13):
                new=mul(now,[1]*h)
                # (Id - zK) on the averaged response and the last-wait telescope on d.
                assert mul(new,[1,-1])==mul(now,[1]+[0]*(h-1)+[-1])
                assert sum(new)==h**k and len(new)==1+k*(h-1)
                if h**k<=120000:
                    literal=Counter(map(sum,itertools.product(range(h),repeat=k)))
                    assert all(literal[i]==a for i,a in enumerate(new))
                polynomials+=1
                now=new
                for T in range(k*h,(k+1)*h):
                    assert 1+k*(b+h)<=2*T
                    peaks=[i for i,a in enumerate(now) if a==max(now)]
                    ties+=len(peaks)>1
                    cases+=1
                    for m in peaks:
                        atoms+=1
                        assert now[m]*(T+1)>=sum(now)
                        # Sum of z^(j-m) over roots is T+1 on one residue, zero elsewhere.
                        p=[0]*(T+1)
                        for j,count in enumerate(now):
                            if (j-m)%(T+1)==0:
                                p[T-m+j]+=count
                        assert p==[0]*T+[now[m]]
    print(json.dumps(dict(kind="integer-clocks",powers=polynomials,tests=cases,atoms=atoms,ties=ties)))


def check_squares():
    tested=0
    labels=((0,0),(1,1),(1,0),(0,1),(2,0),(0,3))
    def sq(x,y):
        return sum((a-b)**2 for a,b in zip(x,y))
    def mean(xs):
        return tuple(Fraction(sum(y),len(xs)) for y in zip(*xs))
    def D(xs,ys):
        return Fraction(sum(sq(x,y) for x in xs for y in ys),len(xs)*len(ys))
    for m in range(1,5):
        for n in range(1,5):
            for xs in itertools.combinations_with_replacement(labels,m):
                for ys in itertools.combinations_with_replacement(labels,n):
                    assert sq(mean(xs),mean(ys))==D(xs,ys)-(D(xs,xs)+D(ys,ys))/2
                    tested+=1
    print(json.dumps(dict(kind="squares",comparisons=tested)))
if __name__=="__main__":
    check_clocks()
    check_squares()
