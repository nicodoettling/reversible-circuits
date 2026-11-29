"""Finite regressions for mixed J, cross-axis rank and exact induced domain."""
import json
import platform
import sys
import cosets_v1 as c


def run():
    cases = []
    for s in (15,16,31,47):
        word = c.singer_relation()
        p = (1<<s,1,1,1,1,1)
        projection = tuple(a for a in word if c.literal.SYMBOLS[a][0]==0)
        assert len(word)==176 and all(a in c.NO_SHIFT for a in word)
        assert c.apply_point(s,word,p)==p
        assert c.apply_point(s,projection,p)==(p[0]^2,*p[1:])
        for r in sorted({1,min(4,s-1),s-1}):
            prefix = c.crossing_prefix(r)
            changed = [c.apply_point(s,prefix,p)[0] for p in c.crossing_probes(s,r)]
            observed = c.difference_rank(v^changed[0] for v in changed[1:])
            assert observed==r and len(prefix)==62*r
            cases.append(dict(s=s,r=r,observed=observed,word_length=len(prefix)))
    # Test the full matrix/coset/edge code on a faithful, bounded (I-only) slice.
    s = 15
    a = c.literal.ID[0,0,1,"I"]
    b = c.literal.ID[0,1,0,"I"]
    reps = c.subgroup_words(s,(a,))
    centers = [c.point_signature(s,w) for w in ((),(b,),(b,a,b),(a,b))]
    root, graph = c.induced_domain(s,centers,reps,(a,b))
    words = set()
    for rank in range(16):
        # Exactly all true two-letter slice returns of length 4 have 6 possibilities.
        w = c.sample_domain(root,graph,4,18*s,lambda n, rank=rank:rank)
        assert c.apply_point(s,w,(1,1,1,1,1,1))==(1,1,1,1,1,1)
        words.add(w)
    assert len(graph)==6 and len(words)==6
    return dict(python=platform.python_version(),k144_mixed_length=176,rank_checks=cases,
                faithful_slice={"vertices":len(graph),"four_step_words":len(words),"syms":[a,b]})

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
