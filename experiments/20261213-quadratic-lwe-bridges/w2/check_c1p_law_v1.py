"""C1P-L sharp mass and actual-law controls. Run only under a campaign reservation."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/"coordinator"))
from c1_probe_v2 import Model, draw_view, noise_parameters
from check_f2q_v1 import cp1

BASE = "51c77ea3582bed82492ca6880cd51af0549ef99b"


def comp(n, mass):
    if n == 1:
        yield (mass,)
    else:
        for i in range(mass+1):
            for tail in comp(n-1,mass-i):
                yield (i,)+tail


def envelope(q, rho):
    # q=3 uses basis (1,omega) with omega^2=-1-omega. Others use (1,i).
    directions = {2: ((1,0),(-1,0)), 3: ((1,0),(0,1),(-1,-1)),
                  4: ((1,0),(0,1),(-1,0),(0,-1))}[q]
    grid = tuple(product(range(q),repeat=rho))
    H = len(grid)
    dots = [[sum(a*b for a,b in zip(u,v)) % q for v in grid] for u in grid]
    # mu and nu separately have three tickets. Scale each joint mass by N.
    N = 8*9*H*H
    thresholds = (0,N//(H*H),N//(4*H*H),N//(2*H),N//H)
    total = ties = errors = strict = sharp = 0
    for joint in comp(H*q,3):
        data = []
        for x in range(H):
            group = joint[q*x:q*x+q]
            y = group.index(max(group))
            v = sum(group)
            d = max(0,2*group[y]-v)
            data.append((group,y,v,d))
            ties += int(v>0 and d==0)
        for row in comp(H,3):
            for den in (1,4,8):
                mass = N//den
                assert mass % 9 == 0
                for theta in thresholds:
                    real = imag = overlap = 0
                    for b in range(H):
                        unit = row[b]*mass//9
                        for x,(group,y,v,d) in enumerate(data):
                            dot = dots[b][x]
                            r,i = directions[(dot-y)%q]
                            hit = min(theta,unit*group[dot])
                            margin = min(theta,unit*d)
                            twice = (2*r - (i if q==3 else 0))*margin
                            left = 2*hit-unit*v
                            assert 2*left <= twice
                            errors += int(unit*d>0 and dot != y)
                            strict += int(2*left < twice)
                            real += r*margin
                            imag += i*margin
                            overlap += hit
                    norm2 = real*real+imag*imag-(real*imag if q==3 else 0)
                    assert 2*(2*overlap-mass) <= 2*real-(imag if q==3 else 0)
                    assert norm2 <= H*theta*mass
                    sharp += int(0 < 2*overlap-mass and (2*overlap-mass)**2 == H*theta*mass)
                    total += 1
    assert total == comb(H+2,3)*comb(H*q+2,3)*15
    assert ties and errors and strict
    return dict(q=q,rho=rho,scale=N,caps=thresholds,records=total,
                nonempty_no_majorities=ties,wrong=errors,strict=strict,sharp=sharp)


def tiny_protocol(P, b, v, skip, repeat):
    # First tape supplied B=b reduced to the proper H, held modulo 2 per cell.
    # All choices of X,Y below go through the client tape v and charged reads.
    calls = []
    def query(addr):
        calls.append(addr)
        return (b>>addr)&1
    if P == 0:
        x = v
        if not x or (skip>>v)&1:
            return x,0,0
        addr = (x & -x).bit_length()-1
        val = query(addr)
        if repeat and val:
            assert query(addr)==val
        y = val
        for other in range(addr+1,3):
            if (x>>other)&1:
                y ^= query(other)
        return x,y,len(calls)
    if not v%2:
        return 0,0,0
    if (skip>>v)&1:
        return 1,0,0
    bit = query(0)
    if repeat and bit:
        assert query(0)==bit
    x = 1 if bit else 3
    return x,(bit if bit else query(1)),len(calls)


def mixed():
    # Header P=2 is bad, mapped to one marker. lambda and competitor header
    # law each have four tickets. P=1 target is correlated, with X depending on B.
    ideal = [Counter(),Counter(),Counter({(2,):64})]
    for P,H in enumerate((8,4)):
        for u,v in product(range(8),repeat=2):
            b = u%H
            x = v if P==0 else (0 if v%2==0 else (1 if b%2 else 3))
            ideal[P][P,b,x,(x&b).bit_count()%2] += 1
        assert max(ideal[P].values())*H == (8,32)[P]
    tests = tight = dropped = varied = positive = 0
    for skip,repeat in product((0,1,2,3,6,42,85,170,213,255),range(2)):
        actual = [Counter(),Counter(),Counter({(2,):64})]
        times = [Counter(),Counter(),Counter({0:64})]
        for P,H in enumerate((8,4)):
            for u,v in product(range(8),repeat=2):
                b = u%H
                x,y,T = tiny_protocol(P,b,v,skip,repeat)
                actual[P][P,b,x,y] += 1
                times[P][T] += 1
            if skip==0:
                assert actual[P]==ideal[P]
        for l,r in product(tuple(comp(3,4)),repeat=2):
            d = [sum(max(0,r[P]*freq-l[P]*ideal[P][z]) for z,freq in actual[P].items())
                 for P in range(3)]
            dg = sum(d[:2])
            delta = sum(d)
            A = 8*l[0]+32*l[1]  # 256 times (lambda0/8+lambda1/2)
            gamma = 64*l[2]
            for t in (0,1,2):
                K = 6**t
                S = sum(r[P]*freq for P in (0,1) for T,freq in times[P].items() if T<=t)
                assert max(0,S-2*dg)**2 <= S*K*A
                assert S+64*r[2] <= gamma+4*delta+K*A
                if t==0 and l==r and not skip:
                    assert S==A
                    tight += int(A>0)
                dropped += int(any(r[P] and not l[P] for P in (0,1)))
                varied += int(l!=r)
                positive += int(delta>0)
                tests += 1
    assert tests == 20*15*15*3 and tight and dropped and varied and positive
    return dict(scale=256,tests=tests,exact_zero_tight=tight,null_headers=dropped,
                varied_header_weights=varied,positive_tv=positive,thresholds=(0,1,2))


def edges():
    # Old pair-clipping shortcuts, with theta normalized to one.
    miss = F(1,2)
    shortcut = 2-1-(2-1)
    assert miss > shortcut
    pair = F(5,4)
    bias = 2/pair-1
    bracket = 2-pair
    assert bracket == F(3,4) > bias == F(3,5)
    assert min(2-pair,1)==bracket
    # Coefficient-one examples both when alpha=1 and alpha<1.
    checks = []
    for q in (2,3,4,6):
        H = q
        for row,cols,t in (([0],range(q),0),(range(q),range(q),1)):
            pairs = Counter((b,x,b*x%q) for b in row for x in cols)
            if t==0:
                assert all(y==0 for b,x,y in pairs)
            else:
                assert all(y==([b][0]*x)%q for b,x,y in pairs)
            alpha = F(H*max(pairs.values()),sum(pairs.values()))
            assert (q**t)*alpha==1
            checks.append(dict(q=q,alpha=str(alpha),t=t))
    assert all((u*v)%4==0 for u,v in product((0,2),repeat=2))
    assert all(((b&x).bit_count()%2) in (0,1) for b,x in product(range(32),repeat=2))
    return dict(clipped_miss=str(miss),overflow_subtraction=shortcut,old_bias=str(bias),
                correct_bracket=str(bracket),equalities=checks,shared_X_false_bound="1/16")


def noise():
    # All one-block witnesses at k=1. Build the triple law at each fixed A
    # by exact tensor products after verifying production draw_view call order.
    m = Model.at(1)
    assert m.q==16 and m.a==1 and noise_parameters(m)==(1,1)
    peaks = {}
    for A in range(m.q):
        count = Counter()
        for s,u,v in product(range(m.q),range(2),range(2)):
            tape = iter([(4,s),(1,u),(1,v)])
            def take(w):
                width,z = next(tape)
                assert w==width
                return z
            X,records = draw_view(m,(A,),1,take)
            assert next(tape,None) is None
            assert X==((A*s+u-v)%m.q,) and records==[((s,),(u-v,))]
            count[X[0]] += 1
        assert sum(count.values())==64 and max(count.values())<=32
        triples = [count[x]*count[y]*count[z] for x,y,z in product(range(16),repeat=3)]
        assert sum(triples)==64**3 and max(triples)==max(count.values())**3
        assert max(triples)**2*2**3 <= 64**6
        peaks[A] = str(F(max(triples),64**3))
    assert peaks[0]=="1/8" and peaks[1]=="1/4096"
    for h in range(513):
        center = comb(2*h,h)
        assert center*center*(h+1) <= 16**h
        assert comb(2*h+2,h+1)*(h+1) == center*2*(2*h+1)
        assert (2*h+1)**2*(h+2) <= (2*h+2)**2*(h+1)
    # Deliberately too small q merges errors, breaking the peak estimate.
    residues = Counter(sum(bits)%2 for bits in product(range(2),repeat=8))
    assert (max(residues.values())**2)*5 > 256**2
    for f in range(1,513):
        assert 2*f*f+1 <= 4**f <= 2**(4*f)
    return dict(k=1,q=m.q,all_single_witnesses=1024,conditional_triple_atoms=16**4,
                triples_by_A=peaks,h_range=[0,512],f_range=[1,512],
                undersized=dict(h=4,q=2,peak="1/2",predicted_squared_max="1/5"))


def main():
    if not __debug__ or len(sys.argv)!=2:
        raise ValueError("use python3 -B check_c1p_law_v1.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent!=ROOT or dest.suffix!=".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    files = ("check_c1p_law_v1.py","check_f2q_v1.py","stream_f2q_v1.py",
             "freeze-c1p-law-01.md","proof-c1p-law-01.md","review-c1p-01.md",
             "prior-sha256.txt","../w1/c1_law_v1.py","../w1/freeze-law-01.md",
             "../coordinator/c1_probe_v2.py","../coordinator/C1P-statement-v1.md",
             "../coordinator/C1P-statement-v2.md","../coordinator/C1P-proof-v2.1.md",
             "../coordinator/C1-core-v1.md")
    report = dict(base_when_authored=BASE,python=sys.version,seeds=[],deterministic=True,
                  command="python3 -B check_c1p_law_v1.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
                  margins=[envelope(*p) for p in ((2,2),(3,1),(4,1))],
                  headers=mixed(),examples=edges(),errors=noise(),regression=cp1())
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report,handle,sort_keys=True,indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name,sha256(dest.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
