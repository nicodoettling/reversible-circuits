"""Independent semantic prediction and code checks for actual changing bit five."""
from itertools import product
import json
import platform
import random

from clock_checks_v1 import eval_half
import grid_incidence_v1 as native


def shift(n, s, stride):
    return (n >> stride) | ((n % (1 << stride)) << (s-stride))


def drive(x, y, s, stride, exp):
    for _ in range(abs(exp)):
        if exp > 0:
            x,y = x ^ shift(x^y,s,stride), x^y
        else:
            x,y = x ^ shift(y,s,stride), x^y^shift(y,s,stride)
    return x,y


def predicted(s, table, mask, point):
    result = list(point)
    low = (1 << s)-1
    for j,grid in enumerate(native.GRIDS):
        h,t,a,b = grid.writer,grid.reader,grid.target,grid.sentinel
        work = point[h] >> (s*a) & low, point[h] >> (s*b) & low
        reader = point[t] >> s & low, point[t] >> (2*s) & low
        for i,edge in enumerate(table.edges):
            if not (mask >> i & 1):
                continue
            row,col = edge[j*2:j*2+2]
            l = drive(*work,s,2,-row)[1] & 1
            f = drive(*reader,s,1,-col)[0] & 1
            if (point[h]&1) ^ (l&f):
                v,w = drive(2,0,s,2,row)
                result[h] ^= (v << (s*a)) ^ (w << (s*b))
    return tuple(result)


def codes():
    stats=[]
    for r in (1,2,3,4):
        table = native.GridTemplate(r)
        assert len(set(table.edges)) == len(table.edges)
        assert len(table.pivots) == 2*r*r-1
        assert len(table.base) <= 1520*r*r and len(table.base)%2 == 0
        if len(table.edges) <= 16:
            real = set()
            for m in range(1 << len(table.edges)):
                parity = set()
                for i,(x,y,u,v) in enumerate(table.edges):
                    if m >> i & 1:
                        parity.symmetric_difference_update(((0,x,y),(1,u,v)))
                if not parity:
                    real.add(m)
            encoded={table.lift(0,i) for i in range(1 << len(table.kernel))}
            assert encoded==real
        for i,j in enumerate(table.selector):
            alt=table.encode(1<<i)
            assert alt[j]^table.base[j]==32
            assert alt[:j]==table.base[:j] and alt[j+1:]==table.base[j+1:]
        stats.append([r,len(table.edges),len(table.kernel),len(table.base)])
    return stats


def semantics():
    checks=[]
    for s,r in [(15,2),(19,3)]:
        table = native.GridTemplate(r)
        rng=random.Random(53912+s)
        masks = [0,(1<<len(table.edges))-1] + [1<<i for i in range(len(table.edges))]
        masks += [rng.getrandbits(len(table.edges)) for _ in range(5)]
        masks += [table.lift(0,rng.getrandbits(len(table.kernel))) for _ in range(3)]
        points=[tuple(rng.randrange(1,1<<(3*s)) for _ in range(6)) for _ in range(3)]
        # Enable the nonlinear control on one pair alone with writer source zero.
        points.append((1<<(2*s),2,1<<s,1,1,1))
        points.append((2,1<<s,1,1<<s,1,1))
        for mask in masks:
            word=table.encode(mask)
            for q in points:
                expected=predicted(s,table,mask,q)
                actual=eval_half(s,word,q)
                assert expected==actual
                if table.syndrome(mask)==0:
                    assert actual==q
        checks.append([s,r,len(masks),len(points),len(table.base)])
    return checks


def whole():
    records=[]
    for s in (15,224):
        for seed in (719,4611,87107):
            rng=random.Random(seed)
            w=native.sample(s,rng.getrandbits)
            assert len(w)==36*s
            p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
            assert eval_half(s,w,p)==p
            records.append([s,seed,len(w)])
    return records


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"codes":codes(),
                      "native":semantics(),"whole":whole()},indent=2))
