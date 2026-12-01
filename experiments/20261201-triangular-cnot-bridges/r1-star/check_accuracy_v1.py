"""Finite two-block literal, walker and strict-cap tests."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import random
import subprocess
import sys

from accuracy_independent_v1 import (SimulationCap, _sample_layout, bad_block,
    doubled_bad_block, first_good_repair, required_length, sample_precision_independent,
    uniform_index)
from triangular_dense_v1 import Layout


def literal_identity(n,word):
    for i in range(n):
        point = 1 << i
        for site in reversed(word):
            point ^= ((point>>(site+1))&1) << site
        if point != 1 << i:
            return False
    return True


def walk_hit(theta, steps):
    dist = {0: Fraction(1)}
    hit = Fraction(0)
    for _ in range(steps):
        nxt = Counter()
        for h,mass in dist.items():
            nxt[h-1] += (1-theta)*mass
            if h == 0:
                hit += theta*mass
            else:
                nxt[h+1] += theta*mass
        dist = nxt
    return hit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,required=True)
    arg = parser.parse_args()
    base = Path(__file__).parent
    layout = Layout((1,), ((3,0),))
    m = layout.length
    bad = {w for w in product(range(2),repeat=m) if bad_block(3,w,layout)}
    assert Fraction(len(bad),2**m) == Fraction(1,8)
    root = dict(argv=sys.argv,python=platform.python_version(),dependencies="stdlib",
                checked_commit=subprocess.check_output(
                    ["git","rev-parse","HEAD"],text=True).strip(),
                hashes={p:sha256((base/p).read_bytes()).hexdigest() for p in
                    ["accuracy-independent-v1.md","accuracy_independent_v1.py",
                     "check_accuracy_v1.py","../coordinator/triangular_dense_v1.py"]},
                m=m,bad_blocks=len(bad),all_blocks=2**m,whole_word_cases=[],walkers=[])
    for length in (14,16):
        good_outputs = Counter()
        bad_bridges = set()
        all_bridges = set()
        for word in product(range(2),repeat=length):
            smallbad = word[:m] in bad and word[m:2*m] in bad
            if literal_identity(3,word):
                all_bridges.add(word)
                if smallbad:
                    bad_bridges.add(word)
            decoded = first_good_repair(3,word,layout,2)
            assert (decoded is None) == smallbad
            if decoded is not None:
                good_outputs[decoded] += 1
        assert set(good_outputs) == all_bridges-bad_bridges
        assert set(good_outputs.values()) == {4}
        assert bad_bridges
        # The ideal doubled-walker mode has relative literal mass 2^2=4
        # at every all-bad word. Balance the two modes on every bridge.
        total_weights = good_outputs.copy()
        total_weights.update({w:4 for w in bad_bridges})
        assert set(total_weights) == all_bridges and set(total_weights.values()) == {4}
        root["whole_word_cases"].append(dict(
            length=length,literal_inputs=2**length,bridges=len(all_bridges),
            good_identity_words=len(good_outputs),bad_identity_words=len(bad_bridges),
            balanced_weight=4,tail=length-2*m))
    for b in [Fraction(0),Fraction(1,64),Fraction(1,8)]:
        odds = 2*b
        theta = odds/(1+odds)
        for j in [1,2,7,10]:
            hit = walk_hit(theta,j)
            revhit = walk_hit(1-theta,j)
            assert hit == odds*revhit
            assert 0 <= odds-hit <= odds*Fraction(4,5)**j
            root["walkers"].append(dict(b=str(b),horizon=j,hit_mass=str(hit),
                                        late_mass=str(odds-hit)))
    for bits in [(0,)*7,(1,)*7]:
        # Two immediate walker hits carrying the specified saved blocks.
        tape = iter((1,1)+bits+(1,)+bits)
        result = _sample_layout(3,14,1,layout,lambda width:next(tape))
        assert result == bits+bits and literal_identity(3,result)
        assert next(tape,None) is None
    assert doubled_bad_block(3,layout,3,2,lambda size:0) is None
    try:
        # Successive null tickets (a good block) consume the global race cap.
        ticket_tape = iter((1,0,0,1,0,1,0,1)*2)
        doubled_bad_block(3,layout,1,2,lambda size: next(ticket_tape))
    except SimulationCap:
        pass
    else:
        raise AssertionError("race failed to exhaust")
    try:
        uniform_index(3,5,lambda width:3)
    except SimulationCap:
        pass
    else:
        raise AssertionError("uniform cap failed to exhaust")
    length = required_length(3)
    samples = []
    for seed in [11,23,97]:
        word = sample_precision_independent(3,length,5,random.Random(seed).getrandbits)
        assert len(word) == length and literal_identity(3,word)
        samples.append(dict(seed=seed,length=length,word_hash=sha256(bytes(word)).hexdigest()))
    assert sample_precision_independent(3,length,1,lambda width:0) == (0,)*length
    root["public_api"] = samples
    if arg.output.exists():
        raise FileExistsError(arg.output)
    temp = arg.output.with_suffix(".json.tmp")
    temp.write_text(json.dumps(root,sort_keys=True,indent=2)+"\n")
    temp.replace(arg.output)
    print("precision-independent finite checks passed")


if __name__ == "__main__":
    main()
