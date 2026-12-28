"""Direct search for a native proof on the eight gate alphabet for the face."""
from collections import defaultdict
import itertools as it
import json
from colors import table

codes="aUdXVbSY"
def gates():
    return dict(zip(codes,[(0,3,4),(0,4,3),(2,3,4),(2,4,3),(1,2,3),(1,2,4),(0,1,3),(0,1,4)]))
def lookup():
    labels=gates()
    all_words=[''.join(t) for t in it.product(codes,repeat=4)]
    group=defaultdict(list)
    for word in all_words:
        group[table(tuple(labels[c] for c in word),range(5))].append(word)
    return {word:ordered for ordered in group.values() for word in ordered}
def action(word,x):
    g=gates()
    for c in word[::-1]:
        a,b,t=g[c]
        if x>>a&x>>b&1:x^=1<<t
    return x
def check(path):
    for x,y in it.pairwise(path):
        start=next(i for i in range(len(x)) if x[i]!=y[i])
        start=min(len(x)-4,start)
        assert x[:start]+x[start+4:]==y[:start]+y[start+4:]
        assert all(action(x[start:start+4],u)==action(y[start:start+4],u) for u in range(32))
def route(L,cl):
    roots=['aVYXYX'+'a'*(L-6),'VYXYXa'+'a'*(L-6)]
    links=[{r:None} for r in roots]
    sides=[[r] for r in roots]
    processed=[set(),set()]
    data=dict(letters=codes,length=L,cap=300000)
    def end(reason,path=None):
        data.update(reason=reason,visits=[len(link) for link in links],path=path)
        print(json.dumps(data),flush=True)
        return path is not None
    while all(sides):
        d=int(len(sides[1])<len(sides[0]))
        frontier=sides[d]
        sides[d]=[]
        for x in frontier:
            for i in range(L-3):
                mark=i,x[:i]+x[i+4:]
                if mark in processed[d]:continue
                processed[d].add(mark)
                for z in cl[x[i:i+4]]:
                    y=x[:i]+z+x[i+4:]
                    if y in links[d]:continue
                    links[d][y]=x
                    if y in links[1-d]:
                        paths=[]
                        for adj in links:
                            path=[]
                            v=y
                            while v is not None:
                                path.append(v)
                                v=adj[v]
                            paths.append(path)
                        path=paths[0][::-1]+paths[1][1:]
                        check(path)
                        return end("witness",path)
                    if len(links[d])>=300000:return end("cap")
                    sides[d].append(y)
    return end("closed")

if __name__=="__main__":
    cl=lookup()
    for m in (6,8,10,12):
        if route(m,cl):break
