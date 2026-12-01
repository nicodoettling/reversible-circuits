"""Small exhaustive literal comparison, including intentionally relaxed proposals."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, groupby, permutations, product
import argparse
import hashlib
import json
from pathlib import Path
import platform
import random
import subprocess
import sys

from sparse_v1 import RunProposal, short_length_cutoff, sparse_sample


def columns_from_points(wires, word):
    result = []
    for i in range(wires):
        point = 1 << i
        for site in reversed(word):
            point ^= ((point >> (site+1)) & 1) << site
        result.append(point)
    return tuple(result)


def identity(q, word):
    return columns_from_points(q+1,word) == tuple(1 << i for i in range(q+1))


def run_lists(word):
    used = sorted(set(word))
    return [[site for _,site in group] for _,group in
            groupby(enumerate(used), lambda pair: pair[1]-pair[0])]


def eligible(q, word, cutoff):
    counts = Counter(word)
    if any(n % 2 for n in counts.values()):
        return False
    for run in run_lists(word):
        local = [i for i in word if i in run]
        if len(local) <= cutoff and not identity(q, local):
            return False
    return True


def exact_case(q, length, cutoff):
    proposal = RunProposal(q, length, cutoff)
    words, good = set(), set()
    for word in product(range(q),repeat=length):
        if identity(q,word):
            good.add(word)
        if eligible(q,word,cutoff):
            words.add(word)
    assert good <= words
    decoded = {proposal.unrank(i) for i in range(proposal.total)}
    assert len(decoded) == proposal.total and decoded == words
    denominator = proposal.total
    accepted = sorted(good)
    positions = [[sum(w[pos] == site for w in accepted) for site in range(q)]
                 for pos in range(length)]
    repeat_counts = Counter(sum(a==b for a,b in zip(w,w[1:])) for w in accepted)
    midpoint_pair = Counter()
    for w in accepted:
        mid = columns_from_points(q+1, w[:length//2])
        entries = [(mid[col] >> row) & 1 for row in range(q+1)
                   for col in range(row+1, q+1)]
        midpoint_pair[str(entries[:3])] += 1
    return dict(q=q,L=length,cutoff=cutoff,all_literal_words=q**length,
                proposal=denominator,bridges=len(good),checked_ranks=denominator,
                acceptance=str(Fraction(len(good),denominator)) if denominator else None,
                positions=positions,repeats=repeat_counts,midpoint_first_entries=midpoint_pair)


def switching_fixture():
    # Keep one outside pair and vary all four other letter slots on run {1,2}.
    q, length = 96, 6
    outside = 8
    originals = [tuple(w[:2])+(outside,)+tuple(w[2:])+(outside,)
                 for w in set(permutations((1,1,2,2)))]
    eligible_sites = [i for i in range(0,q,2) if abs(i-outside)>1]
    result = set()
    for a,b in combinations(eligible_sites,2):
        for inner in set(permutations((a,a,b,b))):
            dest = inner[:2]+(outside,)+inner[2:]+(outside,)
            assert eligible(q,dest,2) and identity(q,dest)
            result.add(dest)
    assert len(originals) == 6 and all(eligible(q,w,2) for w in originals)
    assert any(not identity(q,w) for w in originals)
    assert len(result) == len(eligible_sites)*(len(eligible_sites)-1)//2*6
    return dict(q=q,L=length,relaxed_cutoff=2,originals=len(originals),
                valid_originals=sum(identity(q,w) for w in originals),
                outside_site=outside,zero_based_run=[1,2],eligible_sites=len(eligible_sites),
                distinct_modified_words_per_original=len(result))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,required=True)
    args = parser.parse_args()
    base = Path(__file__).parent
    cases = [(0,0,0),(0,2,0),(1,4,0),(2,5,4)]
    cases += [(q,length,t) for q in (2,3,4,5) for length in (4,6)
              for t in (0,2,4,6)]
    result = dict(argv=sys.argv,python=platform.python_version(),dependencies="stdlib",
                  source_commit=subprocess.check_output(
                      ["git","rev-parse","HEAD"],text=True).strip(),
                  hashes={p:hashlib.sha256((base/p).read_bytes()).hexdigest() for p in
                          ["sparse_v1.py","check_sparse_v1.py","sparse-v1.md"]},
                  exhaustive=[exact_case(*params) for params in cases],
                  switching=switching_fixture())
    samples = []
    for n,length in [(1,0),(2,8),(4,2),(65,4),(97,6)]:
        for seed in [11,23,97]:
            rng = random.Random(seed)
            for precision in [1,3,None]:
                w = sparse_sample(n,length,precision=precision,draw_bits=rng.getrandbits)
                assert len(w) == length and identity(n-1,w)
                samples.append(dict(n=n,L=length,precision=precision,seed=seed,word=w))
    for n,length in [(1,1),(3,3),(3,4)]:
        try:
            sparse_sample(n,length,precision=1)
        except ValueError:
            pass
        else:
            raise AssertionError("infeasible or unsupported input")
    assert sparse_sample(4,2,precision=1,draw_bits=lambda b: 2**b-1) == (0,0)
    result["samples"] = samples
    result["theorem_cutoffs"] = [dict(q=q,L=length,cutoff=short_length_cutoff(q,length))
                                  for q,length in [(64,4),(96,6)]]
    if args.output.exists():
        raise FileExistsError(args.output)
    temp = args.output.with_suffix(".json.tmp")
    temp.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    temp.replace(args.output)
    print("sparse exact finite checks passed")


if __name__ == "__main__":
    main()
