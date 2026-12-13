"""Independent exact, version-bound regressions for the informed W3 review."""
from collections import Counter
from hashlib import sha256
from itertools import product, combinations
from math import comb
from pathlib import Path
from random import Random
import json
import os
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PINS = {
 'w3/blind_reference.py':'2393566b8dd46025268fb9eea576b87afa4d14ca105118d75c654aecbd694420',
 'w3/supplement.py':'b230ba5235ad6d9f81d973d952b4a02a53d78f93a5b046b0f251d94501cc3d66',
 'w1/c1_law_v1.py':'0f604774db6b0195a0fcb34b1ff31ef6d9008e6de326989150661e09b6586209',
 'w1/c1_exact_v1.py':'c880501b3d24f8e58bf387fd350aaa0bd754eba0ae68d5471c46f801618d8a84',
 'w1/c1_stat_stream_v1.py':'10fadec65bd45e9c86ef636f39a918880e7014ea0ebed1ce0121c27b8c6ac349',
 'w2/stream_f2q_v1.py':'dd7aaa1a03a3f89f04056a03103adfd5c76c6e214406a7ba0de8b3a685ec3f21',
 'coordinator/c1_probe_v2.py':'cf4eb6ecb12c30706d077f8681c10efe058f449f32bad51d4bfdf9bd250427de',
 'coordinator/c1_replay_v1.py':'fc209116c9841f59f7ca66150fc7214e2cc70d3246ba2165fe8b6f2bd6ca8bea',
 'coordinator/c1_small_v1.py':'c8f95b909731062384bdffabce7b11de667edf1c7d8a92cb9f0067b0f11f9971',
 'coordinator/gates_v1.py':'bab3b74aacf81b89c604de510adc712cce14879a4d3575bb5b1b76caf0d5d566',
}
for path, digest in PINS.items():
    if sha256((ROOT/path).read_bytes()).hexdigest() != digest:
        raise ValueError(f"source version mismatch: {path}")
sys.path[:0] = [str(ROOT/name) for name in ('coordinator','w1','w2','w3')]
import c1_law_v1 as law
import c1_exact_v1 as exact
import c1_stat_stream_v1 as stat
import c1_probe_v2 as probe
import c1_replay_v1 as replay
import c1_small_v1 as small
import gates_v1 as gates
import stream_f2q_v1 as signed
from blind_reference import Clock, Signed
from supplement import quantile, core
for path in PINS:
    assert Path(sys.modules[Path(path).stem].__file__).resolve() == (ROOT/path).resolve()


class ProbeClock(Clock):
    """Reuse the direct point oracle without allocating an unnecessary alphabet."""
    def __init__(self,m):
        self.b,self.a,self.p,self.q = m.a*m.k,m.a,m.p,m.q
        self.kind = [(name,j) for name,n in zip("VvSZszW",(self.b,self.b,*([self.a]*4),1))
                     for j in range(n)]


class Tape:
    def __init__(self,items):
        self.draws = iter(items)
        self.widths = Counter()

    def __call__(self,width):
        item = next(self.draws,None)
        assert item is not None, ("unexpected tape request",width)
        if isinstance(item,tuple):
            expected,item = item
            assert expected == width
        assert 0<=item<1<<width
        self.widths[width]+=1
        return item

    def exhausted(self):
        assert next(self.draws,None) is None


def honest(c,word):
    assert c.direct(word) == c.formula(word)
    assert c.identity(len(word),c.direct(word))


def qlaw():
    """Pointwise majorities and the sharpened coefficient at a weighted transcript."""
    result = []
    for q in (2,3,4,6):
        rng = Random(4901+q)
        if q<=3:
            stop = 3 if q==2 else 2
            pairs = product(product(range(stop),repeat=q),product(range(stop),repeat=q*q))
        else:
            pairs = (([rng.randrange(6) for _ in range(q)],
                      [rng.randrange(6) for _ in range(q*q)]) for _ in range(5000))
        trials = positive = equal = 0
        for a,c in pairs:
            mu = sum(a)*sum(c)
            if not mu:
                continue
            for u in (1,2,4,9):
                weighted = overlap = 0
                for x in range(q):
                    v = c[x*q:(x+1)*q]
                    s = sum(v)
                    mode = v.index(max(v))
                    scaled = max(0,2*v[mode]-s)
                    for b in range(q):
                        correct = (x*b)%q
                        o = min(a[b]*v[correct],u)
                        term = (1 if mode == correct else -1)*min(a[b]*scaled,u)
                        assert 2*o-a[b]*s <= term
                        weighted += term
                        overlap += o
                trials+=1
                assert 2*overlap-mu <= weighted
                assert max(0,weighted)**2 <= q*u*mu
                if 2*overlap>mu:
                    positive+=1
                equal += max(0,2*overlap-mu)**2 == q*u*mu
        result.append(dict(q=q,trials=trials,positive=positive,equality=equal))
    assert result[0]["equality"] > 0
    for h in range(257):
        assert comb(2*h,h)**2*(h+1) <= 16**h
    return result


def exact_branch():
    """Force both E1 rejection branches and an accepted no-Y branch."""
    m = law.Model(1,1,2)
    beta = (2,3,2,3,2,3,2)
    free = beta*2
    tags = law.complete(m,3,0,free)
    assert 6 not in tags and law.rank(m,tags)>0
    n = len(tags)-len(law.classes(m,tags))
    assert len(law.classes(m,tags))-len(law.classes(m,free))==1
    def run(flag,values):
        bits=Tape([0,*free,0,flag,*values])
        word=exact.trial(m,3,bits)
        bits.exhausted()
        return word
    assert run(1,()) is None
    c = ProbeClock(m)
    good = run(0,[0]*n)
    honest(c,good)
    hits=0
    for pair in combinations(range(n),2):
        v=[int(j in pair) for j in range(n)]
        word=run(0,v)
        brute=law.fill(m,tags,v)
        assert (word is not None)==c.identity(len(tags),c.direct(brute))
        hits+=word is None
    assert hits>0
    return dict(rank=law.rank(m,tags), tags=tags, linear_dim=n, tested_pairs=comb(n,2),
                center_rejections=hits, accepted_zero=True, failed_thinning=True)


def canonical(m,r,seed):
    """Arbitrary matrix and state. No import of the author's quantile code."""
    c=ProbeClock(m)
    h,W,b,D,ell=core(seed.k)
    L=m.p*r
    width=(m.p-1).bit_length()+m.k+L.bit_length()+8
    length=width+L*(width+m.w)
    z=seed.state
    blocks=[]
    for _ in range((length+b*W-ell-1)//(b*W-ell)):
        s=[(z >> (ell-W*(j+1)))% (1<<W) for j in range(seed.k)]
        e=quantile(seed.k,z%(1<<D))
        y=[(sum(x*t for x,t in zip(row,s))+a)%(1<<W) for row,a in zip(seed.matrix,e)]
        packed=''.join(format(t,'0%db'%W) for t in y)
        z=int(packed[:ell],2)
        blocks.append(packed[ell:])
    out=''.join(blocks)
    J=int(out[:width],2)%m.p
    tags,coeffs,potentials=[],[],[]
    for t in range(L):
        j=width+t*(width+m.w)
        v=int(out[j:j+width],2)%m.p
        potentials.append(v)
        coeffs.append(int(out[j+width:j+width+m.w],2))
        left=(J+r*(t%m.p)) if t>=L-m.p else v
        tags.append((left-(potentials[t-m.p] if t>=m.p else 0))%m.p)
    if m.p-1 not in tags:
        coeffs=[0]*L
    else:
        groups={}
        for t,i in enumerate(tags):
            name,j=c.kind[i]
            groups.setdefault((name.upper(),j),[]).append((t,1 if name.isupper() else -1))
        for (name,j),pairs in groups.items():
            t,sgn=pairs[0]
            if name=='W':
                y=t
                coeffs[t]=0
            else:
                coeffs[t]=-sgn*sum(s*coeffs[u] for u,s in pairs[1:])%m.q
        coeffs[y]=c.data(tuple(zip(tags,coeffs)))[-1]
    return tuple(zip(tags,coeffs))


def decoder():
    outputs=[]
    for k,d,r in [(1,1,147),(2,1,2),(3,2,2),(4,3,3),(5,3,2)]:
        m=law.Model.at(k)
        j=small.index(k,d)
        for key in (6319,9013):
            s=replay.new_seed(j,Random(key).getrandbits)
            expected=canonical(m,r,s)
            honest(ProbeClock(m),expected)
            word=tuple(small.sample(k,Random(key).getrandbits,d=d,length=r*m.p))
            assert word == expected
            if j==k:
                assert tuple(replay.sample(k,Random(key).getrandbits,length=r*m.p))==expected
            outputs.append(dict(k=k,j=j,r=r,seed=key,sha=sha256(repr(word).encode()).hexdigest()))
    return outputs


def fallback_and_shift():
    m=law.Model.at(2)
    p,q=m.p,m.q
    r=6
    u=(p-1).bit_length()
    digit=u+m.k+(r*p).bit_length()+8
    c=ProbeClock(m)
    prefix=[]
    items=[(digit,0)]
    assign={'V':1,'S':2,'Z':3,'W':5}
    for i,(name,_) in enumerate(c.kind):
        x=assign.get(name,0)
        prefix.append((i,x))
        items.extend(((digit,i),(m.w,x)))
    assert c.data(prefix)[-1] == 19
    tail=[2*m.a*m.k]*(4*p)
    target=[(r*j-j)%p for j in range(p)]
    # Only the capacity test should reject.
    assert stat._summarize(m,5,target,iter(tail).__next__,4*p) is None
    assert stat._summarize(m,5,target,iter(tail).__next__,5*p) is not None
    tape=Tape(items+[(digit,i) for i in tail])
    word=tuple(stat.sample(2,tape,length=r*p))
    tape.exhausted()
    assert word[:p] == tuple(prefix) and word[2*p-1][1] == 19
    honest(c,word)
    # Check first-turn controls including the forced but explicitly drawn A ranks.
    first=[]
    for k in (1,2,3):
        model=law.Model.at(k)
        high=(model.p-1).bit_length()+k+model.p.bit_length()+8
        used=Counter()
        def take(w):
            used[w]+=1
            return (1<<w)-1
        block=tuple(stat.sample(k,take,length=model.p))
        honest(ProbeClock(model),block)
        assert used==Counter({high:1+model.a*model.k,model.w:model.p-model.M})
        first.append([k,dict(used)])
    return dict(p=p,r=r,overflow_requests=tape.widths,center=19,first_widths=first)


def summary_dp():
    """Independent enumeration by directly checking the locations of each last A index."""
    m=law.Model(2,1,4)
    p,t=m.p,5
    pattern=[0,2,1,3,0,2,1,3,0]
    # The last row has all signed types, with Y preceding the final B,X.
    raw=pattern*(t-1)+[8,0,1,2,3,4,5,6,7]
    sums=[sum(raw[j::p])%p for j in range(p)]
    s=stat._summarize(m,t,sums,iter(raw).__next__,4*p)
    assert s is not None
    moduli=tuple(stat._moduli(t*(p-1).bit_length()))
    counts=choices=0
    for start in range(t*p):
        positions=list(range(start,t*p,p))
        unknown=[j for j in positions if j not in s.fixed]
        possibilities=[[] for _ in range(p)]
        for tags in product(range(4),repeat=len(unknown)):
            trial=raw.copy()
            for j,i in zip(unknown,tags):
                trial[j]=i
            # Recompute the final occurrence from the whole uncompressed candidate.
            old=[max(j for j,i in enumerate(raw) if i in (a,a+2)) for a in range(2)]
            new=[max(j for j,i in enumerate(trial) if i in (a,a+2)) for a in range(2)]
            if old!=new:
                continue
            possibilities[sum(trial[j] for j in positions)%p].append(tags)
        for need,options in enumerate(possibilities):
            counts+=1
            assert stat._ways(m,s,moduli,start,need)==len(options)
            if options and start in unknown:
                bits=8
                for x in (0,1,63,64,127,128,191,192,254,255):
                    got=stat._choose(m,s,moduli,start,need,bits,lambda width:x)
                    assert got==options[(len(options)*x)>>bits][0]
                    choices+=1
    return dict(counts=counts,choices=choices,moduli=moduli)


def records():
    result=[]
    for k,r,shift in [(1,2,0),(1,2,1),(2,3,1),(3,2,5)]:
        m=law.Model.at(k)
        p=m.p
        prescribed=tuple((shift+t)%p for t in range(r*p))
        digits=iter([(r*shift)%p,*prescribed[:-p]])
        rng=Random(6013+k)
        def first(w):
            x=next(digits,None)
            return rng.getrandbits(w) if x is None else x
        header,left,table=probe.server(m,r,first)
        addresses=[]
        def read(i):
            assert 0<=i<len(table)
            addresses.append(i)
            return table[i]
        right=probe.client(m,header,read,Random(5000+k).getrandbits)
        word=probe.assemble(m,header[0],left,right)
        honest(ProbeClock(m),word)
        assert header[0]==prescribed
        assert law.rank(m,prescribed)==m.a*(2*r-1)
        if shift==0:
            assert not addresses and not any(table) and probe.project(m,word) is None
        else:
            A,B,X,y=probe.project(m,word)
            assert A==header[1]
            assert sum(x*b for x,b in zip(X,B))%m.q==y
            n=len(B)
            h,size=probe.noise_parameters(m)
            assert len(addresses)==(n//m.a)*(k+(m.a+size-1)//size)+(n%m.a)
        result.append(dict(k=k,r=r,shift=shift,rho=law.rank(m,prescribed),
                           reads=len(addresses),D=len(table)))
    m=law.Model.at(7)
    r=30
    p=m.p
    free=tuple(range(p))+tuple(2*m.a*m.k+(t%2)*m.a for t in range((r-2)*p))
    tags=law.complete(m,r,0,free)
    rho=law.rank(m,tags)
    assert rho>8*m.a*r and probe.layout(m,tags) is None
    tape=Tape([0,*free])
    head,left,table=probe.server(m,r,tape)
    tape.exhausted()
    assert head[0]==tuple(range(p))*r and not any(table)
    return dict(periods=result,large_rho=rho,cutoff=8*m.a*r)


def physical():
    probes=[]
    word=((0,3),(1,3),(2,5),(3,7),(4,5),(5,7),(6,3))
    model=law.Model.at(1)
    honest(ProbeClock(model),word)
    circuits=[gates.c1(1,*g) for g in word]
    inputs=(0,1,16,model.N-1,model.N,(1<<model.n)-1)
    backwards_fail=0
    for x in inputs:
        z=x
        for op in reversed(circuits):
            z=op.apply(z)
        assert z==x
        for op in circuits:
            z=op.apply(z)
        backwards_fail+=z!=x
    assert backwards_fail>0
    # F2Q boundary with oversubscribed positive and negative wrap in *all* rows.
    k,d,m,q=2,16,4,8
    M=q**6
    tape=[]
    expected=[]
    for a in range(3):
        if a<2:
            tape.extend([(18,M-1 if a==0 else 0),(18,0)]*m)
            tape.extend([(18,1),(18,0)]*m)
            tape.extend([(1,1-a),(1,a),(1,0),(1,0),(1,0),(1,0),(1,0),(1,0)]*d)
            expected.append(([0]*8+[q-1]*8) if a==0 else ([q-1]*8+[0]*8))
        tape.extend([(1,(j+a)%2) for j in range(d-int(a==2))])
    src=Tape(tape)
    signed_word=tuple(signed.sample(2,src,length=3*d))
    src.exhausted()
    s=Signed(d,q)
    honest(s,signed_word)
    for a in (1,2):
        assert list(s.direct(signed_word[:a*d])[0])==expected[a-1]
    for x in (0,1,7,8,1<<47,(1<<48)-1):
        z=x
        for gate in reversed(signed_word):
            z=gates.f2(2,*gate).apply(z)
        assert z==x
        probes.append(x)
    return dict(C1_inputs=inputs,wrong_order_failures=backwards_fail,F2Q_inputs=probes,
                clipped_boundaries=expected,spent_widths=src.widths)


if __name__ == '__main__':
    if len(sys.argv)!=2 or not __debug__:
        raise SystemExit("cross_check.py FRESH.json with assertions")
    dst=Path(sys.argv[1])
    if dst.name!=sys.argv[1] or dst.suffix!='.json':
        raise ValueError("use a fresh bare .json name")
    dst=Path(__file__).resolve().with_name(dst.name)
    if dst.exists():
        raise FileExistsError(dst)
    result=dict(python=sys.version,command=sys.argv,pins=PINS,
                seeds=[4903,4904,4905,4907,6319,9013,6014,6015,6016,5001,5002,5003],
                law=qlaw(), exact=exact_branch(), decoder=decoder(),
                fallback=fallback_and_shift(), columns=summary_dp(),
                probes=records(), circuits=physical())
    with tempfile.NamedTemporaryFile(mode='w', dir=dst.parent, delete=False) as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    os.rename(f.name,dst)
    print("ok",dst.name)
