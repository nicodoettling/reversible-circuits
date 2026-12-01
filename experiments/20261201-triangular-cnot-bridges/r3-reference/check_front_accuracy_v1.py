"""Exact finite tests for the front potential, deficient-fiber bound and doubling."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import sys

from check_dense_v1 import skeleton, target_rows

ROLE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROLE.parent / "r1-star"))
sys.path.insert(0, str(ROLE.parent / "r2-triangular"))
import accuracy_independent_v1 as independent
import front_v1 as front
from triangular_dense_v1 import Layout, certified_layout, identity


def lower_solution(system):
    """Solve a small augmented full-rank system with exact rational arithmetic."""
    a = [[Fraction(x) for x in row] for row in system]
    count = len(a)
    for col in range(count):
        pivot = next(r for r in range(col, count) if a[r][col])
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(count):
            if r != col and a[r][col]:
                factor = a[r][col]
                a[r] = [v - factor*w for v,w in zip(a[r],a[col])]
    return [row[-1] for row in a]


def detection(n, i):
    k, q = n-1, i+2
    dim = n-q
    count = (1 << dim) - 1
    def step(v, gate):
        j = gate - q
        if j >= 0:
            return v ^ (((v >> (j+1)) & 1) << j)
        return v
    def pot(v):
        distance = (v & -v).bit_length() - 1
        neighbor = (v >> (distance+1)) & 1
        return 3*distance+neighbor
    system = []
    drift_cases = 0
    for v in range(1, count+1):
        if not v & 1:
            delta = sum(pot(step(v,g))-pot(v) for g in range(k))
            assert delta <= -1
            r = (v & -v).bit_length() - 1
            b,a = (v >> (r+1)) & 1,(v >> (r+2)) & 1
            assert delta == -2+b+a-a*b
            drift_cases += 1
        row = [0] * (count+1)
        row[v-1] = k*k
        row[-1] = 2*k*k
        for a,b in product(range(k),repeat=2):
            if v & 1 and (a,b) in ((i,i+1),(i+1,i)):
                continue
            end = step(step(v,a),b)
            row[end-1] -= 1
        system.append(row)
    expected = lower_solution(system)
    for row in system:
        assert sum(c*x for c,x in zip(row,expected)) == row[-1]
    assert all(0 < x <= 20*k*k for x in expected)
    return {"n":n,"row":i,"states":count,"drift_cases":drift_cases,
            "max_expected_letters":str(max(expected)),"proved_upper":20*k*k}


def deficient_pointwise():
    n,k=4,3
    layout = Layout((1,1), ((1,0),(1,0)))
    weights = defaultdict(Counter)
    deficits = {}
    factors = [Counter() for _ in range(4)]
    for w in product(range(k), repeat=layout.length):
        shape = skeleton(w,n,layout)
        dim = (int(len(shape[0])==1), int(len(shape[1])==1),
               2-int(len(shape[2])==2), 1-int(len(shape[3])==2))
        d = sum(dim)
        if shape in deficits:
            assert deficits[shape] == d
        deficits[shape] = d
        weights[shape][target_rows(n,w)] += 1
        for counter, deficit in zip(factors,dim):
            counter[deficit] += 1
    total=3**layout.length
    moment=Fraction()
    pairs=0
    for shape,counts in weights.items():
        size=sum(counts.values())
        d=deficits[shape]
        for x in counts.values():
            assert 32*x <= size*(1<<d)
            pairs += 1
        moment += Fraction(size*(1<<d),total)
    independent_product=Fraction(1)
    for counts in factors:
        independent_product *= Fraction(sum((1<<v)*c for v,c in counts.items()),total)
    assert moment==independent_product
    return {"n":n,"sources":total,"shapes":len(weights),"positive_endpoint_fibers":pairs,
            "E_two_to_D":str(moment),"independent_product":str(independent_product)}


def bernoulli_walk(layout, bad_words, good_word):
    theta = Fraction(1,5)
    horizon=5
    hit=Fraction()
    for signs in product((0,1),repeat=horizon):
        z=0
        stopped_at=None
        for idx,sign in enumerate(signs):
            z += 1 if sign else -1
            if z == 1:
                stopped_at=idx
                break
        probability=theta**sum(signs)*(1-theta)**(horizon-sum(signs))
        tape=[]
        labels=[]
        for idx,sign in enumerate(signs):
            tape.append((3,sign))
            if sign:
                bad=bad_words[(3*idx+sum(signs))%len(bad_words)]
                labels.append((idx,bad))
                tape.extend((2,v) for v in bad)
        draws=iter(tape)
        def randbelow(a):
            wanted,value=next(draws)
            assert wanted==a
            return value
        result=independent.doubled_bad_block(3,layout,horizon,1,randbelow)
        if stopped_at is None:
            assert result is None
        else:
            assert result==dict(labels)[stopped_at]
            hit+=probability
    assert hit==Fraction(757,3125)
    # Force neutral race tickets until their separate global retry cap.
    tape=iter([(3,1)]+[(2,v) for v in good_word]+[(3,1)]+[(2,v) for v in good_word])
    def neutral(a):
        want,v=next(tape)
        assert want==a
        return v
    try:
        independent.doubled_bad_block(3,layout,1,2,neutral)
    except independent.SimulationCap:
        pass
    else:
        raise AssertionError("exhausted neutral tickets escaped the cap")
    try:
        independent.uniform_index(3,4,lambda width:3)
    except independent.SimulationCap:
        pass
    else:
        raise AssertionError("exhausted integer rank blocks escaped the cap")
    return {"horizon":horizon,"sign_paths":32,"true_hit":"1/4","truncated_hit":str(hit),
            "lost_mass":str(Fraction(1,4)-hit)}


def check_two_blocks():
    n=3
    layout=Layout((1,),((3,0),))
    m=layout.length
    flags={}
    for w in product(range(2),repeat=m):
        is_bad=all(w[i]==w[i+1] for i in (1,3,5))
        assert independent.bad_block(n,w,layout)==is_bad
        flags[w]=is_bad
    bad=[w for w in flags if flags[w]]
    assert len(bad)==16
    blank=(0,)*(2*m)
    good_mode=Counter()
    target=set()
    all_bad_target=set()
    multiple_good_sources=0
    good_representative=None
    for a,b in product(flags,repeat=2):
        w=a+b
        closed=target_rows(n,w)==identity(n)
        if closed:
            target.add(w)
        decoded=independent.first_good_repair(n,w,layout,2)
        if flags[a] and flags[b]:
            assert decoded is None
            if closed:
                all_bad_target.add(w)
        else:
            if not flags[a]:
                assert decoded[m:]==b
                if not flags[b]:
                    multiple_good_sources+=1
            else:
                assert decoded[:m]==a
            good_mode[decoded]+=1
            if decoded!=blank:
                good_representative=w
    assert set(good_mode)==target-all_bad_target
    assert set(good_mode.values())=={4}
    # Each all-bad identity gets mass (2/128)^2/2=1/8192.
    assert Fraction(4,2*(2**14))==Fraction(1,2)*Fraction(2,128)**2
    assert good_representative is not None
    # In the actual engine, a full no-hit horizon rejects a trial, allowing
    # the next good-mode word to be repaired. The same draw suffix proves
    # an accidental global fallback cannot pass this assertion.
    p=1
    rounds=3*(p+4)
    walkers=2*rounds
    steps=4*(p+(walkers-1).bit_length()+5)
    tape=iter([(1,1)]+[(2,0)]*steps+[(1,0)]+[(1,v) for v in good_representative])
    def draw(width):
        want,v=next(tape)
        assert width==want
        return v
    got=independent._sample_layout(3,14,p,layout,draw)
    assert got==independent.first_good_repair(n,good_representative,layout,2)!=blank
    assert next(tape,None) is None
    walk=bernoulli_walk(layout,bad,next(w for w in flags if not flags[w]))
    return {"sources":2**14,"m":m,"bad_fraction":"1/8","true_bridges":len(target),
            "good_bridge_count":len(good_mode),"all_bad_bridge_count":len(all_bad_target),
            "two_good_sources":multiple_good_sources,"mass_per_ideal_trial":"1/8192",
            "literal_good_multiplicity":4,"ordinary_no_hit_steps_before_good_trial":steps,
            "walk":walk}


def production_front():
    cases=[]
    for n in range(3,8):
        p=3
        k=n-1
        layout=front.front_layout(n,p)
        expected=(k-1)*(k*(k+p+6)+40*k*k*(k+p+6))
        assert layout.length==expected
        smaller=min(certified_layout(n,1).length, front.front_layout(n,1).length)
        cases.append({"n":n,"F_p3":expected,"P1_plugin_length":(n*k//2-1)*smaller})
    n,p=3,3
    layout=front.front_layout(n,p)
    length=layout.length
    width=(n-2).bit_length()+(length-1).bit_length()+p+2
    word=[0]*length
    word[layout.singles[0]+1]=1
    raw=iter((g<<width)//(n-1) for g in word)
    def draw(bits):
        assert bits==width
        return next(raw)
    decoded=front.sample_front(n,length,p,draw)
    assert target_rows(n,decoded)==identity(n) and next(raw,None) is None
    fallback=front.sample_front(n,length,p,lambda _:0)
    assert fallback==(0,)*length
    return {"n3_p3_certified_length":length,"layout_values":cases}


def main():
    hashes={str(p.name):sha256(p.read_bytes()).hexdigest() for p in
            (ROLE.parent/"r1-star"/"accuracy_independent_v1.py",ROLE.parent/"r2-triangular"/"front_v1.py")}
    assert hashes=={"accuracy_independent_v1.py":"7487be5afda733478639a2bf54aa43fa7dae99ae8ae65618943219e3c6e0b3c3",
                    "front_v1.py":"0a893e331af6134b0d0458eacb389278e6c1dbefd8b56f8e8b2bd356460168ae"}
    print(json.dumps({"hashes":hashes,"python":platform.python_version(),"seeds":[],
                      "front_hitting":[detection(n,i) for n in range(3,8) for i in range(n-2)],
                      "deficiency":deficient_pointwise(),"two_blocks":check_two_blocks(),
                      "production":production_front()},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
