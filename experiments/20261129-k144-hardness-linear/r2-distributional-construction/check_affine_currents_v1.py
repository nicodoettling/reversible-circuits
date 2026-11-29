"""Finite orbit, incidence and narrow-table checks. Deterministic."""
from collections import Counter
from itertools import permutations,product
import json
import platform
import carry_bank_v1 as bank
import cosets_v2 as c
import intertwining_v1 as it
import marked_transport_v1 as mark


def affine_group(k):
    n=1<<k
    group=[]
    for cols in permutations(range(1,n),k):
        if c.difference_rank(cols)!=k:
            continue
        for b in range(n):
            group.append(tuple(b^c.apply_matrix(cols,x) for x in range(n)))
    return group


def transformed(w,p):
    v=[None]*len(p)
    for a,b in enumerate(w):
        v[p[a]]=p[b]
    return tuple(v)


def orbits():
    results=[]
    for k in (2,3):
        n=1<<k
        group=affine_group(k)
        examples=tuple(permutations(range(n))) if k==2 else (tuple(x^1 for x in range(n)),
                         (1,0,*range(2,n)),tuple((x+1)%n for x in range(n)))
        sizes=[]
        for w in examples:
            if all(x==y for x,y in enumerate(w)):
                continue
            hist=Counter(transformed(w,p) for p in group)
            assert max(hist.values())*(n-1)<=len(group)
            sizes.append(len(hist))
        results.append(dict(k=k,frames=len(group),orbit_min=min(sizes),orbit_max=max(sizes)))
    return results


def comparator_probes():
    s,k=15,2
    n=1<<k
    samples=0
    for z in (0,1,3,6,15):
        word=bank.bank(k,z)
        for b in range(n):
            p=bank.point(s,k,b)
            for shift in (0,1,2):
                q=(p[0],p[1],p[2],p[3],p[4]+shift,p[5])
                assert it.single_point(s,k,z,q)==c.apply_point(s,word,q)
                samples+=1
    # Verify exact pinned formula for the sparse action against the empty word.
    p=bank.point(s,k,2)
    assert c.short.satisfiable(it.formula(s,k,4,(),p))
    assert not c.short.satisfiable(it.formula(s,k,2,(),p))
    word,states=it.profiled_banks(s,k,(5,9,12),4)
    assert word==bank.bank(k,5)+bank.bank(k,9)+bank.bank(k,12)+(0,)*4
    for i in range(0,len(word)+1,37):
        z,tail=states[i]
        expected=it.single_point(s,k,z,c.apply_point(s,tail,p))
        assert c.apply_point(s,word[:i],p)==expected
    return dict(native_cases=samples,pinned_formula_tests=2,word_len=len(word),
                prefix_checks=len(range(0,len(word)+1,37)))


def intersections():
    # Finite commuting C2 currents. The named marked times are erased.
    w=(1,0,1,0)
    v=(0,1,0,1)
    def states(a):
        ans=[0]
        for x in a:
            ans.append(ans[-1]^x)
        return ans
    u1,u2=states(w),states(v)
    rows,ends,names=mark.joint_current(((w,u1),(v,u2)),lambda a,b:a==b)
    graphs,ends,vertex=mark.canonical_joint(rows,ends,1)
    I=sum(x==y for x in u1 for y in u2)
    assert mark.intersection(graphs,ends)==I
    # Inverse-I weighting restores equal counts for all complete path pairs.
    complete=[a for a in product((0,1),repeat=4) if sum(a)%2==0]
    vals=Counter()
    for a,b in product(complete,repeat=2):
        ca,cb=states(a),states(b)
        multiplicity=sum(x==y for x in ca for y in cb)
        vals[multiplicity]+=1
    return dict(observed=I,rooted_word_pairs=len(complete)**2,hist=dict(sorted(vals.items())))


if __name__=='__main__':
    print(json.dumps(dict(python=platform.python_version(),orbits=orbits(),native=comparator_probes(),
                          intersection=intersections()),indent=2,sort_keys=True))
