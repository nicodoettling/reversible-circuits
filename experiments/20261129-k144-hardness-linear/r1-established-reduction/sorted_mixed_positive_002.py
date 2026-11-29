"""The first sorted fixture exercised equality only at zero; demand both lamp values."""
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import sorted_mixed_001 as ac


def run():
    s=112
    cfg=(2,4,1)
    found={}
    for seed in (14429,714429,900409,94133,12790,61540):
        rng=random.Random(seed)
        point=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
        for pair in ((0,1),(0,2)):
            for label in range(2):
                expected=ac.mixed.lifted(s,ac.mixed.menu(pair,2,label),point,pair,cfg)
                word=ac.protected(pair,2,label)
                got=ac.mixed.lifted(s,ac.flags.axis.residual(word),point,pair,cfg)
                assert expected==got and got[0]==point
                found.setdefault(got[1],[seed,list(pair),label,len(word)])
    assert set(found)=={0,1}
    return found


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"positive_and_negative":run()},sort_keys=True))
