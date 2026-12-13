"""Bit-parallel truth-table and boundary tests for G1 networks."""
from collections import Counter
from itertools import product
from random import Random

from gates_v1 import c1_network, c1, f2_network, f2
from check_replay_v1 import write_report


def evaluate(net, inputs, outputs):
    assert net.n<=net.width
    assert len(set(inputs))==len(set(outputs))==len(inputs)
    assert 0<=min(outputs) and max(outputs)<1<<net.n

    def planes(points):
        masks = []
        for j in range(net.n):
            data = bytearray((len(points)+7)//8)
            for i,x in enumerate(points):
                data[i//8] |= ((x>>j)&1) << (i%8)
            masks.append(int.from_bytes(data,"little"))
        return masks + [0]*(net.width-net.n)
    start,expected = planes(inputs),planes(outputs)
    actual = start.copy()
    all_ones = (1<<len(inputs))-1
    for operations,want in [(net.ops,expected),(reversed(net.ops),start)]:
        for op in operations:
            assert 1<=len(op)<=3 and len(set(op))==len(op)
            assert min(op)>=0 and max(op)<net.width
            if len(op)==1:
                actual[op[0]] ^= all_ones
            elif len(op)==2:
                actual[op[0]] ^= actual[op[1]]
            else:
                actual[op[0]] ^= actual[op[1]] & actual[op[2]]
        assert actual==want
    assert net.apply(inputs[-1])==outputs[-1]
    assert net.apply(outputs[-1],inverse=True)==inputs[-1]


def clock_ref(x,p,b,a,w,i,c):
    q = 1<<w
    t,low = divmod(x,q**(b+a+1))
    if t >= p**p:
        return x
    # Integer right rotation brings the highest base-p digit to position 0.
    z,r = divmod(t,p**(p-1))
    old1 = r % p
    high = p*(r-old1)+p*((old1-i-1)%p)+(z+i)%p
    fields = [(low//q**h)%q for h in range(b+a+1)]
    if i<b:
        fields[i]+=c
    elif i<2*b:
        fields[i-b]-=c
    elif i<2*b+a:
        fields[-1]+=c*fields[i-b]
    elif i<2*b+2*a:
        fields[i-b-a]+=c
    elif i<2*b+3*a:
        fields[-1]-=c*fields[i-b-2*a]
    elif i<2*b+4*a:
        fields[i-b-3*a]-=c
    else:
        fields[-1]-=c
    return high*q**len(fields)+sum((z%q)*q**h for h,z in enumerate(fields))


def signed_ref(x,d,w,u,b):
    q = 1<<w
    v = [((x//q**h)%q)*(-1)**b for h in range(d)]
    v[-1] += u
    return sum((z%q)*q**((h+1)%d) for h,z in enumerate(v))


def measure(params, npoints, letters, builder, ref, full, tag):
    n = (npoints-1).bit_length()
    if full:
        inputs = list(range(1<<n))
    else:
        samples = {0,1,npoints-1,(1<<n)-1}
        if npoints < 1<<n:
            samples.add(npoints)
        for j in range(n):
            samples.add(1<<j)
            samples.add((npoints-1)^(1<<j))
        for seed in (19123,16177):
            rng = Random(seed)
            samples.update(rng.getrandbits(n) for _ in range(72))
            samples.update(rng.randrange(npoints) for _ in range(72))
        inputs = sorted(samples)
    hist = Counter()
    vectors = set()
    for gate in letters:
        net = builder(*gate)
        assert n==net.n
        outputs = [ref(x,*gate) for x in inputs]
        evaluate(net, inputs, outputs)
        assert tuple(outputs) not in vectors
        vectors.add(tuple(outputs))
        hist[(net.width-n,len(net.ops))] += 1
    return dict(model=tag,params=params,n=n,N=npoints,full=full,inputs=len(inputs),
                invalid=sum(x>=npoints for x in inputs),letters=len(vectors),
                ancilla_min=min(a for a,s in hist),ancilla_max=max(a for a,s in hist),
                ops_min=min(s for a,s in hist),ops_max=max(s for a,s in hist),
                gates_total=sum(s*r for (a,s),r in hist.items()))


def clock(b,a,w,full):
    p = 2*b+4*a+1
    N = p**p*2**(w*(b+a+1))
    make = lambda i,c: c1_network(b,a,w,i,c)
    if (b,a,w)==(1,1,4):
        make = lambda i,c: c1(1,i,c)
    return measure([b,a,w], N, product(range(p),range(1<<w)), make,
                   lambda x,i,c:clock_ref(x,p,b,a,w,i,c), full, "C1")


def signed(d,w,full):
    make = lambda u,b:f2_network(d,w,u,b)
    if (d,w)==(16,3):
        make = lambda u,b:f2(2,u,b)
    return measure([d,w],1<<(d*w),product(range(1<<w),range(2)),make,
                   lambda x,u,b:signed_ref(x,d,w,u,b),full,"F2Q")


if __name__=="__main__":
    write_report(dict(seeds=[19123,16177],
                      clocks=[clock(*args) for args in [(1,0,1,True),(0,1,1,True),
                                                        (1,1,4,False),(2,1,2,False)]],
                      signed=[signed(*args) for args in [(1,2,True),(2,2,True),
                                          (3,2,True),(2,5,True),(16,3,False)]]))
