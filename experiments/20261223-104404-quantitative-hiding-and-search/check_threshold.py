"""All register settings via bit slicing and symbolic linear rows. Standard library."""
from itertools import product
from check_prefix import emit


def bracket(p,q):
    return p+q+p[::-1]+q[::-1]


def pure(i,j,labels,pool):
    if len(labels)==1:
        return [(x,i,j) for x in labels[0]]
    r=len(labels)//2
    a=pool[0]
    return bracket(pure(i,a,labels[:r],pool[1:r]),pure(a,j,labels[r:],pool[r:]))


def test(x,r):
    return [('s',)]+[(a,) if (r>>(len(x)-1-u))&1 else ('s',a)
                     for u,a in enumerate(x)]


def lt(i,j,x,r,pool):
    k=len(x)
    if r==0:
        return []
    if r==2**k:
        return [('s',i,j)]
    if k==1:
        return pure(i,j,test(x,0),pool)
    u=k//2
    a,b=divmod(r,1<<(k-u))
    h=pool[0]
    return lt(i,j,x[:u],a,pool[u+1:])+bracket(
        pure(i,h,test(x[:u],a),pool[1:u+1]),lt(h,j,x[u:],b,pool[u+1:]))


def truth(pos,width):
    skip=1<<pos
    return ((1<<skip)-1)<<skip if pos==width-1 else (
        (((1<<skip)-1)<<skip)*(((1<<(1<<width))-1)//((1<<(skip*2))-1)))


def execute(word,state):
    out=state.copy()
    for a,b,c in reversed(word):
        assert len({a,b,c})==3
        out[c]^=out[a]&out[b]
    return out


def comparator():
    counts=doors=0
    peak=[]
    for k in range(8):
        x=list(range(k-1,-1,-1))
        mask={a:truth(a,k+1) for a in range(k)}
        mask['s']=truth(k,k+1)
        pool=list(range(k+4,3*k+6))
        reg=['i','j']+pool
        stride=2<<(k)
        # Each segment stores one column of the linear register map, all base cases.
        init={a:((1<<stride)-1)<<(stride*j) for j,a in enumerate(reg)}
        init.update({a:m*(((1<<(stride*len(reg)))-1)//((1<<stride)-1))
                     for a,m in mask.items()})
        lengths=[]
        for r in range((1<<k)+1):
            t=lt('i','j',x,r,pool)
            lengths.append(len(t))
            expected=init.copy()
            expected['j']^=((1<<r)-1)<<(1<<k)
            assert execute(t,init)==expected
            counts+=stride
            if r==1<<k:
                continue
            d=pure('i','j',test(x,r),pool)
            y=execute(t+d,init)
            assert y==execute(lt('i','j',x,r+1,pool),init)
            doors+=stride
        peak.append(max(lengths))
    emit("Threshold and right increments, widths 0 through 7", truth_cases=counts,
         increments=doors, max_lengths=peak)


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
        guard=pure('i','j',labels,pool)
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
    emit("Dirty two-output guard and four common leaves", wires=len(z),
         all_state_checks=cases)


def clauses():
    count=0
    for clause in product(product(range(3),range(2)),repeat=3):
        for r in product(range(2),repeat=3):
            if any(r[i]^e for i,e in clause):
                continue
            for s in range(2):
                for x in product(range(2),repeat=3):
                    g=s
                    f=1
                    for i,e in clause:
                        g&=x[i] if r[i] else x[i]^s
                        f&=x[i] if e else s^x[i]
                    assert g&(s^f)==0
                    count+=1
    emit("A falsified signed three-literal factor on three variables", cases=count)


if __name__=="__main__":
    comparator()
    compiler()
    clauses()
