"""Finite native regression for dense banks, derivatives and local correction."""
from itertools import product
import json
import platform
import random

import correction_v1 as fix
import degree_compare_v1 as degree
import dense_banks_v1 as dense
import cosets_v2 as c


def dense_checks():
    output=[]
    for s in (15,16,31):
        for table in (dense.Bank(0,1),dense.Bank(0,1,2)):
            n=3
            tests=0
            for z in (0,1,3,7):
                w=table.literal(n,z)
                assert len(w)==table.cost(n)
                p0=[1]*6
                p0[0]=1<<(2*s)
                r=random.Random(1000+37*s+z)
                samples=[tuple(p0)]
                for _ in range(2):
                    p=[r.randrange(1,1<<(3*s)) for h in range(6)]
                    p[0]|=1<<(2*s)
                    samples.append(tuple(p))
                for p in samples:
                    assert c.apply_point(s,w,p)==table.apply(s,n,z,p)
                    tests+=1
            ops=(dense.TableOp(table,3,5),dense.TableOp(table,3,5))
            raw,states=dense.prefix_descriptors(s,ops,4)
            assert raw==table.literal(3,5)*2+(0,)*4
            for cut in range(0,len(raw),77):
                a,u=states[cut]
                phi=dense.apply_ops(s,a,c.apply_point(s,u,samples[-1]))
                assert phi==c.apply_point(s,raw[:cut],samples[-1])
            output.append(dict(s=s,primitive=len(table.primitive()),native_checks=tests,
                               total=len(raw),prefix_checks=len(range(0,len(raw),77))))
    return output


def derivatives():
    s=15
    d=(c.literal.ID[0,0,1,"I"],)
    idx=(3,4)
    f=degree.derivative_formula(s,d,(0,0,0,0,0,0),idx,outputs=(0,1,2))
    assert not c.short.satisfiable(f)
    # For a coordinate unit, the first derivative of the empty identity is one
    # on the identical output coordinate, with every other axis pinned valid.
    g=degree.derivative_formula(s,(),(0,0,0,0,0,0),(1,),outputs=(1,))
    assert c.short.satisfiable(g)
    return dict(two_direction_affine_zero=True,identity_first_derivative=True)


def local_correction():
    # Algebraically exhaustive, artificially tiny domain: no reliance on native
    # long decisions. A degree-2 vector function perturbed at one point.
    dim,d=4,2
    N=1<<dim
    def p(x):
        return x ^ (((x>>1&1)*(x>>2&1))<<3)
    def noise(x):
        return p(x)^(1 if x==0 else 0)
    clean=noisy=total=0
    for x in range(N):
        for dirs in product(range(N),repeat=d+1):
            masks=fix.offsets(dirs)
            y=z=0
            for shift in masks:
                y^=p(x^shift)
                z^=noise(x^shift)
            clean+=y==p(x)
            noisy+=z==p(x)
            total+=1
    assert clean==total and total-noisy<=(2**(d+1)-1)*total//N
    # Native actual-identity and a fixed I shear are global degree 1 on valid
    # points, except for the invalid-label completion. Force shifts 0, so the
    # local polynomial decoder reduces to the actual direct value on every x.
    s=15
    w=(c.literal.ID[0,0,1,"I"],)
    dec=fix.Decoder(s,w,1,3,lambda width:0)
    samples=((1<<s,1,1,1,1,1),(0,1,1,1,1,1))
    for p0 in samples:
        assert dec.evaluate(p0)==c.apply_point(s,w,p0)
    return dict(trials=total,clean=clean,single_spike_correct=noisy,native_zero_shift_cases=2)


if __name__=='__main__':
    print(json.dumps(dict(python=platform.python_version(),dense=dense_checks(),derivative=derivatives(),
                          local_correction=local_correction()),sort_keys=True,indent=2))
