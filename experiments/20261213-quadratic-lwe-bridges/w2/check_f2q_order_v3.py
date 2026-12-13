"""F2Q-O literal enumeration and adaptive advice fixtures. Reserved runs only."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import random
import sys

from stream_f2q_order_v1 import _columns, sample
from check_f2q_v1 import cp1, from_rank

ROOT = Path(__file__).resolve().parent
BASE = "51c77ea3582bed82492ca6880cd51af0549ef99b"
SEEDS = (121391,121392)


def literal(word,d,q):
    # Independent rightmost-first direct affine image of zero and linear part.
    parity = 0
    z = [0]*d
    for letter in reversed(word):
        u,b = divmod(letter,2)
        parity ^= b
        z = [z[-1]]+z[:-1]
        if b:
            z = [-a%q for a in z]
        z[0] = (z[0]+u)%q
    return len(word)%d==0 and parity==0 and not any(z)


def collect(entries,L):
    slots = [None]*L
    indices = []
    for i,(u,b) in entries:
        assert 0<=i<L and slots[i] is None
        slots[i] = 2*u+b
        indices.append(i)
    assert all(v is not None for v in slots)
    return tuple(slots),indices


def psi(q,r,h):
    u = (h+r-1)//r
    z = F(2,q)**u
    return z + (1-z)*F(1,2**(r-1))


def adaptive(words,d,r,q):
    # d=2, r=3, q=4. The retained state after t=3 writes is empty.
    # The past chooses whichever of two complete columns to write using U.
    # A two-bit future coin chooses an orientation, a stop rule and a query.
    assert (d,r,q)==(2,3,4)
    base = set(words)
    N = 4*len(words)
    prototypes = ((0,0,0),(2,0,2))
    bounds = []
    for alter in (0,1):
        frequencies, paths = Counter(), Counter()
        traces = {f:set() for f in range(4)}
        for w in words:
            orientation = ((w[0]>>1)^(w[1]>>1))&1
            right = w[1-orientation::2]
            for f in range(4):
                stop = orientation==f%2 and right in prototypes[:1+(f>=2)]
                flag = str((f%2)^int(not stop))
                if stop:
                    extra = str(prototypes.index(right)) if f>=2 else ""
                    # At fixed f the reply specifies the order and replacement.
                    actual = prototypes[int(extra or "0")]
                    assert orientation==f%2 and actual==right
                else:
                    # Re-read the same orientation. Then ask for all remaining
                    # labels in a direction depending on that answer.
                    digits = right[::-1] if orientation else right
                    extra = str(orientation)*2+"".join(format(z,"03b") for z in digits)
                    actual = tuple(int(extra[i:i+3],2) for i in range(2,len(extra),3))
                    if int(extra[0]):
                        actual = actual[::-1]
                    assert actual==right
                trace = flag+extra
                traces[f].add(trace)
                out = list(w)
                out[1-orientation::2] = actual
                if alter and f==0 and stop:
                    out[1-orientation] ^= 2
                out = tuple(out)
                frequencies[out] += 1
                paths[len(trace), out in base] += 1
        delta = F(sum(max(0,c-(4 if z in base else 0)) for z,c in frequencies.items()),N)
        assert delta==F(sum(c for (length,good),c in paths.items() if not good),N)
        assert bool(delta)==bool(alter)
        # One and two-bit terminal strings across tapes exceed 2^2.
        assert len(set.union(*traces.values())-{v for V in traces.values() for v in V if len(v)>2})==6
        for f,records in traces.items():
            for a in records:
                assert not any(a[:j] in records for j in range(len(a)))
        for b in (0,1,2,11,12):
            S = F(sum(count for (t,c),count in paths.items() if t<=b),N)
            good = F(sum(count for (t,c),count in paths.items() if t<=b and c),N)
            cap = 2**b*psi(q,r,3)/2
            assert good<=cap+delta and S<=cap+2*delta
            if b==1:
                assert 0<good<=S<=cap+2*delta<1
            bounds.append(dict(delta=str(delta),b=b,S=str(S),correct=str(good),first_term=str(cap)))
    return dict(pairs=N,retained_bits=0,unpadded_across_tapes=6,checks=bounds)


def tiny(d,r,w):
    q = 1<<w
    L = d*r
    support = [word for word in product(range(2*q),repeat=L) if literal(word,d,q)]
    size = len(support)
    bits = L-1+w*d*(r-1)
    assert size==1<<bits
    predicted = [a*d+j for j in range(d) for a in range(r)]
    sampled = set()
    for rank in range(size):
        take,done = from_rank(rank,bits)
        word,indices = collect(_columns(d,w,r,take),L)
        done()
        assert indices==predicted
        sampled.add(word)
    assert sampled==set(support)
    report = dict(d=d,r=r,q=q,L=L,literal_words=(2*q)**L,returns=size,tapes=size)
    if (d,r,q)==(2,3,4):
        report["protocol"] = adaptive(support,d,r,q)
    shift = w+1
    packed = [sum(a<<(shift*i) for i,a in enumerate(word)) for word in support]
    columns = [tuple(range(j,L,d)) for j in range(d)]
    covered = Counter()
    sharp = count = fixed = zero = last = 0
    halves = {}
    example = None
    for slots in range(1,(1<<L)-1):
        I = [i for i in range(L) if (slots>>i)&1]
        J = [i for i in range(L) if not (slots>>i)&1]
        t,h = len(I),min(len(I),len(J))
        all_I = [col for col in columns if all(i in I for i in col)]
        g = sum(all(i in J for i in col) for col in columns)
        f = len(all_I)
        m = d-f-g
        covered[str((m>0,f>0,g>0))] += 1
        I_mask = sum((2*q-1)<<(shift*i) for i in I)
        # Cross count by both projections of direct literal returns.
        left = Counter(z&I_mask for z in packed)
        right = Counter(z&~I_mask for z in packed)
        successes = Counter()
        for z in packed:
            successes[z&~I_mask] += left[z&I_mask]
        # Independent sign-mask formula for every v with positive N_v.
        # All others have zero successes by the existence condition.
        weight = 0
        events = Counter()
        for digits in product(range(2),repeat=len(J)):
            if sum(digits)%2:
                continue
            mask = sum(z<<i for i,z in zip(J,digits,strict=True))
            constant = tuple(len({((1<<i)-1 & mask).bit_count()%2 for i in col})==1 for col in all_I)
            events[constant] += 1
            moving = f-sum(constant)
            weight += q**(d*(r-1)-m-moving)*2**moving
        if g and f:
            for c in range(f):
                assert sum(n for ev,n in events.items() if ev[c])*2**(r-1)==2**(len(J)-1)
        if (d,r,q)==(3,2,4) and I==[0,1,3,4]:
            assert events==Counter({(True,True):1,(False,False):1})
            example = dict(constant="1/2",joint="1/2",product_of_marginals="1/4")
        for v,N in right.items():
            assert N%q**(t-m-f)==0
            assert successes[v]==(N//q**(t-m-f))*weight
        bound = psi(q,r,h)/2
        maximum = F(max(successes.values()),size)
        assert maximum<=bound
        if g==1:
            assert m+f==d-1
            assert maximum<=psi(q,r,(d-1)*r)/2
            last += 1
        if d==2 and I==list(columns[0]):
            assert F(successes[0],size)==bound
        sharp += int(maximum==bound)
        count += 1
        fixed += len(right)
        zero += (2*q)**len(J)-len(right)
        if t==L//2:
            halves[str(maximum)] = halves.get(str(maximum),0)+1
    assert count==(1<<L)-2
    report.update(subsets=count,positive_replacements=fixed,zero_replacements=zero,
                  categories=dict(covered),one_untouched=last,sharp_subsets=sharp,midpoint_maxima=halves)
    if example is not None:
        report["correlated_masks"] = example
    return report


def production():
    data = []
    for k,r in ((2,0),(2,1),(2,2),(2,3),(2,144),(3,2),(3,1296),(5,3)):
        d,w = k**4,(4*k-1).bit_length()
        L = d*r
        lengths = []
        for seed in (*SEEDS,None,-1):
            logical = 0
            rng = random.Random(seed if seed is not None else 0)
            def take(width):
                nonlocal logical
                logical += width
                if seed is None:
                    return 0
                if seed==-1:
                    return (1<<width)-1
                return rng.getrandbits(width)
            length = None if L==(d*w)**2 else L
            word,indices = collect(sample(k,take,length=length),L)
            assert indices==[a*d+j for j in range(d) for a in range(r)]
            assert logical==(L-1+(r-1)*d*w if r else 0)
            # Direct rightmost multiplication using a circular offset. Building
            # all d coordinates anew for each letter is unnecessary.
            q = 1<<w
            z,sign,head = [0]*d,1,0
            for letter in reversed(word):
                u,b = divmod(letter,2)
                sign *= 1-2*b
                head = (head-1)%d
                z[head] = (z[head]+sign*u)%q
            assert sign==1 and head==0 and not any(z)
            if L<=3000:
                assert literal(word,d,q)
            lengths.append(logical)
        data.append(dict(k=k,r=r,L=L,bits=lengths,quadratic=L==(d*w)**2))
    rejected = 0
    for L in (-1,1,2,15,17,31):
        try:
            sample(2,lambda w:0,length=L)
        except ValueError:
            rejected += 1
    assert rejected==6
    return dict(cases=data,rejected=rejected)


def main():
    if not __debug__ or len(sys.argv)!=2:
        raise ValueError("use python3 -B check_f2q_order_v3.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent!=ROOT or dest.suffix!=".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    files = ("check_f2q_order_v3.py","stream_f2q_order_v1.py","check_f2q_v1.py","stream_f2q_v1.py",
             "freeze-f2q-order-01.md","proof-f2q-order-01.md","order-parity-01.md",
             "freeze-f2q-01.md","../coordinator/C1-order-statement-v1.md")
    grid = ((1,2,2),(1,5,2),(2,2,2),(2,2,3),(2,3,2),(3,2,2))
    report = dict(base_when_authored=BASE,python=sys.version,seeds=SEEDS,
                  command="python3 -B check_f2q_order_v3.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
                  tiny=[tiny(*p) for p in grid],production=production(),regression=cp1())
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report,handle,sort_keys=True,indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name,sha256(dest.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
