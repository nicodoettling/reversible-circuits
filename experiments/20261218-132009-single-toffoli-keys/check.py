"""Finite algebra tests and counterexamples. No security inference from sizes."""
from collections import Counter
import hashlib, json, math, platform, subprocess
from pathlib import Path
from itertools import product,combinations,permutations
from masks import (gates,ident,toff,inverse,compose,value,subwords,factors,
                   transfer,slots,collapse,mono,partial)


def emit(case,**kw):
    print(json.dumps(dict(case=case,**kw),sort_keys=True),flush=True)


def schedules(n):
    e=ident(n)
    a=gates(n)
    totals=Counter()
    reps={}
    checks=0
    for w in product(a,repeat=4):
        z=value(w,e)
        totals[z]+=1
        for flag,count in [(False,6),(True,4)]:
            x=w
            for it,(i,g,y) in enumerate(collapse(w,e,flag),1):
                assert g in a and value(y,e)==z
                # Check that a hidden shift of this cut in the old tuple
                # realizes exactly the new pair using the unshifted key.
                k=a[(it+1)%len(a)]
                l=a[(it+2)%len(a)]
                r=a[(it+3)%len(a)]
                before=(l,x[i],x[i+1],r)
                after=(l,y[i],y[i+1],r)
                assert factors(before,(l,compose(g,k),r),e)==factors(after,(l,k,r),e)
                checks+=1
                x=y
            assert it==count
            assert x==((e,z,e,e) if flag else (e,e,e,z))
            assert reps.setdefault((z,flag),x)==x
    emit('absorption',n=n,words=sum(totals.values()),fibers=len(totals),
         ordered_pairs_including_self=sum(f*f for f in totals.values()),
         step_checks=checks,largest_fiber=max(totals.values()))


def layout():
    e=ident(3)
    a=gates(3)
    group=tuple(subwords(a,e))
    assert len(group)==24
    # Compare literal joint laws, keeping correlations across the cuts.
    x,y,z=a
    w=(x,y,x,z)
    v=(y,x,y,z)
    assert w!=v and value(w,e)==value(v,e)
    def law(w):
        return Counter(factors(w,ks,e) for ks in product(group,repeat=3))
    L=law(w)
    assert L==law(v) and len(L)==24**3
    assert all(value(key,e)==value(w,e) for key in L)
    # A product test separates opposite products.
    assert not (L.keys() & law((x,y,x,x)).keys())
    emit('table_laws',n=3,group_order=len(group),equal_word_support=len(L),
         mass_numerator=max(L.values()),overlap_unequal=0)
    # Correlated syntax test. Internal masks disclosed at one cut undo hiding.
    assert compose(compose(x,z),inverse(z))==x!=y
    # A tagged serialization remains correct, but reveals the old letter.
    assert {(x,compose(x,k)) for k in group}.isdisjoint({(y,compose(y,k)) for k in group})
    emit('bad_serializations',open_mask_gap=1,visible_letter_gap=1)
    n=6
    e=ident(n)
    A,B=frozenset(range(3)),frozenset(range(3,6))
    ga,gb=toff(n,0,1,2),toff(n,3,4,5)
    layout=[A]+[B]*6+[A]
    w=(ga,)+(gb,)*6+(ga,)
    v=(e,)*8
    groups={q:subwords(gates(n,q),e) for q in set(slots(layout)) if len(q)==3}
    cuts=(e,)*7
    ds,_=transfer(w,v,cuts,e)
    assert value(w,e)==value(v,e)
    assert slots(layout)[3]==B and ds[3] not in groups[B]
    # At this cut the left output prefix always flips bit 2 in one world
    # and never does so in the other, when bits 0 and 1 are 1.
    for k in groups[B]:
        ks=list(cuts)
        ks[3]=k
        for q,b in ((w,1),(v,0)):
            p=value(factors(q,ks,e)[:4],e)
            assert all(((p[x]>>2)&1)==b for x in range(3,64,4) if not x&4)
    emit('separated_windows',n=n,slots=len(w),prefix_gap=1,
         admissible_middle_masks=len(groups[B]))
    # Exhaustive comparison to the exact intersection criterion on a tiny family.
    e=ident(3)
    Gs=[(e,x), (e,y), (e,z)]
    laws={}
    for w in product((e,x,y),repeat=4):
        laws[w]=frozenset(factors(w,ks,e) for ks in product(*Gs))
    same=0
    for w,u in product(laws,repeat=2):
        test=False
        if value(w,e)==value(u,e):
            ds,_=transfer(w,u,(e,)*3,e)
            test=all(d in G for d,G in zip(ds,Gs))
        assert test==(laws[w]==laws[u])==bool(laws[w]&laws[u])
        same+=int(test)
    emit('cosets',n=3,ordered_pairs=len(laws)**2,coincident=same)


def points():
    for n in range(3,9):
        e=ident(n)
        a=gates(n)
        for size in [1,2]:
            if size==2 and n==3:
                continue
            steps=0
            for i,g in enumerate(a):
                q=value(tuple(a[(i+j)%len(a)] for j in (1,2,4)),e)
                k=a[(i+2)%len(a)]
                prev=e
                for j,p in enumerate(partial(g,size)):
                    old=(compose(g,prev),compose(inverse(prev),q))
                    new=(compose(g,p),compose(inverse(p),q))
                    if j:
                        s=compose(inverse(prev),p)
                        assert sum(t!=x for x,t in enumerate(s))==2*size
                        assert factors(old,(compose(s,k),),e)==factors(new,(k,),e)
                        steps+=1
                    assert value(new,e)==compose(g,q)
                    prev=p
                assert p==g and new==(e,compose(g,q))
            emit('swap_path',n=n,swaps_per_step=size,gates=len(a),steps=steps)


def oracle():
    n=3
    e=ident(n)
    gs=gates(n)
    base=(e,gs[0],compose(gs[1],gs[2]))
    blocks=tuple(subwords(gs,e))
    trials=0
    # Unknown seed index is 1. Its token occurs as often as desired.
    for g in gs:
        rotations=(e,g,e)
        fresh=tuple(compose(r,p) for r,p in zip(rotations,base))
        for i,j,H in product(range(3),range(3),blocks):
            # In world zero, the hidden seed exposes only the identity tag.
            # In world one, it exposes only g. Other labels can be arbitrary.
            for l,r in product((e,) if i==1 else (e,*gs),(e,) if j==1 else (e,*gs)):
                L=compose(l,inverse(rotations[i]))
                R=compose(r,inverse(rotations[j]))
                assert compose(l,base[i])==compose(L,fresh[i])
                a=value((inverse(l),H,r),e)
                b=value((inverse(L),H,R),e)
                assert b==value((rotations[i],a,inverse(rotations[j])),e)
                A=value((inverse(base[i]),a,base[j]),e)
                B=value((inverse(fresh[i]),b,fresh[j]),e)
                assert A==B and inverse(A)==inverse(B)
                trials+=1
    emit('opaque_labels',n=n,changes_of_variables=trials,hidden_seed_used_on_both_sides=True)


def entropy():
    for d in range(2,8):
        n=d+2
        e=ident(n)
        t=n-1
        count=0
        for C in combinations(range(n-1),d):
            w=mono(n,C,t)
            goal=tuple(x ^ (int(all((x>>i)&1 for i in C))<<t) for x in e)
            assert value(w,e)==goal
            count+=1
        emit('dirty_monomials',n=n,degree=d,word_length=len(w),tested=count)
    # All probability laws uniform on subsets of a 4-cube except empty.
    # Their entropy is log2(size). Flux equals sum TV times size.
    D=4
    minimum=1
    for bits in range(1,1<<(1<<D)):
        S=[x for x in range(1<<D) if bits>>x&1]
        flux=sum(1 for x in S for i in range(D) if not bits>>(x^(1<<i))&1)
        assert D-flux/len(S)<=math.log2(len(S))+1e-12
        if len(S)<=4:
            minimum=min(minimum,flux/(D*len(S)))
    emit('cube_entropy',dimension=D,laws=(1<<(1<<D))-1,min_avg_tv_size_at_most_four=minimum)


def rank_f2(vectors):
    basis={}
    for v in vectors:
        while v:
            lead=v.bit_length()
            if lead not in basis:
                basis[lead]=v
                break
            v ^= basis[lead]
    return len(basis)


def span():
    for d in range(2,6):
        n=d+4
        e=ident(n)
        t=n-1
        sets=list(combinations(range(t),d))
        inputs=[sum(1<<j for j in c) for c in sets]
        a=gates(n)
        f=inverse(value(a[::3],e))
        faces=[]
        for i,C in enumerate(sets):
            word=mono(n,C,t)
            toggled=value(word,e)
            differences=[f[toggled[x]]^f[x] for x in inputs]
            assert [j for j,y in enumerate(differences) if y]==[i]
            faces.append(sum(y<<(n*j) for j,y in enumerate(differences)))
        r=rank_f2(faces)
        assert r==len(inputs)
        emit('inverse_tensor_rank',n=n,degree=d,rank=r,inputs=len(inputs),
             native_cost=len(word))
    n=3
    g=toff(n,0,1,2)
    aff=[]
    for a,b,c in permutations(range(1,8),3):
        if a^b==c:
            continue
        for z in range(8):
            aff.append(tuple(z ^ (a if x&1 else 0) ^ (b if x&2 else 0) ^
                             (c if x&4 else 0) for x in range(8)))
    def diff(f):
        return f[0]^f[1]^f[2]^f[3]
    assert len(set(aff))==1344
    for p in aff:
        assert not diff(inverse(p)) and diff(inverse(compose(g,p)))
    # An OP key perfect for one designated gate by one random bit.
    assert Counter((i^0,j) for i in [0,1] for j in range(len(aff)))==Counter(
        (i^1,j) for i in [0,1] for j in range(len(aff)))
    emit('affine',n=n,keys=len(aff),inverse_queries=4,gap=1,designated_gate_bit_gap=0)


if __name__=='__main__':
    assert __debug__
    emit('metadata',command='python3 -B check.py > results.jsonl',seed=None,
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         python=platform.python_version(),hashes={p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
                                                    for p in ['check.py','masks.py']})
    for n in (3,4):
        schedules(n)
    layout()
    points()
    oracle()
    entropy()
    span()
