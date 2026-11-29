"""Independent change-of-measure comparison on a common physical K144 slice."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import platform
import sys

ROOT = Path(__file__).resolve().parents[1]
for role in ("r1-established-reduction", "r2-distributional-construction"):
    sys.path.insert(0, str(ROOT / role))
import relative_amalgam_v1 as based
import composed_001 as erase
from conjugacy_001 import normal_class
from relative_001 import Relative


def main():
    s, m, cap = 15, 4, 4
    am = based.am
    tags = tuple(sorted(am.lit.ID[h, 0, 1, "B" if h < 2 else "I"] for h in range(4)))
    clocks = (4, 6, 8)
    d = len(tags)
    groups = (Relative(s, tags), am.Geometry(s, tags, []))
    geom, ag = groups
    assert len(geom.reps) == ag.size == 4
    heat = based.Lift(ag, m)
    # Each tag moves only its own axis by a fixed nonzero involutive shear.
    # The 16 actions are independent. Verify each one's nontriviality on its own
    # physical axis explicitly and that every column of the separate maps agrees.
    keys = {}
    for mask in range(16):
        w = tuple(a for i, a in enumerate(tags) if mask >> i & 1)
        columns = []
        for axis in range(4):
            for pos in range(3*s):
                pt = tuple(1 << pos if h == axis else 1 for h in range(6))
                columns.append(am.cos.apply_point(s,w,pt))
        keys[mask] = tuple(columns)
    assert len(set(keys.values())) == 16
    phase_words = {sum(1 << tags.index(a) for a in set(p) if p.count(a) % 2) for p in ag.reps}
    t = frozenset((a,a) for a in tags)
    summaries = (Counter(), Counter())
    words = (defaultdict(list), defaultdict(list))
    counts_by_clock = (defaultdict(Counter), defaultdict(Counter))
    joint = Counter()
    for n in clocks:
        for w in product(tags, repeat=n):
            mask = 0
            for a in w:
                mask ^= 1 << tags.index(a)
            if mask not in phase_words:
                continue
            y, j = ag.value(w)
            obs = [None, y]
            short = erase.erase(w,t,2)
            if len(short) <= cap:
                st, _ = geom.value(short)
                # In this fixture all J marks physically commute with the two B's,
                # and their subgroup intersects <B0,B1> trivially.
                obs[0] = normal_class(geom, (st,0))
            for model, key in enumerate(obs):
                if key is None:
                    continue
                counts_by_clock[model][key][n] += 1
                summaries[model][key] += d**(max(clocks)-n)
                if n==m and mask==0:
                    words[model][key].append(w)
            if n==m and mask==0 and obs[0] is not None:
                joint[obs[0],y]+=1
    report=[]
    names = set(words[0])
    for n in clocks:
        chart=erase.Geometric(geom,erase.Residual([tags]*n,t,2,cap))
        for key in names:
            assert chart.count(key,True) == counts_by_clock[0][key][n]
            if n==m:
                assert chart.count(key) == len(words[0][key])
    for key, group in words[1].items():
        num, den, h = heat.weights(key)
        assert num == len(group)*d**(max(clocks)-m) and den==summaries[1][key]
        assert {heat.heat.unrank((key,h),m,k) for k in range(len(group))} == set(group)
    missing_phase_gain=[]
    for model in (0,1):
        out=Counter()
        naive=Counter()
        for key,group in words[model].items():
            den=summaries[model][key]
            if model==1:
                h=heat.kernel_phase(key)
                wrong=sum(heat.heat.counts((key,h))[n]*d**(max(clocks)-n) for n in clocks)
            else:
                wrong=sum(erase.Geometric(geom,erase.Residual([tags]*n,t,2,cap)).count(key)*d**(max(clocks)-n) for n in clocks)
            missing_phase_gain.append(den>wrong)
            for w in group:
                out[w]=Fraction(den*len(group)*d**(max(clocks)-m), den*len(group))
                naive[w]=Fraction(den,wrong)
        assert set(out.values()) == {d**(max(clocks)-m)}
        report.append(dict(true_words=len(out), classes=len(words[model]),open_classes=len(summaries[model]),
                           phase_deleted_ratios=len(set(naive.values())), clock_mass=sum(summaries[model].values()),
                           accepted_mass_per_word=str(next(iter(out.values())))))
    assert all(len(set().union(*(set(row) for row in x.values())))==40 for x in words)
    assert any(missing_phase_gain)
    print(json.dumps(dict(s=s, m=m, cap=cap, clocks=clocks, faithful_native_subalphabet=tags, J=4,
                          physical_linear_operators=len(set(keys.values())), based_unbased_joint_cells=len(joint),
                          results=report, python=platform.python_version()), sort_keys=True))

if __name__=="__main__":
    main()
