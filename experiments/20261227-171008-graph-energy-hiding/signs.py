"""Literal switches, permutation stabilizers, and the two-step use of one spare pair."""
import json,sys,itertools
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
import island as q
from sparse import trace,commute
for row in map(json.loads,open('extras.jsonl')):
    if 'disconnected' not in row:continue
    U,V=(tuple(map(tuple,x)) for x in row['disconnected'])
    A,R,B,C,S=U
    assert S==R and V==(R,B,C,R,A)
    assert commute(B,C) and not commute(A,R)
    path=[U+(R,R),(A,R,B,R,R,C,R),(R,B,R,A,R,C,R),
          (R,B,R,R,C,R,A),(R,B,C,R,R,R,A),V+(R,R)]
    for x,y in itertools.pairwise(path):
        i=next(i for i in range(4) if x[:i]+x[i+4:]==y[:i]+y[i+4:])
        assert q.truth(x[i:i+4],9)==q.truth(y[i:i+4],9)
    B0={B,C}
    count=0
    targets=set()
    for p in itertools.permutations(range(9)):
        W=q.relabel(U,p)
        count+=int(W==U)
        if W in (U,V) or trace(W) in (U,V):targets.add((W==V,trace(W)==V))
    assert targets=={(False,False)}
    print(json.dumps(dict(stabilizer=count,distinct_per_side=362880//count,
                          disjoint_sides=True,path=path)))
