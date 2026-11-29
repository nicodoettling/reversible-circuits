"""Faithful small reference and exact signed-boundary regressions."""
from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
from pathlib import Path
import platform
import random
import sys

import aligned_carrier_v1 as carrier
import shared_boundary_v1 as boundary
from core_checks_v1 import ref
from clock_checks_v1 import eval_half


def faithful_masks():
    buckets = defaultdict(list)
    for a,b in itertools.product(range(144),repeat=2):
        buckets[ref.positive_key((a,b))].append((a,b))
    masks = Counter()
    colors = Counter()
    for pairs in buckets.values():
        for a,b in pairs:
            for e,c in pairs:
                mask = int(a == b) + 2*int(c == e)
                masks[mask] += 1
                if mask == 3:
                    colors[a,e] += 1
    assert masks == {3:144**2,0:52740-144**2}
    assert len(colors) == 144**2 and set(colors.values()) == {1}
    return {"s":15,"m":4,"mask_counts":masks,"distinct_color_pairs":len(colors)}


def exact_sensor():
    # Arbitrary q-batch Boolean means, including unrelated nuisance modes.
    F = Fraction
    rows = []
    for p,r,ue,ua,re,ra in [(F(1,2),F(1,8),F(1,5),1,F(3,7),0),
                             (F(4,5),F(3,4),1,F(3,8),0,F(1,9))]:
        def mean(pr,e,a):
            result = F(1,2)
            for index,prob,accept in ((0,pr,e),(1,1-pr,a)):
                for noise,t in ((0,F(3,4)),(1,F(1,4))):
                    weight = F(3,4) if index^noise == 0 else F(-1,4)
                    result += prob*t*weight*(accept-re)/2
            return result
        gap = mean(p,ue,ua)-mean(r,re,ra)
        assert gap == p*(ue-re)/4
        rows.append({"bulk_e_mass":str(p),"acceptance_gap":str(gap)})
    return rows


def linear():
    result = []
    s = 15
    k = carrier.rows(s)
    assert k == 1
    alphabet_a = boundary.clock.INDEX[0,0,2,"I"]
    probe = (1<<(2*s),1,1,1,1,1)
    for seed in [11307,73085,108131]:
        rng = random.Random(seed)
        for h in [0,1]:
            core = boundary.open_control(s,h,rng.getrandbits)
            w = boundary.tree.inflate(s,core,rng.getrandbits)
            assert len(w) == 36*s and boundary.tree.reduce_word(w) == core
            expected = eval_half(s,(alphabet_a,),probe) if h else probe
            assert eval_half(s,w,probe) == expected
            # Force a square carrier at the exact target length for opcode coverage.
            guaranteed = (0,)*(36*s-4) + ((0,0,0,0) if h==0 else (
                boundary.clock.INDEX[0,0,1,"I"],boundary.clock.INDEX[0,1,2,"I"])*2)
            for row,y in itertools.product(range(4),range(2)):
                changed = carrier.program(s,guaranteed,(row,),y)
                assert changed[0] == changed[1] == (row|y<<2)
                assert eval_half(s,changed,probe) == expected
            changed = carrier.program(s,w,(2,),1)
            assert eval_half(s,changed,probe) == expected
            result.append([seed,h,len(core),sum(x==y for x,y in zip(w[::2],w[1::2]))])
    # Force the shortage branch on a genuine alternating six-relation power.
    u,v = boundary.clock.INDEX[0,0,1,"I"],boundary.clock.INDEX[0,1,0,"I"]
    nomarks = (u,v)*(18*s)
    assert carrier.program(s,nomarks,(1,),1) == nomarks
    assert eval_half(s,nomarks,probe) == probe
    return result


if __name__ == "__main__":
    print(json.dumps({"python":platform.python_version(),"literal_reference":faithful_masks(),
                      "signed":exact_sensor(),"linear":linear(),"shortage_test":"passed"},
                     sort_keys=True,indent=2))
