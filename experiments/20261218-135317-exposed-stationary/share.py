"""One-input transformation. For use before the full compiler. No security claim."""
from boolean import T,apply
from itertools import product,combinations
from collections import Counter
import json,math,random,secrets
from pathlib import Path

def choices(n):
    return [T(i,j,t) for i,j in combinations(range(n),2) for t in range(n) if t!=i and t!=j]

def relay(n,g):
    i,j,k=g
    # Public convention chosen to contain the diagnostic on slot g.
    a=4 if n>4 and 4 not in g else next(x for x in range(n) if x not in g)
    return [T(i,j,a),T(i,a,k)]*2

def share(w,n,r,coin=secrets.randbits):
    assert n>=5 and r>=2
    alphabet=choices(n)
    out=[]
    for g in w:
        assert g in alphabet
        for t in alphabet:
            prefix=[coin(1) for _ in range(r-1)]
            for bit in prefix+[(sum(prefix)+int(g==t))%2]:
                out.extend(relay(n,t) if bit else [alphabet[0]]*4)
    return out+[alphabet[0]]*12

def tests():
    for r in [2,4,8]:
        subgroups=[[p for p in product([0,1],repeat=r) if sum(p)%2==b] for b in [0,1]]
        for j in range(r):
            a,c=[Counter(p[:j]+p[j+1:] for p in group) for group in subgroups]
            assert a==c and set(a.values())=={1}
        # A rational asymmetric detector with probabilities 1/5 and 4/5.
        chars=[sum(math.prod(5-2*(1+3*i) for i in p) for p in group) for group in subgroups]
        assert chars[0]-chars[1]==2**r*3**r
    for n in (5,6):
        rng=random.Random(778+n)
        for g in choices(n):
            word=share([g],n,4,rng.getrandbits)
            assert all(apply(word,x)==apply([g],x) for x in range(1<<n))
        print(json.dumps(dict(case='truth',n=n,letters=len(choices(n)),r=4,seed=778+n)))
    rows=[json.loads(line) for line in Path('share.jsonl').read_text().splitlines()]
    assert [r['seed'] for r in rows]==list(range(74101,74105))
    a,b=[sum(r['hits'][j] for r in rows) for j in (0,1)]
    gap=abs(b-a)/512
    radius=math.sqrt(math.log(40)/512)
    for r in (1,2,4,8):
        print(json.dumps(dict(case='combined',shares=r,hits=[a,b],N=512,
              plugin=gap**r,interval=[max(gap-radius,0)**r,min(gap+radius,1)**r])))
if __name__=='__main__':
    tests()
