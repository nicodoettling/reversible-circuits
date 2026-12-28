"""Additional sparse class at four letters. Same conventions as sparse.py."""
from sparse import *
def test():
    seen={}
    counts=Counter()
    for m in (3,4):
        for loss in range(m-1,6 if m==4 else 5):
            n=m*3-loss
            for w in words(m,loss):
                if not connected(w) or reducible(w):continue
                p=forms(w,n)
                edges=[(i,)+u for i,u in p]
                if not connected(edges) or len({i for x in edges for i in x})!=n:
                    counts['split']+=1
                    if counts['split']<=3:emit(w=w,terms=p,split=True)
                    continue
                key,v,u,q=canon(w,p,n)
                z=seen.setdefault(key,v)
                if z!=v or u is not None:
                    counts['ambiguous']+=1
                    if counts['ambiguous']<=3:emit(w=w,other=u or z,terms=key,v=v)
                else:counts['matched']+=1
            emit(m=m,loss=loss,cumulative=dict(counts),classes=len(seen))
if __name__=="__main__":test()
