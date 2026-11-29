"""Coordinator checks for the literal K144 sampler, with deterministic inputs."""
import argparse
from collections import Counter, deque
from fractions import Fraction
import itertools
import json
import platform
import random
import sys

import column_decision_v1 as cd
import sampler_v1


def relation_certificate(word):
    """Search only two true rewrite rules. Return the derivation or None."""
    queue = deque([(word, ())])
    seen = {word}
    while queue:
        current, history = queue.popleft()
        if not current:
            return history
        for i, (a, b) in enumerate(zip(current, current[1:])):
            if a == b:
                shorter = current[:i] + current[i+2:]
                move = ("square", i, a)
            elif cd.commutes(a, b):
                shorter = current[:i] + (b, a) + current[i+2:]
                move = ("commute", i, a, b)
            else:
                continue
            if shorter not in seen:
                seen.add(shorter)
                queue.append((shorter, history + (move,)))
    return None


def draws(s):
    results = []
    for seed in ([7, 19, 43] if s == 15 else [7]):
        rng = random.Random(seed)
        widths = Counter()
        def read_bits(b):
            widths[b] += 1
            return rng.getrandbits(b)
        w = sampler_v1.sample(s, read_bits)
        certificate = relation_certificate(w)
        results.append(dict(s=s, seed=seed, m=len(w), word=w,
                            draws=sorted(widths.items()), rewrite_certificate=certificate))
    return results


def structure(s):
    index = cd.SYMBOLS.index
    word = tuple(index(a) for a in [(4,0,1,"G"), (1,1,2,"B"), (0,2,1,"A"),
                                      (5,1,0,"G"), (0,0,2,"I")])
    f = cd.trajectory(s, word)
    counts = Counter(f.columns[2:])
    # Variables are ordered within each column by their creation IDs.
    order = sorted(range(2,len(f.columns)), key=lambda v: (f.columns[v], v))
    pos = {v:i for i,v in enumerate(order)}
    first = list(range(len(order)))
    long_edges = set()
    for clause in f.clauses:
        vs = [abs(k) for k in clause]
        lower = min((pos[v] for v in vs), default=0)
        for v in vs:
            first[pos[v]] = min(first[pos[v]],lower)
        for a,b in itertools.combinations(vs,2):
            if abs(f.columns[a]-f.columns[b]) > 1:
                long_edges.add(tuple(sorted((a,b))))
    # A later vertex at elimination position j is live for cuts [first[j],j).
    events = [0]*(len(order)+1)
    for j,start in enumerate(first):
        if start < j:
            events[start] += 1
            events[j] -= 1
    active = peak = 0
    for event in events:
        active += event
        peak = max(peak, active)
    assert all(max(f.columns[a],f.columns[b])==s-1 for a,b in long_edges)
    assert peak <= 2*max(counts.values()) + 2*len(long_edges)
    return dict(s=s,word=word,variables=len(order),clauses=len(f.clauses),
                max_variables_per_column=max(counts.values()),long_edges=len(long_edges),
                max_original_later_frontier=peak)


def probabilities():
    # Enumerate every trace and the one oracle bit on which vk depends.
    masses = {"A0":Fraction(21,2200),"A1":Fraction(21,2200),
              "C0":Fraction(1,11),"C1":Fraction(1,11),"D":Fraction(879,1100)}
    traces = {}
    for label,prior in masses.items():
        for x in (0,1):
            if label[0]=="C" and label[1]!=str(x):
                continue
            traces[label,x] = prior/2
    vk = sum(traces.values())
    post = {ev:p/vk for ev,p in traces.items()}
    inc_x = sum(p for (t,x),p in post.items() if t[0]=="C")
    inc_e = sum(p for (t,x),p in post.items() if t in ("A0","C0"))
    inc_f = sum(p for (t,x),p in post.items() if t=="A0")
    joint = sum(p for (t,x),p in post.items() if t=="A"+str(x))
    assert (vk,inc_x,inc_e,inc_f,joint)==(Fraction(10,11),Fraction(1,10),
            Fraction(121,2000),Fraction(21,2000),Fraction(21,2000))
    assert joint > inc_x**2
    cached_second = inc_f/(inc_f+inc_x)
    assert cached_second==Fraction(21,221)
    # Surrogate bijection and fallback law, by enumerating complete trial tapes.
    counts=Counter()
    accepted={0,3,5}
    for a,b in itertools.product(range(8),repeat=2):
        w = a if a in accepted else (b if b in accepted else 0)
        counts[w]+=1
    tv=sum(abs(Fraction(counts[i],64)-Fraction(1,3)) for i in accepted)/2
    assert tv==Fraction(25,64)*Fraction(2,3)
    return dict(vk=str(vk),incidences=[str(x) for x in (inc_x,inc_e,inc_f)],
                old_false_product=str(inc_x**2),joint=str(joint),cached_second=str(cached_second),
                dyadic_two_trial=dict(counts=sorted(counts.items()),TV=str(tv)))


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=("geometry","draws15","draws16"))
    mode=parser.parse_args().mode
    data = {"mode":mode,"python":platform.python_version(),"argv":sys.argv}
    if mode=="geometry":
        data.update(geometry=[structure(s) for s in (15,16,31)],probability=probabilities())
    else:
        data["samples"] = draws(int(mode[5:]))
    print(json.dumps(data,sort_keys=True,indent=2))
