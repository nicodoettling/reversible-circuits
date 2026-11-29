"""Finite algebraic checks for the intrinsic kernel seed and growing GL projection."""
from math import prod
from pathlib import Path
import json
import platform
import random
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PREVIOUS=HERE.parents[2]/"research-campaigns/k144-hardness-linear-20261129/intake/positive/campaign/intake/previous/experiment"
sys.path.insert(0,str(PREVIOUS/"r1-model"))
import k144_v1 as model
import matrix_section_001 as section
import structural_001 as seed
import syndrome_001 as dsd


def stacks(w):
    parts=[[] for _ in range(6)]
    for a in w:
        if a%4==2:
            axis=a//24
            root=(a//4)%6
            if parts[axis] and parts[axis][-1]==root:
                parts[axis].pop()
            else:
                parts[axis].append(root)
    return parts


def recover(s,w):
    values=stacks(w)
    sizes=[]
    locals_=[]
    for v in values:
        rank=0
        for i,x in enumerate(v):
            options=[a for a in range(6) if not i or a!=v[i-1]]
            rank=rank*len(options)+options.index(x)
        sizes.append(6*5**(len(v)-1))
        locals_.append(rank)
    rank=0
    for i in reversed(range(6)):
        rank=rank*sizes[i]+locals_[i]
    k,n,_=dsd.sizes(s)
    cell=prod(sizes)//(1<<(k*n+k))
    x=rank//cell
    return tuple((x>>(j*n))&((1<<n)-1) for j in range(k)),x>>(k*n)


def rows_from_word(t,w):
    n=3*t
    images=[section.image(t,w,1<<j) for j in range(n)]
    return tuple(sum(((v>>i)&1)<<j for j,v in enumerate(images)) for i in range(n))


def word_image(s,w,point):
    return model.eval_word(s,tuple(model.SYMBOLS[a] for a in w),point)


def main():
    runs=[]
    for s in (15,16,60):
        for sd in (14429,714429,900409):
            rng=random.Random(sd)
            point=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
            for axis in range(6):
                for rid,root in enumerate(seed.ROOTS):
                    menu=seed.menu_b(axis,*root)
                    assert word_image(s,menu,point)==point
                    assert stacks(menu)==[([rid] if h==axis else []) for h in range(6)]
            k,n,_=dsd.sizes(s)
            mat=tuple(rng.getrandbits(n) for _ in range(k))
            y=rng.getrandbits(k)
            for level in (0,1,2):
                w=seed.emit(s,mat,y,rng.getrandbits,level)
                assert len(w)==36*s and word_image(s,w,point)==point
                assert recover(s,w)==(mat,y)
            runs.append([s,sd])
    checks=[]
    for t in (2,3,4):
        for sd in (14429,714429,900409):
            rng=random.Random(sd)
            n=3*t
            rows=[1<<j for j in range(n)]
            for _ in range(6*n):
                i,j=rng.sample(range(n),2)
                rows[i]^=rows[j]
            marks=section.navigate(t,rows)
            assert rows_from_word(t,marks)==tuple(rows)
            assert len(marks)<=225792*t*t
            w=section.physical(5,marks)
            assert rows_from_word(t,stacks(w)[5])==tuple(rows)
            checks.append([t,sd,len(marks)])
    t=15
    for column,targets in ((0,(1<<1)|(1<<16)|(1<<44)),(17,(1<<0)|(1<<18)|(1<<40))):
        v=section.star(t,column,targets)
        expected=tuple((1<<j)^((1<<column) if (targets>>j)&1 else 0) for j in range(3*t))
        assert rows_from_word(t,v)==expected
    for t,k in ((2,1),(15,3),(33,8)):
        for sd in (14429,714429,900409):
            rng=random.Random(sd)
            h=tuple(rng.getrandbits(2*k) for _ in range(k))
            y=rng.getrandbits(k)
            for draw in (rng.getrandbits,lambda n:0):
                rows=section.programmed(t,h,y,7,draw)
                assert all((rows[i]&((1<<(2*k))-1))==h[i] and ((rows[i]>>(2*k))&1)==((y>>i)&1) for i in range(k))
                basis={}
                assert all(section.independent(basis,r) for r in rows)
    try:
        section.navigate(2,(0,)*6)
    except ValueError:
        pass
    else:
        raise AssertionError("singular navigation accepted")
    return {"python":platform.python_version(),"structural_seeds":runs,"dense_GL_navigation":checks,
            "t15_sparse_stars":2,"programmed_and_forced_fallbacks":18,"full_s15_projection_trivial":section.target_size(15)==0}


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True))
