"""Exact controls for the time-direction reduction; no test of security."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial
from check_prefix import emit


def emitbits(v):
    return [a for a,b in zip(v[::2],v[1::2]) if a!=b]


def ways(n,b,ones,L):
    # Number of strings with fixed weight, and at least L unequal designated pairs.
    cnt=0
    for i in range(L,b//2+1):
        for j in range(b//2-i+1):
            t=ones-i-2*j
            if 0<=t<=n-b:
                cnt+=comb(b//2,i)*2**i*comb(b//2-i,j)*comb(n-b,t)
    return cnt


def extractor():
    checks=0
    for n in range(2,13):
        for b in range(2,n+1,2):
            c=Counter()
            for v in product(range(2),repeat=n):
                z=emitbits(v[:b])
                for L in range(len(z)+1):
                    c[sum(v),tuple(z[:L])]+=1
            for w in range(n+1):
                for L in range(b//2+1):
                    expected=ways(n,b,w,L)
                    for pat in product(range(2),repeat=L):
                        assert c[w,pat]*2**L==expected
                        checks+=1
    emit("Every extracted prefix at fixed weight, including shortage",cases=checks)


def reflection():
    checks=0
    for c in range(1,100):
        N=1<<(c-1).bit_length()
        for a in range(c):
            choices=[]
            for s in range(N):
                f=lambda x: (s-x)%c if s<c else x
                assert f(f(a))==a
                if s<c:
                    choices.append(f(a))
                checks+=1
            assert sorted(choices)==list(range(c))
    emit("Rank involution and one valid index per candidate",cases=checks)


def act(word,u):
    v=list(u)
    for a,b,t in reversed(word):
        v[t]^=v[a]&v[b]
    return tuple(v)


def rename(w,p):
    return tuple((*sorted([p[a],p[b]]),p[t]) for a,b,t in w)


def oriented():
    # Two real four-gate identity windows, one exterior trigger, two candidate
    # ranks. These small fields leave room for an exact 8! renaming check.
    A=(0,1,2)
    B=(0,1,3)
    reps=((A,A,B,B),(A,B,A,B))
    suffix=((0,1,5),(0,1,6))
    x=reps[0]+reps[1]+(A,B)+suffix
    y=reps[1]+reps[1]+(B,A)+suffix
    for u in product(range(2),repeat=8):
        assert act(x,u)==act(y,u)
    ones=(1,)*8
    v=act(x,ones)
    assert act(y,ones)==v
    # The targets in the trigger are themselves in the edited support.
    S={0,1,2,3}
    n=8
    b=4
    m=n-b
    k=len(S)
    rest=sum(v[r] for r in range(n) if r not in S)
    q=Q(comb(m,k),comb(n,k))*Q((m//2)**2,m*(m-1))*Q(
        ways(n-k,b,rest,2),comb(n-k,rest))
    got=Counter()
    signed=0
    for p in permutations(range(8)):
        if min(p[:4])<4:
            continue
        if not (p[2]<6<=p[3]):
            continue
        x1,y1=rename(x,p),rename(y,p)
        bits=emitbits(act(x1,ones)[:4])
        assert bits==emitbits(act(y1,ones)[:4])
        if len(bits)<2:
            continue
        i,s=bits
        lo=4*i
        choices=sorted(rename(z,p) for z in reps)
        def step(z):
            if z[8][2]>=6:
                return z
            a=choices.index(z[lo:lo+4])
            return z[:lo]+choices[(s-a)%2]+z[lo+4:]
        assert step(step(x1))==x1 and step(y1)==y1
        inv=tuple(p.index(j) for j in range(8))
        alt=rename(step(x1),inv)
        assert act(alt,ones)==v and alt[8:]==x[8:]
        assert alt[:lo]==x[:lo] and alt[lo+4:]==x[lo+4:]
        got[i,reps.index(alt[lo:lo+4])]+=1
        signed+=int(x==rename(x1,inv))-int(x==alt)
    assert len(got)==4
    assert all(Q(z,factorial(8))==q/4 for z in got.values())
    assert Q(signed,factorial(8))==q/2
    emit("Reduced fields on real equivalent Toffoli lists, all wire renamings",
         n=8,permutations=factorial(8),q=str(q),hits_per_mark_rank=list(got.values()),
         normalized_gap=str(Q(signed,factorial(8))/q))


def isolated():
    checks=0
    # Directly enumerate changes of one schedule coordinate, including holds.
    def count(s):
        return sum(a>=0 and all(abs(a-abs(z))>=4 for z in s[:i]+s[i+1:])
                   for i,a in enumerate(s))
    for w in [4,8,12]:
        symbols=tuple(range(1,w+1))+tuple(range(-w,0))
        for others in product(symbols,repeat=3):
            values=[count((x,)+others) for x in symbols]
            assert max(values)-min(values)<=5
            checks+=1
    # All orders on disjoint supports.
    letters=tuple((3*i,3*i+1,3*i+2) for i in range(4))
    orders=list(permutations(letters))
    for z in product(range(2),repeat=12):
        assert len({act(w,z) for w in orders})==1
    assert len({tuple(t for a,b,t in w) for w in orders})==24
    emit("Isolated updates, schedule differences and disjoint orders",
         schedules=checks,states=2**12,orders=len(orders))


if __name__=="__main__":
    extractor()
    reflection()
    oriented()
    isolated()
