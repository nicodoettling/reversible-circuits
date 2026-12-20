"""Stationary weight, level coupling and exact circulations of the local menus."""
from collections import Counter
import json
from menu import Menu,Shapes


def verify(M,full):
    K=M.K
    mass=Counter()
    for j,row in enumerate(M.rows):
        c=Counter(row)
        for key,w in M.choices:
            mass[key]+=c[key]<<j
            assert c[key]*M.total*4>=K*w-4*M.total
    assert mass==Counter({k:w*(K//2) for k,w in M.choices})
    assert M.base>=3*K//16 and M.base-len(M.choices)>=K//8
    for i in range(M.top):
        assert 2*len(M.rows[i+1])-len(M.rows[max(0,i-1)])>=K//8
    if not full:
        return
    cols=Counter()
    for j,row in enumerate(M.rows):
        for col in range(len(row)):
            x=(j,col)
            out=Counter(M.move(x,d,u) for d in range(4) for u in range(K))
            assert sum(out.values())==4*K
            for y,v in out.items():
                cols[y]+=v<<j
                if x!=y:
                    rev=sum(M.move(y,d,col)==x for d in range(4))
                    assert rev<<y[0]==v<<j
            assert cols[x]>0
    assert all(cols[j,c]==(4*K)<<j for j,row in enumerate(M.rows) for c in range(len(row)))
    for d in range(4):
        for u in range(K):
            rows=[M.move((j,0),d,u)[0] for j in range(M.top+1)]
            assert rows==sorted(rows)


if __name__=='__main__':
    for weights in [[1],[1,1],[1,3,7],[1,127],[100,1,1,7],[1,2**512+7]]:
        M=Menu(list(enumerate(weights)))
        verify(M,M.top<15)
        print(json.dumps(dict(test='weights',bits=M.top+1,options=len(weights),passed=True),sort_keys=True))
    for n,m in [(3,4),(4,4),(4,6),(6,6),(100,20)]:
        T=Shapes(n,m)
        cards=[T.front]+list(T.menus.values())
        for M in cards:
            verify(M,m<=6 and M.top<=16)
        print(json.dumps(dict(test='instances',n=n,m=m,menus=len(cards),passed=True,
                              entries=sum(len(row) for c in cards for row in c.rows)),sort_keys=True))
