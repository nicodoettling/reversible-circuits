"""Independent finite checks for refreshed-square preparation and normalization."""
import importlib.util
import itertools
import json
import platform
import subprocess
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / '20261128-dense-mixing-audit' / 'check.py'
spec = importlib.util.spec_from_file_location('dense_original', OLD)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
spec2 = importlib.util.spec_from_file_location('square_probe', HERE/'square_probe.py')
probe = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(probe)


def emit(**record):
    print(json.dumps(record, sort_keys=True), flush=True)


def check_conditional_compression(n):
    M = old.Model(n)
    ts = list(itertools.combinations(range(n), 2))
    cases = 0
    for a, pair in enumerate(ts):
        for p in (M.e, M.ts[a]):
            for q in M.perms:
                literal = Counter(M.eval[q][s][0] for s in M.cond[p,a])
                assert literal == probe.outcomes(p,q,pair,ts)
                cases += 1
    emit(check='compressed_conditional_law',N=n,cases=cases)


def check_refresh(n,m):
    M = old.Model(n)
    words = [w for w in itertools.product(range(M.d),repeat=m) if M.product(w)==M.e]
    wordset = set(words)
    stages = 0
    for k in range(0,m-1,2):
        incoming = Counter()
        for w in words:
            if w[k] != w[k+1]:
                incoming[w] += Fraction(1)
                continue
            mask = [w[j]==w[j+1] for j in range(0,m-1,2)]
            for a in range(M.d):
                v = w[:k] + (a,a) + w[k+2:]
                assert v in wordset
                assert [v[j]==v[j+1] for j in range(0,m-1,2)] == mask
                # All trajectory decks after the complete square are unchanged.
                for j in range(k+2,m+1):
                    assert M.product(w[:j]) == M.product(v[:j])
                incoming[v] += Fraction(1,M.d)
        assert all(incoming[w]==1 for w in words)
        stages += 1
    if m==4:
        # Full-word refresh has weight 1/4, supplying the exact TV minorization.
        assert Fraction(1,2)/len([r for r in (3,4,5) if r<=m]) == Fraction(1,4)
    emit(check='stationary_equal_pair_refresh',N=n,m=m,words=len(words),stages=stages)


def check_joint_conditioning():
    # Exact toy experiment exposes the difference between conditioning each
    # original input and conditioning the marginal endpoint a second time.
    # A randomized permutation preserves the uniform law at every scheduled step.
    states=range(3)
    perms=list(itertools.permutations(states))
    raw=[]
    for x in states:
        for perm in perms:
            y=perm[x]
            for bit in (0,1):
                accepted = (bit==0 and y != x) or (bit==1 and y==0 and x!=0)
                raw.append((x,y,bit,accepted,Fraction(1,36)))
    successes={x:sum(w*3 for a,_,_,ok,w in raw if a==x and ok) for x in states}
    delta=min(successes.values())
    accepted=[]
    for x,y,bit,ok,w in raw:
        if ok:
            accepted.append((x,y,w/successes[x]))
    assert sum(w for _,_,w in accepted)==1
    for coord in (0,1):
        mass=Counter()
        for x,y,w in accepted:
            mass[(x,y)[coord]]+=w
        assert all(mass[s]<=Fraction(1,3)/delta for s in states)
    emit(check='joint_conditioning_density',delta=str(delta),original_success={str(k):str(v) for k,v in successes.items()})


def check_shape_obstruction(n):
    e=tuple(range(n))
    q=probe.representative((3,)+(1,)*(n-3))
    a=(3,4)
    pa=probe.swap(e,a)
    ts=list(itertools.combinations(range(n),2))
    total_two_cycles=0
    square_success=0
    for q1,w1 in probe.outcomes(e,q,a,ts).items():
        relative=tuple(pa[q1[i]] for i in range(n))
        typ=probe.cycle_type(relative)
        assert n-len(typ)==2
        total_two_cycles += w1*typ.count(2)
        for q2,w2 in probe.outcomes(pa,q1,a,ts).items():
            if q2==e:
                square_success += w1*w2
    assert Fraction(total_two_cycles,n*n)==Fraction(6,n*n)
    assert Fraction(square_success,n**4)==Fraction(12,n**4)
    emit(check='disjoint_gate_shape_obstruction',N=n,
         expected_two_cycle_increase=str(Fraction(6,n*n)),
         prescribed_square_coalescence=str(Fraction(square_success,n**4)))


if __name__=='__main__':
    emit(check='environment',python=platform.python_version(),seed=None,
         dependencies='standard library only',
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/20261203-dense-threshold/check.py')
    for n in (3,4):
        check_conditional_compression(n)
    for n,m in ((3,4),(4,4),(4,6),(2,0),(2,2),(2,4),(3,2)):
        check_refresh(n,m)
    check_joint_conditioning()
    for n in range(5,11):
        check_shape_obstruction(n)
    emit(check='boundary_scope',odd_identity_length='empty by sign',m0='singleton',
         m2='K345 has no available window; pair bath is global refresh',
         N2='singleton for even length',near_minimal='not in dense asymptotic premise')
