"""Non-statistical tests for the final candidate, plus aggregation of independent runs."""
from check import *
import inputs,residual
from compact import compact,triple,reduce_trace
from regions import canonical,clean,regions,explore,symmetric_start

def certify():
    wires=inputs.w
    a=inputs.a;f=inputs.f
    for target in (7,9):
        fam=family((3,4,6),target,wires)
        assert len(fam)==126 and all(same(g,fam[0]) for g in fam)
        # Compare every alternate block in the exposed contexts, across all positions.
        for k in (26,40,52):
            path=tuple(T(1,2+j%24,2+(j+1)%24) for j in range(k//2-6))
            words=0;worst=0
            for cut in range(len(path)+1):
                p,q=path[:cut],path[cut:]
                orig=p+fam[0]+q
                ref=clean(orig,wires)
                for x in fam:
                    s=[]
                    y=canonical(p+x+q,wires,s)
                    assert compact(y,wires)==ref and len(ref)==len(orig)
                    assert all(length>0 for _,_,length in s)
                    worst=max(worst,max(length for _,_,length in s))
                    words+=1
                assert symmetric_start(conjugate(p,fam[0],q,x,inputs.core),wires,0)==symmetric_start(conjugate(p,fam[0],q,x,inputs.core),wires,1)
            emit('certified',target=target,k=k,legs=words,largest=worst)
        p=inputs.p
        for tag,p0 in [('overlap',p),('shifted',(T(1,9,2),)+tuple(T(1,j,j+1) for j in range(10,16))),('two',(a,f))]:
            ctx=[p0+x for x in fam]
            st=[]
            can=canonical(ctx[0],wires,st)
            assert all(canonical(y,wires)==can for y in ctx)
            assert len({clean(y,wires) for y in ctx})==1
            emit('stress',target=target,test=tag,regions=st,greedy=len({compact(y,wires) for y in ctx}),
                 triple=len({triple(y,wires) for y in ctx}),final=1)
    # Exact regional product versus whole orbit on tiny nonempty and empty examples.
    small=tuple(range(6)); t=5
    fam=family((0,1,2),t,small)
    g=alphabet(6);sq=(T(0,1,2),)*2
    checks=0;maxorbit=0
    for x,y in product(g,repeat=2):
        word=(x,)+fam[0]+(y,)
        R=explore(word,small,1000)
        assert R is not None
        assert min(R)==canonical(word,small)
        maxorbit=max(maxorbit,len(R))
        assert sim(word,6)==sim(clean(word,small),6)
        checks+=1
    for word in ((),sq,fam[0],fam[0]+sq+fam[1]):
        R=explore(word,small,10000)
        assert R is not None and min(R)==canonical(word,small,cap=10000)
        maxorbit=max(maxorbit,len(R));checks+=1
    emit('small_orbit',d=6,words=checks,maxorbit=maxorbit)
    # One deterministic work limit stress. The same relays in separate slots
    # permit independent letter choices. The two-block orbit is already larger than R².
    st=[]
    canonical(inputs.u*3,wires,st)
    assert any(z==-1 for _,_,z in st)
    emit('over_budget',regions=st)
    assert same(residual.u,residual.v)
    assert clean(residual.p+residual.u,wires)!=clean(residual.p+residual.v,wires)
    for seed in (8901,8902,8903):
        rng=random.Random(seed)
        g=alphabet(7);w=tuple(range(7))
        for _ in range(500):
            pool=rng.sample(g,5)
            x=tuple(rng.choices(pool,k=rng.randrange(32)))+rng.choice(family((1,2,3),5,w))
            assert sim(x,7)==sim(clean(x,w),7)==sim(triple(x,w),7)
            assert len(clean(x,w))==len(x)
        emit('dirty_check',seed=seed,inputs_per_word=128,words=500)

def summarize():
    for tag in ('shifted','overlap','residual','presence'):
        rs=[json.loads(line) for line in (base/(tag+'.jsonl')).read_text().splitlines()]
        n=sum(r['per_arm'] for r in rs); hits=list(map(sum,zip(*(r['hits'] for r in rs))))
        a,b=hits[:2];delta=(a-b)/n
        tail=sum(math.comb(n,i)*math.comb(n,a+b-i) for i in range(a,min(n,a+b)+1))
        p=tail/math.comb(2*n,a+b)
        rad=math.sqrt(math.log(40)/n)
        emit('extra',test=tag,n=n,hits=hits,seeds=[r['seed'] for r in rs],
             gap=delta,hoeffding95=[delta-rad,delta+rad],fisher_one_sided=p,
             public=delta/rs[0]['J'] if tag=='shifted' else None)
if __name__=='__main__':
    assert __debug__
    certify()
    summarize()
