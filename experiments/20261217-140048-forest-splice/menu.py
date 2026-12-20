"""Small cards implement a weighted choice with a bounded bit budget."""
from math import comb
from pathlib import Path
import sys

BASE=Path(__file__).resolve().parents[1]/'20261216-224903-all-length'
sys.path.insert(0,str(BASE))
from all_length import Tables


class Menu:
    """An occupied card is specified by its height and short column."""
    def __init__(self,choices):
        self.choices=tuple(choices)
        assert self.choices and all(v>0 for key,v in self.choices)
        self.total=sum(w for key,w in self.choices)
        self.top=self.total.bit_length()-1
        self.bits=(16*len(self.choices)-1).bit_length()
        self.K=1<<self.bits
        mask=(1<<(self.top+1))-1
        base=[]
        extra=[]
        self.first={}
        # Each copy of option i in a row of height j weighs 2^j.
        for key,w in self.choices:
            count,r=divmod((self.K//2)*w,mask)
            if count:
                self.first[key]=(self.top,len(base))
            base.extend([key]*count)
            extra.append((key,r))
        self.base=len(base)
        self.rows=[]
        for j in range(self.top+1):
            row=base.copy()
            for key,r in extra:
                if r>>j&1:
                    self.first.setdefault(key,(j,len(row)))
                    row.append(key)
            assert 3*self.K<=16*len(row)<=9*self.K
            self.rows.append(tuple(row))
        assert len(self.first)==len(self.choices)

    def label(self,state):
        j,col=state
        return self.rows[j][col]

    def move(self,state,direction,column):
        j=state[0]
        dest=min(self.top,max(0,j+(1 if direction<2 else -1 if direction==2 else 0)))
        return (dest,column) if column<len(self.rows[dest]) else state

    def step(self,state,rng):
        return self.move(state,rng.getrandbits(2),rng.getrandbits(self.bits))


class Shapes(Tables):
    """Connected and tagged counts, plus the residual forest with no free pairs."""
    def choices(self,n,t,table,part):
        for v,k,mass in super().choices(n,t,table,part):
            if part is self.C and (v==1 or (v,k)==(2,2)):
                continue
            yield v,k,mass

    def __init__(self,N,m):
        if N<2 or m<0 or m%2:
            raise ValueError('N>=2 and nonnegative even m required')
        self.Q=min(N,m)
        super().__init__(max(self.Q,2),m)
        self.N=N
        self.menus={}
        rows=[]
        factor=1
        for q in range(self.Q//2+1):
            if q:
                factor*=(2*q-1)*comb(m-2*q+2,2)
            for v in range(2*q,self.Q+1):
                rest=self.Z.get((v-2*q,m-2*q),0)
                if rest:
                    rows.append(((q,v),comb(N,v)*comb(v,2*q)*factor*rest))
        self.front=Menu(rows)
        self.total=self.front.total
        # Only state pairs reachable from the top or a connected component.
        pending=[('ordinary',v-2*q,m-2*q) for (q,v),_ in rows]
        while pending:
            key=pending.pop()
            mode,n,t=key
            if not n or key in self.menus:
                continue
            tagged=mode=='tagged'
            X,W=(self.A,self.T) if tagged else (self.Z,self.C)
            options=[]
            for a,k,mass in self.choices(n,t,X,W):
                if tagged:
                    for h,size in self.tag_counts(a,k):
                        options.append(((a,k,h),mass//W[a,k]*size))
                else:
                    options.append(((a,k,0),mass))
                pending.append((mode,n-a,t-k))
            for (a,k,h),_ in options:
                if a>1:
                    pending.append(('tagged',a-1,k-h))
            self.menus[key]=Menu(options)
            assert self.menus[key].total==X[n,t]
