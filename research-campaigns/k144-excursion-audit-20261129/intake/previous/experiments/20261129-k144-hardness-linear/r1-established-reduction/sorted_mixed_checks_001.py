"""Finite whole-cell preservation after actual six-axis sorting and G fencing."""
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import sorted_mixed_001 as ac


def run():
    s=112
    cfg=(2,4,1)
    cases=[]
    for seed in (14429,714429,900409):
        rng=random.Random(seed)
        p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
        for pair in ((0,1),(2,4)):
            for j in range(2):
                original=ac.mixed.menu(pair,2,j)
                w=ac.protected(pair,2,j)
                z=ac.flags.axis.residual(w)
                assert len(w)==len(original)+14
                assert not ac.flags.fshadow(w)
                for h in range(6):
                    flags=ac.flags.high((0,ac.flags.IDFRAME),tuple(a for a in z if a//24==h))
                    assert flags==(0,ac.flags.IDFRAME)
                desired=ac.mixed.lifted(s,original,p,pair,cfg)
                assert desired==ac.mixed.lifted(s,z,p,pair,cfg) and desired[0]==p
                cases.append([seed,list(pair),j,len(w),len(z),desired[1]])
    return cases


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"protected":run()},sort_keys=True))
