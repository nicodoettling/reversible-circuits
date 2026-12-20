"""Exact finite checks for conjugated gates, followed by aggregation of separate walk data."""
from pathlib import Path
import hashlib
import itertools
import json
import platform
import subprocess
import sys
from collections import defaultdict, Counter

base = Path(__file__).resolve().parent
old = base.parent/'20261218-110716-four-gate-hybrids'
sys.path.insert(0,str(old))
from local import T, alphabet, apply, inv, lift, relay, same

def emit(tag, **kw):
    print(json.dumps(dict(case=tag,**kw),sort_keys=True))

def digest(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def bits(n):
    rows = 1<<n
    mask = (1<<rows)-1
    return [(mask//((1<<(1<<i))+1))<<(1<<i) for i in range(n)]

def sim(state,w):
    y = state[:]
    for i,j,t in reversed(w):
        y[t] ^= y[i]&y[j]
    return y

def central(i,h,z,j):
    w = relay(i,h,j,z)
    assert same(w,(T(i,h,z),))
    return w

def enumerated_game():
    # z=0. Data wires 1,2,3. Group by all-state action.
    gates = tuple(T(a+1,b+1,c+1) for a,b,c in alphabet(3))
    fibers = defaultdict(list)
    state = bits(4)
    for w in itertools.product(gates,repeat=4):
        fibers[tuple(sim(state,w))].append(w)
    p,q = gates[:2], gates[-1:]
    core = central(1,2,0,3)
    J=0
    legal=0
    rows=0
    for blocks in fibers.values():
        r=len(blocks)
        J+=r*r
        candidates = {}
        for i,u in enumerate(blocks):
            for j,v in enumerate(blocks):
                assert same(inv(u)+v,())
                w = inv(p+u+q)+core+p+v+q
                candidates[i,j]=w
                result=sim(state,w)
                assert result==sim(state,inv(p+u+q)+core+p+u+q)
                assert result[1:]==state[1:] and (result[0]^state[0]).bit_count()==4
                assert sim(result,w)==state
        # The two hidden updates differ in a single four-gate window.
        for (i,j),w in candidates.items():
            for t in range(r):
                for v,s in [(candidates[t,j],len(q)),(candidates[i,t],len(q)+4+2*len(p)+4)]:
                    assert w[:s]==v[:s] and w[s+4:]==v[s+4:]
                    assert same(w[s:s+4],v[s:s+4])
                    legal+=1
        # Verify r(I-K)b = r*(indicator_uu-indicator_vv) entry by entry,
        # clearing all denominators by integer arithmetic.
        for u,v in itertools.combinations(range(r),2):
            def g(i):
                return (i==u)-(i==v)
            b={(i,j):r*g(i)*(i==j)+g(i)+g(j) for i,j in candidates}
            row=[sum(b[i,j] for j in range(r)) for i in range(r)]
            col=[sum(b[i,j] for i in range(r)) for j in range(r)]
            for (i,j),f in b.items():
                assert 2*r*f-row[i]-col[j]==2*r*r*g(i)*(i==j)
                rows+=1
    assert J==675
    # If only the second block moves, reading a function of the first gives no gap.
    r=max(len(f) for f in fibers.values())
    f={(i,j):int(i==0) for i in range(r) for j in range(r)}
    assert f[0,0]!=f[1,1] and all(sum(f[i,k] for k in range(r))==r*f[i,j] for i,j in f)
    # A product mismatch loses the endpoint.
    a,b=list(fibers.values())[:2]
    off=inv(p+a[0]+q)+core+p+b[0]+q
    assert sim(state,off)[1:]!=state[1:]
    emit('small_game',n=4,products=len(fibers),sizes=dict(Counter(map(len,fibers.values()))),
         J=J,legal_updates=legal,coefficients=rows,unmatched_rejected=True)

def prefixes():
    # z low, i=1, h=2. The remaining n-3 wire values are the integer rank.
    for n in range(4,10):
        letter = tuple(T(a+1,b+1,c+1) for a,b,c in alphabet(n-1))
        m=1<<(n-3)
        A=tuple(letter[(13*k+7*k*k+3)%len(letter)] for k in range(n+5))
        core=central(1,2,0,3)
        w=inv(A)+core+A
        table=list(range(1<<n))
        support=set()
        label=[apply(A,x) for x in table]
        for j in range(m):
            left=apply(inv(A),(j<<3)|6)
            assert left%2==0 and left not in support
            support.add(left)
            table[left],table[left+1]=table[left+1],table[left]
            for x,y in enumerate(table):
                assert y==x^int((label[x]&6)==6 and (label[x]>>3)<j+1)
                assert table[y]==x
        assert all(apply(w,x)==y for x,y in enumerate(table))
        assert len(support)==m
        # Conjugators that move z can switch pairs into non-neighbors.
        b=(T(0,1,3),)
        escaped=inv(b)+core+b
        assert any(abs(apply(escaped,x)-x)>1 for x in table)
        emit('decomposition',n=n,steps=m,checks=m*(1<<n),target_violation_detected=True)

def compiler():
    n=15
    z,s,t,x,y,w0,w1,i,j,h=range(10)
    dirty=tuple(range(10,n))
    state=bits(n)
    core=central(i,h,z,j)
    def code(a):
        u=lift(a,(w0,w1),w1,s,t,i,j,h,dirty)
        assert not any(z in gate for gate in u)
        return inv(u)+core+u
    direct=code((T(x,y,w1),))
    copied=code((T(w0,y,w1),T(s,x,w0)))
    zero=code(())
    f=sim(state,direct)
    assert f==sim(state,copied)
    expected=state[:]
    expected[z]^=state[i]&(state[h]^(state[s]&state[t]&~(state[w0]|state[w1])&state[x]&state[y]))
    assert expected==f and sim(f,direct)==state
    assert (f[z]^state[z]).bit_count()==1<<(n-2)
    assert (f[z]^sim(state,zero)[z]).bit_count()==1<<(n-7)
    for a,b in itertools.product((0,1),repeat=2):
        u=(1<<i)|(1<<s)|(1<<t)|(a<<x)|(b<<y)
        assert (apply(direct,u)&1)==a*b
    emit('boolean_example',n=n,states=1<<n,swaps=1<<(n-3),
         unpadded_lengths=[len(direct),len(copied)],wrong_output_changes=1<<(n-7))
if __name__=='__main__':
    assert __debug__
    emit('metadata',commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/'+base.name+'/check.py',seed=None,python=platform.python_version(),
         dependencies='stdlib and local.py',hashes={p.name:digest(p) for p in (base/'check.py',old/'local.py')})
    enumerated_game()
    prefixes()
    compiler()
    import math
    simdir=base.parent/'20261218-113701-public-identity-test'
    trials=[json.loads(line) for line in (base/'trials.jsonl').read_text().splitlines()]
    assert [r['seed'] for r in trials]==list(range(8201,8205))
    assert all(r['kappa']==26 and r['n']==26 and r['T']==52**3 for r in trials)
    hits=[sum(z) for z in zip(*(r['hits'] for r in trials))]
    N=sum(r['selected_per_arm'] for r in trials)
    radius=math.sqrt(math.log(40)/N)
    gap=(hits[0]-hits[2])/N
    emit('selected',hits=hits,N=N,diagonal_gap=gap,first_mixed_gap=(hits[0]-hits[1])/N,
         diagonal_hoeffding95=[gap-radius,gap+radius],scaled_lower=(gap-radius)/(2*trials[0]['J']),
         hashes={p.name:digest(p) for p in (base/'trials.jsonl',base/'run.sh',base/'split.cpp',
                                              simdir/'common.hpp',simdir/'pattern.hpp')})
    n=sum(r['public'] for r in trials)
    for k in ('present','aligned'):
        a,b,q,distinct=[sum(z) for z in zip(*(r[k] for r in trials))]
        emit('uniform',feature=k,N=n,worlds=[a/(8*n),b/(8*n)],gap=(a-b)/(8*n),
             se=math.sqrt((q-(a-b)**2/n)/(n*(n-1)))/8,nonzero=distinct)
