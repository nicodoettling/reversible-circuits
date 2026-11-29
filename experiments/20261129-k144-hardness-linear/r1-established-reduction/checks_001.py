"""Deterministic regressions for the first-return and binary syndrome routes."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import comb
from pathlib import Path
import json
import platform
import random
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREVIOUS = (ROOT / "research-campaigns/k144-hardness-linear-20261129/intake/positive"
            / "campaign/intake/previous/experiment")
sys.path.insert(0, str(PREVIOUS / "r1-model"))
sys.path.insert(0, str(PREVIOUS / "r3-reference-and-redteam"))
import k144_v1 as m1
import k144_short_reference as reference
import cyclewalk_001 as cycle
import syndrome_001 as dsd


def cap_counts():
    checked = 0
    for size in range(1, 7):
        for marked in range(1, size + 1):
            for tries in range(size + 1):
                actual = Counter()
                for perm in permutations(range(size)):
                    at = 0
                    for _ in range(tries):
                        at = perm[at]
                        if at < marked:
                            break
                    else:
                        at = 0
                    actual[at] += 1
                miss = Fraction(comb(size - marked, tries), comb(size, tries))
                total = sum(actual.values())
                for value in range(marked):
                    want = (1-miss)/marked + (miss if value == 0 else 0)
                    assert Fraction(actual[value], total) == want
                checked += 1
    excluded = 0
    for perm in permutations(range(2)):
        at = 0
        for _ in range(2):
            at = perm[at]
            if at == 1:
                break
        else:
            excluded += 1
    assert excluded == 1
    return {"complete_cases": checked, "start_excluded_miss": "1/2"}


def short_reference():
    buckets = defaultdict(list)
    for a, b in product(range(144), repeat=2):
        buckets[reference.positive_key((a,b))].append((a,b))
    counts = Counter()
    for pairs in buckets.values():
        for a, b in pairs:
            for d, c in pairs:
                word = (a,b,c,d)
                counts["all"] += 1
                counts["certified"] += int(cycle.certified(15,word))
                counts["prefix_00_or_11"] += int(word[:2] in ((0,0),(1,1)))
    assert counts["all"] == 52740 and counts["prefix_00_or_11"] == 288
    return counts


def letters(i, j, coeff):
    return (0, i, j, coeff)


def macros():
    u = (letters(0,1,"B"),)
    d = (letters(0,2,"B"), letters(2,1,"B")) * 2
    c = (letters(1,0,"B"),)
    words = (c, u+c+u, d+c+d[::-1])
    x, y = letters(0,2,"I"), letters(2,1,"I")
    odd = (x,y,x,y,letters(0,1,"I"))
    swap = (letters(0,1,"I"),letters(1,0,"I"),letters(0,1,"I"))
    digits = (u+swap+odd, u+(letters(0,1,"I"),)+swap+(letters(0,1,"I"),)*4)
    out = {}
    for s, depth in ((15,2),(16,3),(31,6)):
        g = Counter()
        for path in product(range(3),repeat=depth):
            reduced = []
            for j in path:
                if reduced and reduced[-1]==j:
                    reduced.pop()
                else:
                    reduced.append(j)
            word = sum((words[j] for j in path),())
            # Two vectors isolate both columns of every constant cyclic matrix.
            moved = False
            for val in (1,1<<s):
                point = (val,1,1,1,1,1)
                moved |= m1.eval_word(s,word,point) != point
            assert moved == bool(reduced)
            g["comparison_closed"] += int(not moved)
            g["comparison_total"] += 1
        for width in (1,3,6):
            images = set()
            for path in product(range(2),repeat=width):
                word = sum((digits[j] for j in path),())
                assert len(word)==9*width
                images.add(m1.eval_word(s,word,(1,1,1,1,1,1)))
            assert len(images) == 1<<width
            g[f"continued_fraction_images_{width}"] = len(images)
        out[s] = g
    return out


def cycle_tapes():
    summary = {}
    for s in (15,16):
        m, ranks, bits = cycle.dimensions(s)
        fallback = (0,) * m
        assert cycle.compile_with_permutation(s,lambda _:ranks,2) == fallback
        rank = 144**(m-1)+144**(m-2)
        word = cycle.compile_with_permutation(s,lambda _:rank,1)
        assert word==(1,1)+(0,)*(m-2) and cycle.certified(s,word)
        for seed in (14429,714429,900409):
            rng=random.Random(seed)
            result=cycle.compile_ideal_control(s,rng.getrandbits)
            assert len(result)==m and cycle.certified(s,result)
            summary[f"{s}:{seed}"]=int(result==fallback)
    return summary


def syndrome_fibres():
    summary = {}
    for rows,cols in ((1,2),(2,4)):
        s=15*rows*rows
        counter=Counter()
        for matrix in product(range(1<<cols),repeat=rows):
            for y in range(1<<rows):
                points = tuple(x for x in range(1<<cols) if dsd.syndrome(matrix,x)==y)
                images=Counter(dsd.coset_sample(matrix,cols,y,lambda _,v=t:v)
                               for t in range(1<<cols))
                if None in images:
                    assert images == {None:1<<cols}
                    counter["rank_deficient_systems"] += 1
                    continue
                assert set(images)==set(points) and len(set(images.values()))==1
                counter["full_rank_systems"]+=1
        summary[f"fibres_{rows}_{cols}"]=dict(counter)
        for nweight in range(cols+1):
            assert {dsd.weight_mask(cols,nweight,r) for r in range(comb(cols,nweight))} == {
                x for x in range(1<<cols) if x.bit_count()==nweight}
    s=15
    words=set()
    for row in (1,2,3):
        for x in range(4):
            y=dsd.syndrome((row,),x)
            word=dsd.relation_word(s,(row,),y,x)
            false=dsd.relation_word(s,(row,),y^1,x)
            valid=(1<<(2*s),1,1,1,1,1)
            assert cycle.constant_identity(s,word) and not cycle.constant_identity(s,false)
            assert m1.eval_word(s,tuple(m1.SYMBOLS[g] for g in false),valid)!=valid
            assert len(word)==len(false)==36*s
            words.add(word)
    assert len(words)==12
    summary["distinct_s15_equations"]=len(words)
    for s in (15,60,960):
        for planted in (False,True):
            for seed in (14429,714429,900409):
                rng=random.Random(seed)
                word=dsd.sample(s,rng.getrandbits,planted)
                assert len(word)==36*s and word[:2] in ((0,0),(1,1))
                # Test a point independently, without claiming a finite basis proof at s=960.
                point=(1+(1<<s)+(1<<(2*s)),1,1,1,1,1)
                letters_ = tuple(m1.SYMBOLS[g] for g in word)
                assert m1.eval_word(s,letters_,point)==point
    summary["ordinary_draws"]=18
    return summary


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"cycle":cap_counts(),
                      "reference_s15_m4":short_reference(),"macros":macros(),
                      "cycle_tapes":cycle_tapes(),"syndrome":syndrome_fibres()},
                     indent=2,sort_keys=True))
