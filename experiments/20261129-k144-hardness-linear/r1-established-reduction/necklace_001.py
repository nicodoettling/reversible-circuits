"""Exact weighted oriented cyclic-class rank for a layered free-product word source."""
from functools import lru_cache
from itertools import product


def add(target, *matrices):
    for matrix in matrices:
        for ij, x in matrix.items():
            target[ij] = target.get(ij, 0) + x
    return target


def mul(left, right):
    by_start = {}
    for (j,k), count in right.items():
        by_start.setdefault(j, []).append((k,count))
    ans = {}
    for (i,j), x in left.items():
        for k,y in by_start.get(j, ()):
            key = i,k
            ans[key] = ans.get(key,0) + x*y
    return ans


def digits(rank, length, size):
    ret = []
    for _ in range(length):
        rank, digit = divmod(rank,size)
        ret.append(digit)
    if rank:
        raise ValueError("rank outside fixed width")
    return tuple(reversed(ret))


def normal(word):
    out = []
    for a in word:
        if a < 0:
            continue
        if out and out[-1] == a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)


def necklace(word):
    core = normal(word)
    p = 0
    while 2*p+1 < len(core) and core[p] == core[-p-1]:
        p += 1
    core = core[p:len(core)-p]
    return min((core[i:]+core[:i] for i in range(len(core))), default=())


class Chart:
    """Cells list independent choices. Entries are words of equal positive slot length."""
    def __init__(self,cells,size=6):
        self.size = size
        self.alphabet = tuple(range(size))
        self.cells = tuple(tuple(tuple(w) for w in cell) for cell in cells)
        self.degree = sum(len(cell[0]) for cell in self.cells)
        self.edges = [[]]
        start = 0
        self.total = 1
        for cell in self.cells:
            if not cell or not cell[0] or any(len(w)!=len(cell[0]) for w in cell):
                raise ValueError("every cell needs positive equal duration")
            self.total *= len(cell)
            last = []
            for word in cell:
                u = start
                for a in word[:-1]:
                    v = len(self.edges)
                    self.edges.append([])
                    self.edges[u].append((a,v))
                    u = v
                last.append((u,word[-1]))
            start = len(self.edges)
            self.edges.append([])
            for u,a in last:
                self.edges[u].append((a,start))
        self.end = start
        identity = {(i,i):1 for i in range(start+1)}
        self.identity = identity
        # H[a] is return avoiding the edge labelled a from the current root.
        # H[-1] is unrestricted. Each positive step initiates a unique excursion.
        labels = (-1,)+self.alphabet
        H = {a:dict(identity) for a in labels}
        for i in range(start-1,-1,-1):
            starts = {a:{} for a in labels}
            for a,v in self.edges[i]:
                if a not in labels:
                    raise ValueError("invalid free-product mark")
                if a==-1:
                    starts[-1][v] = starts[-1].get(v,0)+1
                    continue
                for q in range(v,start):
                    x = H[a].get((v,q),0)
                    if x:
                        for b,r in self.edges[q]:
                            if b==a:
                                starts[a][r] = starts[a].get(r,0)+x
            for taboo in labels:
                for first,ways in starts.items():
                    if first==taboo and taboo>=0:
                        continue
                    for p,x in ways.items():
                        for j in range(p,start+1):
                            y = H[taboo].get((p,j),0)
                            if y:
                                H[taboo][i,j] = H[taboo].get((i,j),0)+x*y
        self.G = H[-1]
        self.F = {}
        for a in self.alphabet:
            edge = {}
            for i,row in enumerate(self.edges):
                for b,j in row:
                    if b==a:
                        edge[i,j] = edge.get((i,j),0)+1
            self.F[a] = mul(H[a],edge)

    def close(self,matrix):
        return sum(x*self.G.get((j,self.end),0) for (i,j),x in matrix.items() if i==0)

    @lru_cache(maxsize=None)
    def count_ge(self,k,threshold):
        """Count histories with cyclically reduced length k, minimum rotation >= threshold."""
        if k<0 or k>self.degree or threshold>=self.size**k:
            return 0
        if k==0:
            return self.G.get((0,self.end),0)
        bound = digits(max(0,threshold),k,self.size)
        @lru_cache(maxsize=None)
        def step(state,a):
            history = bound[:state]
            for j in range(state+1):
                if (not j or history[-j:]==bound[:j]) and a<bound[j]:
                    return -1
            history += (a,)
            for j in range(min(k-1,len(history)),0,-1):
                if history[-j:]==bound[:j]:
                    return j
            return 0
        core = {}
        for init in range(k):
            active = {}
            for a in self.alphabet:
                q=step(init,a)
                if q>=0:
                    active[a,a,q] = self.F[a]
            for _ in range(1,k):
                nxt={}
                for (first,last,state),mat in active.items():
                    for a in self.alphabet:
                        q=step(state,a)
                        if a!=last and q>=0:
                            prod = mul(mat,self.F[a])
                            if prod:
                                add(nxt.setdefault((first,a,q),{}),prod)
                active=nxt
            for (first,last,state),mat in active.items():
                if state==init and (k==1 or first!=last):
                    add(core.setdefault((first,last),{}),mat)
        ans=0
        for _ in range(1+(self.degree-k)//2):
            if not core:
                break
            nxt={}
            for (first,last),mat in core.items():
                ans+=self.close(mat)
                for a in self.alphabet:
                    if a!=first and a!=last:
                        prod=mul(self.F[a],mul(mat,self.F[a]))
                        if prod:
                            add(nxt.setdefault((a,a),{}),prod)
            core=nxt
        return ans

    def lower(self,k,rank):
        return self.count_ge(k,0)-self.count_ge(k,rank)

    def exact(self,k,rank):
        return self.count_ge(k,rank)-self.count_ge(k,rank+1)

    def locate(self,history_rank):
        if not 0<=history_rank<self.total:
            raise ValueError("history rank outside source")
        for k in range(self.degree+1):
            size=self.count_ge(k,0)
            if history_rank>=size:
                history_rank-=size
                continue
            lo,hi=0,self.size**k
            while hi-lo>1:
                mid=(lo+hi)//2
                if self.lower(k,mid)<=history_rank:
                    lo=mid
                else:
                    hi=mid
            return k,lo,history_rank-self.lower(k,lo)
        raise AssertionError("unaccounted source history")

    def unrank(self,history_rank):
        k,neck,within=self.locate(history_rank)
        fixed=list(self.cells)
        choices=[]
        for j,cell in enumerate(self.cells):
            for index,word in enumerate(cell):
                fixed[j]=(word,)
                count=Chart(fixed,self.size).exact(k,neck)
                if within<count:
                    choices.append(index)
                    break
                within-=count
            else:
                raise AssertionError("lost cyclic fiber history")
        return tuple(choices)

    def interval(self,word):
        key=necklace(word)
        r=0
        for a in key:
            r=r*self.size+a
        lo=sum(self.count_ge(k,0) for k in range(len(key)))+self.lower(len(key),r)
        return lo,lo+self.exact(len(key),r)
