"""Decisive checks for current disintegration and the two new mixed identities."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import platform
import random
import sys

import currents_v1 as c

BASE = Path(__file__).resolve().parents[3]
INTAKE = BASE / "research-campaigns/k144-hardness-linear-20261129/intake/positive/campaign/intake/previous/experiment"
sys.path.insert(0, str(INTAKE / "r1-model"))
sys.path.insert(0, str(INTAKE / "r3-reference-and-redteam"))
import k144_v1 as native
import k144_short_reference as pair_reference


def actual(s, word, point):
    return native.eval_word(s, tuple(c.SYMBOLS[a] for a in word), point)


def alternate(s, word, point):
    r = list(point)
    if 0 in r:
        return tuple(r)
    mask = (1 << s) - 1
    for a in reversed(word):
        h, i, j, t = c.SYMBOLS[a]
        source = (r[h] >> (s*j)) & mask
        if t == "G":
            low = 1
            for k in range(6):
                if k != h and (h,k) != (0,1):
                    low ^= r[k] & 1
            change = low & source & 1
        else:
            change = native.matrix_image(s, t, source)
        r[h] ^= change << (s*i)
    return tuple(r)


def relations():
    output = []
    for s in (15,16,31):
        w = c.triangle(0,1,2)
        b = c.batched(0,0,1)
        p = (1 << s, 1 << (2*s), 1 << s, 1, 1, 1)
        q = (1 << s, 1, 1, 1, 1, 1)
        projected = tuple(a for a in b if c.SYMBOLS[a][0] == 0)
        assert len(w) == 464 and actual(s,w,p) == p
        assert alternate(s,w,p) == (p[0]^1, *p[1:])
        assert len(b) == 174 and actual(s,b,q) == q
        assert actual(s,projected,q) == (q[0]^1, *q[1:])
        assert alternate(s,b,p) == p
        output.append(dict(s=s,triangle_length=len(w),batch_length=len(b),triangle_separator=p,batch_projection=q))
    return output


def m4():
    buckets = defaultdict(list)
    for a in range(144):
        for b in range(144):
            buckets[pair_reference.positive_key((a,b))].append((a,b))
    by_graph = Counter()
    for pairs in buckets.values():
        for a,b in pairs:
            for d,t in pairs:
                # No positive identity has length 1 or 3. p1 and p3 coincide
                # exactly when the first and last letters coincide. p2 is the
                # root exactly on a square. The references certify p4=root.
                path = (0,1,0 if a==b else 2,1 if a==d else 3,0)
                word = (a,b,t,d)
                edges = Counter((path[i],word[i],path[i+1]) for i in range(4))
                normalized = tuple(sorted(c.canonical(0,edges).items()))
                by_graph[normalized] += 1
    for key, count in by_graph.items():
        assert c.euler_count(Counter(dict(key))) == count
    assert sum(by_graph.values()) == 52740
    return dict(total_words=sum(by_graph.values()),current_types=len(by_graph),
                current_multiplicity_histogram=dict(Counter(by_graph.values())),
                source="frozen complete length-four pair classes at s=15")


def sampled():
    outputs = []
    for seed in (23619,23620,23621):
        tape = random.Random(seed)
        s = 15
        edges = c.real_current(s,tape.getrandbits)
        word = c.euler_word(edges,s,tape.getrandbits)
        assert len(word)==540 and all(x%2==0 for x in Counter(word).values())
        for _ in range(4):
            point = tuple(tape.randrange(1,1<<(3*s)) for _ in range(6))
            assert actual(s,word,point)==point
        steps = c.undirected_transitions(edges)
        bad = 0
        for u,row in steps.items():
            for a,v in row.items():
                for b,w in steps[v].items():
                    if a==b or c.SYMBOLS[a][:3] != c.SYMBOLS[b][:3]:
                        continue
                    z = steps[w].get(a)
                    if z is not None and b in steps[z] and steps[z][b] != u:
                        bad += 1
        outputs.append(dict(s=s,m=len(word),seed=seed,vertices=len(steps),used_arc_types=len(edges),
                            literal_even=True,checked_random_points=4,ordered_false_same_root_abab_paths=bad))
    return outputs


def run(which):
    return dict(python=platform.python_version(),dependencies="stdlib, pinned local K144",
                sections={name: f() for name,f in (("relations",relations),("m4",m4),("sampled",sampled))
                          if which in ("all",name)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("which",choices=("all","relations","m4","sampled"))
    print(json.dumps(run(parser.parse_args().which),indent=2,sort_keys=True))
