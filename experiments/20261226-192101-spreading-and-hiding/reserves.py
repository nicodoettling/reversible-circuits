"""Independent check of the short centralizing subproblems and literal searches."""
import json
from pathlib import Path
import itertools as it
import sys
from compose import truth,w,unpack,basic,number
from assemble import small

def emit(**row):print(json.dumps(row),flush=True)

def trial(root,name,tag=None,n=6):
    label=tag or name
    inputs=Path(name+'.in').read_text().splitlines()
    paths=(root/(label+'.paths')).read_text().splitlines()
    logs=(root/(label+'.log')).read_text().splitlines()
    assert len(inputs)==len(paths)==len(logs)
    exact=tag is not None
    abc=[number[a,b,t] for t in range(n) for b in range(1,n) for a in range(b) if t!=a and t!=b]
    won=set()
    for x,path,log in zip(inputs,paths,logs):
        j,m,*opt,u,v=x.split()
        i,m=int(j),int(m)
        u,v=w(u),w(v)
        ii,*nums=map(int,path.split())
        assert ii==i and log.startswith('id '+j+' ')
        equal=truth(u)==truth(v)
        if not equal:
            assert not nums and (name,i) in {('swaps',7),('conjugate',4)}
        moves=0
        if nums:
            if not exact:
                p=basic([unpack(z) for z in nums])
                assert p[0]==u and p[-1]==v
                assert all(small(a,b) for a,b in it.pairwise(p))
            else:
                def unfold(z):
                    letters=[]
                    for _ in range(m):
                        z,d=divmod(z,len(abc))
                        letters.append(abc[d])
                    assert z==0
                    return tuple(letters)
                p=[unfold(z) for z in nums]
                assert p[0]==u+(u[0],)*(m-len(u)) and p[-1]==v+(v[0],)*(m-len(v))
                for a,b in it.pairwise(p):
                    used=[r for r,(g,h) in enumerate(zip(a,b)) if g!=h]
                    assert max(used)-min(used)<4
            assert all(len(t)<=m and truth(t)==truth(u) for t in p)
            won.add(ii)
            moves=len(p)-1
        emit(case=label,query=i,slots=m,width=n,products_equal=equal,found=bool(nums),replay_edges=moves,diagnostic=log)
    return won

def main(folder):
    root=Path(folder)
    for name in ('tight','toggle','swaps','conjugate','reuse','bunts','pairs'):
        trial(root,name)
    c=trial(root,'custody')
    emit(case="three required subproblems",counts=[sum(j in c for j in range(3*i,3*i+3)) for i in range(27)])
    for n in (5,6):
        trial(root,'extra','extra'+str(n),n)
    trial(root,'group','group',6)
if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    main(sys.argv[1])
