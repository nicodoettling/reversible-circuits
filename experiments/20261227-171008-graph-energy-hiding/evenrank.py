"""Rank 3 and competing rank 1, all products, m <= 6.
Shards control memory. No probabilistic equality or discarded collisions.
"""
from eleven import *
from tempfile import TemporaryFile
from contextlib import ExitStack
from zlib import crc32
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island as q
from collections import Counter

def range_rows(n,m,shards,budget):
    all_rows=actual=mass=cmass=red=kept=size=0
    for w in words(m,3*m-n):
        all_rows+=1
        z=mult(w)
        mass+=z
        if not connected(w):continue
        actual+=1
        cmass+=z
        if reducible(w):continue
        red+=1
        if red%500000==0:
            print(n,m,red,kept,size,round(perf_counter()-begin,2),file=sys.stderr,flush=True)
        if budget and red>budget:
            emit(truncated=True,n=n,m=m,budget=budget,kept=kept,temp_bytes=size)
            return False
        if not simple(w,n):continue
        kept+=1
        key,options=align(w,n)
        assert key
        h=pack(key)
        o=shards[crc32(h)%len(shards)]
        for x in options:
            v=label(x)
            blob=struct.pack('<HH',len(h),len(v))+h+v
            o.write(blob)
            size+=len(blob)
    assert mass==total(m,n) and cmass==whole(m,n)
    emit(names=n,m=m,all=all_rows,connected=actual,all_mass=mass,connected_mass=cmass,
         reduced=red,retained=kept,temp_bytes=size)
    return True

def read(o):
    o.seek(0)
    t={}
    while z:=o.read(4):
        a,b=struct.unpack('<HH',z)
        h=o.read(a); y=o.read(b)
        assert len(y)==b
        s=t.get(h)
        if s is None:t[h]=y
        elif isinstance(s,bytes):
            if s!=y:t[h]={s,y}
        else:s.add(y)
    return t

def search_rank(n,N,budget):
    assert __debug__ and n in (4,6,8,10)
    with ExitStack() as context:
        shards=[context.enter_context(TemporaryFile(dir='/tmp/srday')) for _ in range(N)]
        for m in [n//2,n//2+1]:
            if not range_rows(n,m,shards,budget):return
        counts=Counter()
        types=Counter()
        sample={}
        for i,o in enumerate(shards):
            t=read(o)
            counts["classes"]+=len(t)
            for h,s in sorted(t.items()):
                if isinstance(s,bytes):continue
                v=sorted(map(unpack,s))
                assert all(pack(tuple(sorted(forms(x,n))))==h for x in v)
                assert len({q.truth(x,n) for x in v})==1
                S=[x for x in v if len(x)==n//2]
                L=[x for x in v if len(x)==n//2+1]
                assert len(S)<=1 and len(v)==len(S)+len(L)
                if S:counts["two_lengths"]+=1
                if len(L)==1:continue
                counts['multi']+=1
                counts['max']=max(counts['max'],len(L))
                a=components(L,4)
                b=components(L,5)
                if len(a)==1:continue
                counts['disconnected4']+=1
                counts['max4']=max(counts['max4'],len(a))
                if len(b)>1:
                    counts['disconnected5']+=1
                    counts['max5']=max(counts['max5'],len(b))
                r=sum(len(set(x))<len(x) for x in L)
                key=(len(a),len(b),bool(S),r>0,r<len(L))
                types[key]+=1
                sample.setdefault(key,L)
                if n<=8 or len(b)>1:emit(names=n,short=S,groups4=a,groups5=b)
            del t
        emit(names=n,summary=dict(counts),types=[dict(key=k,count=z,example=sample[k]) for k,z in sorted(types.items())])

if __name__=="__main__":
    begin=perf_counter()
    search_rank(*map(int,sys.argv[1:]))
