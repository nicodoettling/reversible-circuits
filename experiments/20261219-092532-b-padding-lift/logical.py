"""Finite-time heat bath on a succinct transposition word, with exact unranking."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import product, combinations
from math import comb
from random import Random
import json
import sys
from check import code, E, run


def report(**info):
    print(json.dumps(info,sort_keys=True),flush=True)


def left(pair, perm):
    """Multiply a sparse permutation on the left by pair."""
    a,b=pair
    swap = {a: b, b: a}
    result = {}
    for i in perm.keys() | {a,b}:
        x = perm.get(i,i)
        y = swap.get(x,x)
        if i != y:
            result[i] = y
    return result


def evaluate(word):
    p={}
    for pair in reversed(word):
        p=left(pair,p)
    return p


def canonical(perm):
    vertices=sorted(perm)
    index={x:i for i,x in enumerate(vertices)}
    return tuple(index[perm[x]] for x in vertices)


def outside(j,moved):
    for i in moved:
        if j<i:
            break
        j+=1
    return j


def categories(n,perm):
    moved=sorted(perm)
    f=n-len(moved)
    for a,b in combinations(moved,2):
        yield (a,b),1,0
    if f:
        y=outside(0,moved)
        for a in moved:
            yield (a,y),f,1
        if f>=2:
            yield (y,outside(1,moved)),comb(f,2),2


@lru_cache(None)
def count(n,r,key):
    if not r:
        return int(not key)
    if len(key)>2*r:
        return 0
    p=dict(enumerate(key))
    return sum(weight*count(n,r-1,canonical(left(pair,p)))
               for pair,weight,_ in categories(n,p))


def unrank(n,r,perm,rank):
    """One word for each integer in [0,count)."""
    answer=[]
    for slots in range(r,0,-1):
        moved=sorted(perm)
        for pair,multiplicity,kind in categories(n,perm):
            ways=count(n,slots-1,canonical(left(pair,perm)))
            if rank>=multiplicity*ways:
                rank-=multiplicity*ways
                continue
            j,rank=divmod(rank,ways)
            if kind==1:
                pair=pair[0],outside(j,moved)
            if kind==2:
                # The pairs with larger index v start at choose(v,2).
                lo,hi=1,n-len(moved)
                while hi-lo>1:
                    mid=(lo+hi)//2
                    if comb(mid,2)<=j:
                        lo=mid
                    else:
                        hi=mid
                pair=outside(j-comb(lo,2),moved),outside(lo,moved)
            pair=tuple(sorted(pair))
            answer.append(pair)
            perm=left(pair,perm)
            break
        else:
            raise ValueError('rank outside fiber')
    assert not perm and rank==0
    return tuple(answer)


class Compact:
    def __init__(self,width,gates):
        self.k=width
        self.n=1<<width
        self.block=self.n//8
        self.length=len(gates)*self.block
        self.gates=gates
        self.changes={}

    def original(self,i):
        block,rank=divmod(i,self.block)
        b,c,u=self.gates[block]
        x=(1<<b)|(1<<c)
        for j in reversed(range(self.k)):
            if j not in (b,c,u):
                x|=(rank&1)<<j
                rank>>=1
        return x,x|(1<<u)

    def at(self,i):
        return self.changes[i] if i in self.changes else self.original(i)

    def step(self,rng):
        if rng.randrange(2)==0 or self.length<3:
            return None
        r=rng.randint(3,min(5,self.length))
        i=rng.randrange(self.length-r+1)
        old=tuple(self.at(index) for index in range(i,i+r))
        p=evaluate(old)
        new=unrank(self.n,r,p,rng.randrange(count(self.n,r,canonical(p))))
        assert evaluate(new)==p
        for index,pair in enumerate(new,i):
            if pair==self.original(index):
                self.changes.pop(index,None)
            else:
                self.changes[index]=pair
        return i,old,new


    def prefix(self,block,end):
        """Guarded prefix through ranks [0,end), in lexicographic order."""
        k=self.k
        s,t=k,k+1
        b,c,u=self.gates[block]
        free=[j for j in range(k) if j not in (b,c,u)]
        labels=[(s,),(b,),(c,)]
        aux=list(range(k+2,2*k+1))
        if end==self.block:
            return E(t,u,labels,aux)
        answer=[]
        for i,j in enumerate(free):
            if (end>>(len(free)-1-i))&1:
                answer+=E(t,u,labels+[(s,j)],aux)
                labels.append((j,))
            else:
                labels.append((s,j))
        return answer

    def emit_block(self,block):
        """Native code. The optional constant-length slack is omitted."""
        start=block*self.block
        changes=sorted(i-start for i in self.changes if start<=i<start+self.block)
        cursor=0
        answer=[]
        for index in changes+[self.block]:
            if cursor<index:
                answer+=self.prefix(block,cursor)[::-1]+self.prefix(block,index)
            if index!=self.block:
                answer+=code(self.k,*self.changes[start+index])
                cursor=index+1
        return answer


def component(word,n):
    groups=[{i} for i in range(n)]
    for a,b in word:
        part=groups[a]|groups[b]
        for x in part:
            groups[x]=part
    return tuple(sorted((tuple(sorted(s)),sum(a in s for a,_ in word))
                        for s in {frozenset(s) for s in groups}))


def direct(word,n):
    images=list(range(n))
    for a,b in word:
        images[a],images[b]=images[b],images[a]
    return {x:y for x,y in enumerate(images) if x!=y}


def audit(n):
    letters=list(combinations(range(n),2))
    total=0
    for r in range(6):
        fibers=defaultdict(set)
        for word in product(letters,repeat=r):
            p=direct(word,n)
            assert evaluate(word)==p
            fibers[tuple(p.items())].add(word)
        for key,words in fibers.items():
            p=dict(key)
            assert count(n,r,canonical(p))==len(words)
            assert {unrank(n,r,p,i) for i in range(len(words))}==words
            total+=len(words)
    report(test='all_ranks',n=n,r_max=5,words=total)
    for r,x,c in [(4,27,4)] if n==3 else ([(4,120,13),(6,3936,17)] if n==4 else []):
        identities=[w for w in product(letters,repeat=r) if not direct(w,n)]
        parts={component(w,n) for w in identities}
        assert len(identities)==count(n,r,())==x and len(parts)==c
        # Exact kernel symmetry follows from uniformity of each fiber.
        report(test='identity',n=n,r=r,words=len(identities),weighted_partitions=len(parts))


def walk(k,seed,attempts):
    rng=Random(seed)
    g,h=(0,1,2),(1,2,0)
    word=Compact(k,[g,h,h,g])
    explicit=None
    if k<=6:
        explicit=[word.original(j) for j in range(word.length)]
        assert not direct(explicit,word.n)
    windows=changes=peak=0
    for step in range(attempts):
        release=word.step(rng)
        if release is not None:
            i,old,new=release
            windows+=1
            changes+=int(old!=new)
            peak=max(peak,len(word.changes))
            assert peak<=5*(step+1)
            if explicit is not None:
                assert old==tuple(explicit[i:i+len(old)])
                explicit[i:i+len(new)]=new
                assert explicit==[word.at(j) for j in range(word.length)]
                assert not direct(explicit,word.n)
    if explicit is not None:
        lengths=[]
        for block in range(len(word.gates)):
            native=word.emit_block(block)
            lengths.append(len(native))
            p=direct(explicit[block*word.block:(block+1)*word.block],word.n)
            for x in range(1<<(2*k+1)):
                low=x%word.n
                expected=x^low^p.get(low,low) if ((x >> k) & 3) == 3 else x
                assert run(x,native)==expected
        report(test="native_compilation",k=k,seed=seed,lengths=lengths,
               block_checks=len(lengths)*(1<<(2*k+1)))
    report(test='finite_walk',k=k,seed=seed,attempts=attempts,L=word.length,
           redraws=windows,changed=changes,peak_exceptions=peak,final_exceptions=len(word.changes),
           full_enumeration=explicit is not None,verified_products=True)


def midpoint(b):
    counts=Counter()
    for chosen in combinations(range(2*b),b):
        x=0
        for i in chosen:
            x^=1<<(i//2)
        counts[x]+=1
    assert max(counts.values())*(1<<b) <= (2*b+1)*comb(2*b,b)
    assert len(counts)==1<<(b-1)
    report(test='midpoint',b=b,distinct=len(counts),subsets=sum(counts.values()),
           max_multiplicity=max(counts.values()))


if __name__=='__main__':
    report(python=sys.version.split()[0])
    for n in (2,3,4):
        audit(n)
    for b in (1,2,4,8):
        midpoint(b)
    for k in (4,6,64,128):
        for seed in range(19001,19004):
            walk(k,seed,128)
