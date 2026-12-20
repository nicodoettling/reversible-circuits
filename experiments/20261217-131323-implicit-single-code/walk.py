"""One implicit identity. step() uses only short digits, flags and a cursor."""
import argparse
import json
from random import Random,SystemRandom


def cmp(a,b):
    return int(a>b)-int(a<b)


def make_cursor(book,rank=0,phase=0,reversible=False):
    return Cursor(book.space,(book.N-1).bit_length(),
                  (4096*(book.m+1)**2-1).bit_length(),rank,phase,reversible)


class Cursor:
    def __init__(self,V,width,head_bits,rank=0,phase=0,reversible=False):
        if not (0<=rank<V and width>0 and head_bits>0):
            raise ValueError('bad rank or width')
        b=max(1,(V-1).bit_length())
        self.h=min(b,head_bits)
        self.L=max(1,(b-self.h+width-1)//width)
        self.width=width
        self.first=b-self.h-(self.L-1)*width
        self.reversible=reversible
        self.pbits=(4*self.L-1).bit_length()
        self.head=rank>>(b-self.h)
        self.cap=(V-1)>>(b-self.h)
        self.digits=[]
        self.limit=[]
        for i in range(self.L):
            off=width*(self.L-1-i)
            mask=(1<<(width if i else self.first))-1
            self.digits.append((rank>>off)&mask)
            self.limit.append(((V-1)>>off)&mask)
        if not 0<=phase<(self.L+1 if reversible else 2*self.L):
            raise ValueError('bad cursor')
        self.phase=phase
        self.flags=[0]*self.L
        self.rebuild()

    def position(self):
        return min(self.phase,2*self.L-self.phase)

    def rebuild(self):
        i=self.position()
        left=right=0
        for j in range(i):
            left=left or cmp(self.digits[j],self.limit[j])
            self.flags[j]=left
        for j in range(self.L-1,i-1,-1):
            right=cmp(self.digits[j],self.limit[j]) or right
            self.flags[j]=right

    def read(self):
        x=self.head
        for i,d in enumerate(self.digits):
            x=(x<<(self.width if i else self.first))+d
        return x

    def high(self,i,value):
        left=self.flags[i-1] if i else 0
        right=self.flags[i] if i<self.L else 0
        ok=(cmp(value,self.cap) or left or right)<=0
        if ok:
            self.head=value
        return ok

    def edge(self,phase,u,value,v):
        """One crossing, with the three supplied proposed digits."""
        i=self.position()
        j=min(phase,2*self.L-phase)
        assert abs(i-j)==1
        a=min(i,j)
        assert 0<=value<1<<(self.width if a else self.first)
        assert 0<=u<1<<self.h and 0<=v<1<<self.h
        self.high(i,u)
        left=self.flags[a-1] if a else 0
        right=self.flags[a+1] if a+1<self.L else 0
        compare=cmp(value,self.limit[a])
        if (cmp(self.head,self.cap) or left or compare or right)<=0:
            self.digits[a]=value
        else:
            compare=cmp(self.digits[a],self.limit[a])
        self.flags[a]=(left or compare) if i<j else (compare or right)
        self.phase=phase
        ok=self.high(j,v)
        # Observable certificate for a left-to-right passage.
        before=(u<self.cap) if i==0 else (u!=self.cap)
        after=ok if j==self.L else v!=self.cap
        return before and after

    def step(self,rng):
        """Return a boolean for the optional external stopping monitor."""
        if not rng.getrandbits(1):
            return True
        i=self.position()
        if self.reversible:
            phase=i+(1 if rng.getrandbits(1) else -1)
            if not 0<=phase<=self.L:
                return True
        else:
            if not rng.getrandbits(self.pbits):
                if self.phase:
                    self.phase=2*self.L-self.phase
                return True
            phase=self.phase+1
            if phase==2*self.L:
                phase=0
        j=min(phase,2*self.L-phase)
        width=self.width if min(i,j) else self.first
        return self.edge(phase,rng.getrandbits(self.h),rng.getrandbits(width),
                         rng.getrandbits(self.h))


def exact(cursor,rng):
    """Stop at a certified passage. No rank read until the return."""
    if cursor.cap==0:
        return 0
    armed=False
    steps=0
    while True:
        i=cursor.position()
        ok=cursor.step(rng)
        j=cursor.position()
        steps+=1
        if j==i:
            continue
        armed=ok if i==0 else armed and ok
        if j==cursor.L and armed:
            return steps
        if j==cursor.L:
            armed=False


def main():
    from codebook import Grouped
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('N',type=int)
    parser.add_argument('m',type=int)
    parser.add_argument('--seed',type=int,help='only for reproducible tests')
    parser.add_argument('--reversible',action='store_true')
    parser.add_argument('--steps',type=int,help='fixed number of steps instead of exact stopping')
    parser.add_argument('--count',type=int,default=1)
    args=parser.parse_args()
    if args.N<2 or args.m<0 or args.m%2 or args.count<1 or (args.steps is not None and args.steps<0):
        parser.error('require N>=2, even m>=0, count>=1 and steps>=0')
    rng=SystemRandom() if args.seed is None else Random(args.seed)
    book=Grouped(args.N,args.m)
    cursor=make_cursor(book,reversible=args.reversible)
    for _ in range(args.count):
        t=args.steps
        if book.space==1:
            t=0
        elif t is None:
            t=exact(cursor,rng)
        else:
            for j in range(t):
                cursor.step(rng)
        w=book.decode(cursor.read())
        print(json.dumps(dict(steps=t,digits=cursor.L,bits=book.bits,
                              mode='fixed' if args.steps is not None else 'exact',
                              word=[(x+1,y+1) for x,y in w]),sort_keys=True))


if __name__=='__main__':
    main()
