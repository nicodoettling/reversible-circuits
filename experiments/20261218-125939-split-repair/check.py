"""Exact proofs-of-concept and reproducible summary of the conditional experiment."""
from collections import defaultdict
from itertools import combinations,product
from pathlib import Path
import math,platform,subprocess,hashlib,random,json,sys
from normalize import T,normalize,pad,bound,preprocess,conjugate,family
base=Path(__file__).resolve().parent
old=base.parent/'20261218-113701-public-identity-test'
sys.path.insert(0,str(base.parent/'20261218-110716-four-gate-hybrids'))
from local import alphabet,same

def emit(tag,**kw):
    print(json.dumps(dict(case=tag,**kw),sort_keys=True),flush=True)

def bits(n):
    rows=1<<n
    return [((1<<rows)-1)//((1<<(1<<i))+1)<<(1<<i) for i in range(n)]

def sim(w,n):
    xs=bits(n)
    for a,b,c in reversed(w):
        xs[c]^=xs[a]&xs[b]
    return tuple(xs)

def truth():
    for n in (5,6):
        w=tuple(range(n));t=n-1
        deg=0
        for xx in combinations(w[:-1],3):
            fam=family(xx,t,w)
            state=bits(n)
            i,j,k=xx
            state[t]^=state[i]&state[j]&state[k]
            assert all(sim(g,n)==tuple(state) for g in fam)
            assert len(set(normalize(g,t,w) for g in fam))==1
            deg+=len(fam)
        emit('relays',d=n,checked=deg)
    t=4; wires=tuple(range(5));gates=alphabet(5)
    fam=family((0,1,2),t,wires)
    pairs=0
    for a,b in product(gates,repeat=2):
        words=[(a,)+u+(b,) for u in fam]
        fixed={normalize(w,t,wires) for w in words}
        assert len(fixed)==1
        assert sim(words[0],5)==sim(fixed.pop(),5)
        pairs+=1
    emit('overlap',d=5,contexts=pairs,words=pairs*len(fam))
    # Every active assignment for every random instance. Include complex branches with
    # many uses of the same gate, backward data steps, noncommuting cubic labels.
    for seed in (8601,8602,8603):
        rng=random.Random(seed)
        n=8;w=tuple(range(n));t=7
        allg=alphabet(n)
        plain=[g for g in allg if t not in g[:2]]
        longest=0
        for j in range(500):
            pool=rng.sample(plain,6)+[rng.choice(allg) for _ in range(2)]
            L=rng.randrange(0,40)
            p=tuple(rng.choices(pool,k=L))
            q=tuple(rng.choices(pool,k=39-L))
            fam=family(rng.sample(w[:-1],3),t,w)
            a,b=rng.sample(fam,2)
            out=normalize(p+a+q,t,w)
            assert out==normalize(p+b+q,t,w)
            assert len(out)<=bound(43,n)
            longest=max(longest,len(out))
            truth=sim(p+a+q,n)
            assert truth==sim(out,n)==sim(p+b+q,n)
            assert truth==sim(pad(out,len(out)+5+j%2,w),n)
            assert sim(p,n)==sim(normalize(p,t,w),n)
        emit('random_context',d=n,seed=seed,instances=500,states=1<<n,longest=longest)
    w=tuple(range(1,26));t=7
    fam=family((3,4,6),t,w)
    assert len(fam)==126
    assert all(same(g,fam[0]) for g in fam)
    core=(T(7,2,1),T(7,1,0))*2
    for k in (26,40,52):
        path=tuple(T(1,2+i%24,2+(i+1)%24) for i in range(k//2-6))
        for cut in range(len(path)+1):
            p,q=path[:cut],path[cut:]
            fixed=set(normalize(p+a+q,t,w) for a in fam)
            assert len(fixed)==1
        z=preprocess(conjugate(path,fam[0],(),fam[1],core),t,w)
        assert z==preprocess(conjugate(path,fam[-1],(),fam[0],core),t,w)
        emit('attack',k=k,representatives=len(fam),cuts=len(path)+1,repaired_length=len(z))
    # Falsification attempt. Moving to a target other than t can leave different words.
    u=(T(3,4,5),T(6,5,9))*2
    v=(T(3,4,8),T(6,8,9))*2
    assert same(u,v) and normalize(u,t,w)!=normalize(v,t,w)
    assert normalize(u,9,w)==normalize(v,9,w)
    emit('unprotected',target=9,protected=t,residual_distinct=True)

def trials():
    table=defaultdict(list)
    for line in (base/'conditional.jsonl').read_text().splitlines():
        r=json.loads(line);table[r['k']].append(r)
    for k,rs in sorted(table.items()):
        n=sum(r['per_arm'] for r in rs); a,b=[sum(t) for t in zip(*(r['hits'] for r in rs))]
        J=rs[0]['J']
        gap=(a-b)/n
        tail=sum(math.comb(n,i)*math.comb(n,a+b-i) for i in range(a,min(n,a+b)+1))
        p=tail/math.comb(2*n,a+b)
        rad=math.sqrt(math.log(80)/n)
        emit('test',k=k,seeds=[r['seed'] for r in rs],n=n,hits=[a,b],conditional=gap,
             simultaneous_95=[gap-rad,gap+rad],public=gap/J,public_interval=[(gap-rad)/J,(gap+rad)/J],
             fisher_one_sided=p,self=sum(r['holds'] for r in rs),J=J)
if __name__=='__main__':
    assert __debug__
    files=[f for f in base.iterdir() if f.suffix in ('.py','.cpp','.sh','.hpp') or (f.suffix=='.jsonl' and f.name!='results.jsonl')]
    files+= [old/'pattern.hpp',old/'common.hpp',base.parent/'20261218-110716-four-gate-hybrids/local.py']
    emit('metadata',commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/'+base.name+'/check.py',
         python=platform.python_version(),cpp=subprocess.check_output(['g++','--version'],text=True).splitlines()[0],
         hashes={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in files})
    trials()
    truth()
