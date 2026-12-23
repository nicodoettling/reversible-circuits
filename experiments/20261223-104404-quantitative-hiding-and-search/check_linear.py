"""Literal reductions and all-setting checks for the compressed product."""
from itertools import product
from check_prefix import emit
from check_threshold import bracket, truth, execute, test


def conjugate(u,v):
    return u+v+u[::-1]


def short(edges):
    if len(edges)==1:
        return edges[0]
    return bracket(edges[0],conjugate(sum((e[::-1] for e in edges[1:-1]),[]),edges[-1]))


def cancellations(w):
    # Abstract involutions. The ONLY additional relation used is commutation of
    # nonconsecutive edges of one path. Return surviving letters and move counts.
    out=[]
    z=swaps=0
    for a in w:
        for i in reversed(range(len(out))):
            if a==out[i]:
                z+=1
                swaps+=len(out)-1-i
                del out[i]
                break
            if abs(a-out[i])==1:
                out.append(a)
                break
        else:
            out.append(a)
    return out,z,swaps


def cut():
    checks=pairs=moves=0
    for k in range(3,53):
        e=[[a] for a in range(k)]
        for p in range(1,k-1):
            # For p=1 the single-child bracket has no conjugation.
            u=[] if p==1 else conjugate(list(range(1,p-1)),[p-1])
            target=conjugate(u,bracket(short(e[:p])[::-1],short(e[p:])))
            residue,pair,swaps=cancellations(short(e)+target[::-1])
            assert not residue,(k,p,residue)
            checks+=1
            pairs+=pair
            moves+=swaps
    emit("Exposing a cut with abstract involutions and distant commutations",
         lengths=[3,52],cuts=checks,cancellations=pairs,swaps=moves)


def edge(i,j,atoms):
    return [(x,i,j) for x in atoms]


def ladder(i,j,labels,pool):
    path=[i]+pool[:len(labels)-1]+[j]
    return short([edge(a,b,f) for a,b,f in zip(path,path[1:],labels)])


def less(i,j,x,r,pool):
    k=len(x)
    if r==0:
        return []
    if r==1<<k:
        return [('s',i,j)]
    eq=test(x,r)[1:]
    forward=[]
    add=[]
    for a,atoms in enumerate(eq):
        if len(atoms)==1:
            add+=edge(pool[a],j,('s',x[a]))
        if a<k-1:
            part=edge(pool[a],pool[a+1],atoms)[::-1]
            add+=part
            forward+=part
    return bracket([('s',i,pool[0])],add+forward[::-1])


def comparator():
    counts=steps=0
    lengths=[]
    for k in range(10):
        x=list(range(k-1,-1,-1))
        pool=list(range(k+4,2*k+4))
        reg=['i','j']+pool
        stride=2<<k
        # All columns of the binary matrix on dirty registers, for each x and s.
        init={a:((1<<stride)-1)<<(stride*j) for j,a in enumerate(reg)}
        for a in [*x,'s']:
            init[a]=truth(k if a=='s' else a,k+1)*(
                ((1<<(stride*len(reg)))-1)//((1<<stride)-1))
        peak=0
        for r in range((1<<k)+1):
            t=less('i','j',x,r,pool)
            peak=max(peak,len(t))
            expected=init.copy()
            expected['j']^=((1<<r)-1)<<(1<<k)
            assert execute(t,init)==expected
            counts+=stride
            if r==1<<k:
                continue
            d=ladder('i','j',test(x,r),pool)
            assert execute(t+d,init)==execute(less('i','j',x,r+1,pool),init)
            steps+=stride
        assert peak<=12*(k+1)
        lengths.append(peak)
    emit("Short thresholds with full binary register matrices, zero to nine bits",
         truth_cases=counts,increments=steps,max_lengths=lengths)


def compiler():
    x=['a','b']
    w=['p','q','v']
    heads=['l','m']
    pool=list(range(6))
    # C(a,b)=(ab,not a) with two implementations differing on dirty work.
    a=[('s','t','v'),('s','a','v'),('a','b','q')]
    d=[('s','t','v'),('s','a','v'),('s','p','q'),('a','b','p')]
    h=[('q','j','l'),('v','j','m')]
    base=['s','t']+x+w+heads+['i','j']+pool
    z={r:truth(j,len(base)) for j,r in enumerate(base)}
    top=(1<<(1<<len(z)))-1
    truth_bits=[z['a']&z['b'],top^z['a']]
    enable=z['s']&z['t']&z['i']&(top^(z['p']|z['q']|z['v']))
    cases=0
    for r in [None,0,1,2,3]:
        labels=[('s',),('t',)]+[('s',u) for u in w]
        gate=enable
        if r is not None:
            labels+=test(x,r)[1:]
            for u in test(x,r)[1:]:
                gate&=(top^z[u[-1]]) if len(u)==2 else z[u[0]]
        guard=ladder('i','j',labels,pool)
        expected=z.copy()
        for u,hout in enumerate(heads):
            expected[hout]^=gate&truth_bits[u]
        for impl in [a,d]:
            assert execute(bracket(guard,impl[::-1]+h+impl),z)==expected
            cases+=1<<len(z)
        if r is not None:
            hv=[('s','j',t) for t,v in zip(heads,[r==3,r<2]) if v]
            assert execute(bracket(guard,hv),z)==expected
            cases+=1<<len(z)
    emit("Two different evaluators, short product and assignment leaf", wires=len(z),
         all_state_checks=cases)


def clause():
    base=['s',0,1,2,'i','j','p','q','b','c']
    z={r:truth(j,len(base)) for j,r in enumerate(base)}
    cases=0
    for literals in product(product(range(3),range(2)),repeat=3):
        f=[(b,) if sign else ('s',b) for b,sign in literals]
        label=edge('p','q',['s'])+ladder('p','q',f,['b','c'])
        w=short([edge('i','p',['s']),label,edge('q','j',['s'])])
        expected=z.copy()
        term=z['s']
        for a,sgn in literals:
            term&=z[a] if sgn else z[a]^z['s']
        expected['j']^=z['i']&(z['s']^term)
        assert execute(w,z)==expected
        cases+=1<<len(z)
    emit("Bounded nonlinear clause in a short product", all_state_checks=cases)


if __name__=="__main__":
    cut()
    comparator()
    compiler()
    clause()
