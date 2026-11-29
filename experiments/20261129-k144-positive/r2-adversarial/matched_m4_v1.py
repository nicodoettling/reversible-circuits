"""Matched K144 exact finite attack counts using the imported s=15 pair certificate.

The role-level output is immutable; pass a unique output path to a reserved bounded run.
"""
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import platform
import sys
import time

sys.dont_write_bytecode = True
ROLE = Path(__file__).resolve().parent
sys.path.insert(0,str(ROLE))
import decisive_diagnostics_v1 as audit
cd, sampler = audit.cd, audit.sampler
PREV = (ROLE.parents[2]/"research-campaigns/k144-positive-20261129/intake"
        /"previous/experiment/r3-reference-and-redteam")
sys.path.insert(0,str(PREV))
import k144_short_reference as old

def free_empty(word):
    keep = {audit.encode_symbol(0,i,j,"I") for i,j in ((0,1),(1,2),(2,0))}
    stack = []
    for a in word:
        if a in keep:
            if stack and stack[-1] == a:
                stack.pop()
            else:
                stack.append(a)
    return not stack

def main(output):
    if output.exists():
        raise FileExistsError(output)
    clock=time.monotonic()
    assert tuple(old.LETTERS)==cd.SYMBOLS and sampler.length(15)==4
    buckets=defaultdict(list)
    for a in range(144):
        for b in range(144):
            buckets[old.positive_key((a,b))].append((a,b))
    probe=tuple((1+(1<<15)+(1<<30))*(1+2*k) for k in range(6))
    events=Counter()
    pos=[Counter() for _ in range(4)]
    original_prefix_motion={}
    fallback_events=None
    total=0
    for key,pairs in buckets.items():
        # Every ordered prefix in this bucket has the same endpoint, and the
        # suffix is the reversal of an ordered pair with the same endpoint.
        least=min(pairs)
        for a,b in pairs:
            moved=audit.reference(15,(a,b),probe)!=probe
            original_prefix_motion[(a,b)]=moved
            for d,c in pairs:
                word=(a,b,c,d)
                code=audit.rank_of(word)
                calls=0
                def tape(n):
                    nonlocal calls
                    calls+=1
                    if calls!=1 or n!=29:
                        raise AssertionError(("first-try rejection",word,n,calls))
                    return code
                assert sampler.sample(15,tape)==word and calls==1
                total+=1
                counts=Counter(word)
                some_window2=any(word[i]==word[(i+1)%4] for i in range(4))
                # Every erasure of an absent symbol or empty axis sends the
                # original word or the empty word to the identity. For present
                # symbols and axes require a direct universal cancellation.
                erasure_all=all(not cd.cancel(tuple(x for x in word if x!=t))
                                for t in counts)
                axes={cd.SYMBOLS[t][0] for t in counts}
                axes_all=all(not cd.cancel(tuple(x for x in word if cd.SYMBOLS[x][0]==h))
                             for h in axes)
                flags=dict(
                    all_literal_parities_even=all(v%2==0 for v in counts.values()),
                    free_projection_empty=free_empty(word),
                    every_single_symbol_erasure_certified=erasure_all,
                    every_single_axis_projection_certified=axes_all,
                    endpoint_sign_even=True,endpoint_fix_probe=True,
                    prefix_pair_moves_public_probe=moved,
                    prefix_00=(a==b==0),suffix_00=(c==d==0),
                    adjacent_first_two_equal=a==b,cyclic_some_doubled_neighbor=some_window2,
                    alternating_no_equal_neighbors=(not some_window2 and a==c and b==d),
                    even_padding_positions_both_doubled=(a==b and c==d),
                    cyclic_distance2_repeat=(a==c or b==d),
                    all_four_zero=word==(0,0,0,0),
                    canonical_inverse_suffix=(d,c)==least)
                for label,yes in flags.items():
                    events[label]+=int(yes)
                for i,letter in enumerate(word):
                    pos[i][letter]+=1
                if word==(0,0,0,0):
                    fallback_events=flags
    assert total==52740 and all(sum(c.values())==total for c in pos)
    assert all(c==pos[0] for c in pos)
    assert events["prefix_00"]==events["suffix_00"]==144
    assert events["all_four_zero"]==1
    assert events["canonical_inverse_suffix"]==144**2
    assert all(events[e]==total for e in ("every_single_symbol_erasure_certified",
               "every_single_axis_projection_certified","all_literal_parities_even"))
    fallback=[0,0,0,0]
    data=dict(s=15,security_parameter=270,m=4,python=platform.python_version(),
              dependencies="Python stdlib and frozen M1 sources", random_seeds=[],
              coins="deterministic direct accepted rank tapes; no stochastic estimation",
              reference="immutable prior s=15 semantic pair classes; no new separation search",
              pair_entries=144**2,endpoint_classes=len(buckets),total_true_words=total,
              first_trial_execution_returned_requested_word=total,wordspace=144**4,
              code_bits=29,rounds=2*270*144**2,probe=probe,probe_convention="rightmost first",
              event_counts_under_uniform_cover=dict(events),
              event_indicator_on_fallback=fallback_events,
              per_position_literal_cover_counts=[dict(sorted(c.items())) for c in pos],
              fallback_word=fallback,
              call_law="(1−tau) U + tau delta_fallback, tau=(1−52740/2^29)^11197440",
              event_gap_formula="tau*(indicator_on_fallback−cover_count/52740)",
              q2_collision_ideal="1/52740",
              q2_collision_actual="1/52740 + tau^2*(1−1/52740)",
              point_action_limit="prefix point probe may miss a nonidentity endpoint",
              elapsed_seconds=time.monotonic()-clock,argv=sys.argv)
    tmp=output.with_name("."+output.name+".tmp")
    tmp.write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    os.replace(tmp,output)
    print(json.dumps(dict(words=total,events=len(events),ok=True)))

if __name__=="__main__":
    main(Path(sys.argv[1]))
