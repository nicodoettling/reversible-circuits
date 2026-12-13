"""Independent C1P v2.1 finite regressions, in a coordinator reservation only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, comb
from pathlib import Path
import json
import random
import sys

from review_c1r_v1 import direct, independent_labels
from c1_law_v1 import Model, rank
from c1_probe_v2 import (assemble, capacity, client, layout, noise_parameters,
                         project, server, table, witnessed)

ROOT = Path(__file__).resolve().parent
BASE = "4b5cb79bf83783255d84557a24dc89490fa559d1"
SEEDS = (121381,121382)
I4 = ((1,0),(0,1),(-1,0),(0,-1))


def schedule_rank(m, labels, tags):
    chains = [[] for _ in range(m.a)]
    for i in tags:
        kind,j,_ = labels[i]
        if kind in (1,2):
            chains[j].append(kind)
    return sum(max(0,sum(row[j] != row[j-1] for j in range(len(row)))//2-1)
               for row in chains)


def caps(m,r):
    return m.a*max(1,(r-1)//16), 8*m.a*r


def finish(m,r,J,free):
    p = m.p
    assert len(free) == (r-1)*p
    return tuple(free) + tuple((J+r*j-sum(free[j::p]))%p for j in range(p))


def ranks():
    report = []
    for k in (1,2):
        m = Model.at(k)
        labels = independent_labels(m)
        for r in (2,3,7,16,17,33,65):
            ids = tuple(range(m.p))*r
            observed = set()
            count = 0
            for cut in range(m.p):
                w = ids[cut:]+ids[:cut]
                rho = schedule_rank(m,labels,w)
                assert rho == rank(m,w) == m.a*(2*r-1)
                assert rho != m.a*(r-1)
                low,high = caps(m,r)
                assert low <= rho <= high
                plan = layout(m,w)
                if cut:
                    assert plan.rho == rho and len(plan.free) == (2*r-1)*m.a*m.k
                    count += 1
                else:
                    assert plan is None
                observed.add(rho)
            report.append(dict(k=k,p=m.p,r=r,rho=observed.pop(),
                               rejected_v2_value=m.a*(r-1),accepted_shifts=count))
    # For p=1783 use every cyclic shift of the slot boundary near a
    # B/X transition, and one non-equal offset per row via individual
    # block rotations. Rho is a property of the whole cyclic projection.
    m = Model.at(9)
    p = m.p
    labels = independent_labels(m)
    text = tuple(range(p))*2
    for cut in (0,1,1458,1539,1620,1701,1782):
        ids = text[cut:]+text[:cut]
        assert schedule_rank(m,labels,ids) == m.a*3
        assert (layout(m,ids) is None) == (cut == 0)
    shuffled = tuple((i+offset)%p for offset in (0,1459,1540,1702) for i in range(p))
    plan = layout(m,shuffled)
    assert plan is not None
    diff = schedule_rank(m,labels,shuffled)
    assert plan.rho == diff
    r = 10
    x,b = 2*m.a*m.k+m.a, 2*m.a*m.k
    free = tuple(range(p)) + tuple((b,x)[i%2] for i in range((r-2)*p))
    dense = finish(m,r,0,free)
    dim = schedule_rank(m,labels,dense)
    low,high = caps(m,r)
    assert dim == rank(m,dense) and dim > high and layout(m,dense) is None
    assert set(dense) == set(range(p)) and sum(i < 2*m.a*m.k for i in dense) >= 2*m.a*m.k
    head,out,cells = force_server(m,dense,lambda w: 0)
    assert len(cells) == capacity(m,p*r) and not any(cells)
    assert head == (tuple(range(p))*r,(0,)*(m.a*m.k))
    second = client(m,head,forbidden,forbidden)
    word = assemble(m,head[0],out,second)
    assert all(c == 0 for i,c in word) and direct(m,word,labels) == (True,0)
    return dict(increasing=report,mixed_offset_rank=diff,
                high_example=dict(k=9,p=p,r=r,rho=dim,max_allowed=high,
                                  min_allowed=low,padded_D=len(cells),reads=0))


def forbidden(_):
    raise AssertionError("unexpected fallback access")


def force_server(m,ids,extra,statistical=False):
    r = len(ids)//m.p
    fields = [sum(ids[::m.p])%m.p, *ids[:-m.p]]
    assert finish(m,r,fields[0],fields[1:]) == tuple(ids)
    pos = 0
    def supply(w):
        nonlocal pos
        if pos < len(fields):
            value = fields[pos]
            pos += 1
            assert w == (m.p-1).bit_length() + m.k + len(ids).bit_length() + 8
            return value
        return extra(w)
    result = server(m,r,supply,statistical)
    assert pos == len(fields)
    return result


def digits(rank,width):
    pos = 0
    def take(w):
        nonlocal pos
        assert w == 1 and pos < width
        pos += 1
        return (rank >> (pos-1)) % 2

    def done():
        assert pos == width
    return take,done


def tiny_fibers():
    # q=2 is an algebra fixture independent of the production modulus.
    m = Model(1,1,2)
    labels = independent_labels(m)
    indices = ((1,2,3,4,5,6,0)*2)
    plan = layout(m,indices)
    assert plan.rho == 3
    valid = set()
    for c in product(range(2),repeat=14):
        w = tuple(zip(indices,c))
        if direct(m,w,labels) == (True,0):
            valid.add(w)
    assert len(valid) == 1024
    stats = []
    for statistical in (False,True):
        width = 4 if statistical else 10
        counts = Counter()
        addresses = set()
        for first_rank in range(64):
            tape,done = digits(first_rank,6)
            header,first,cells = force_server(m,indices,tape,statistical)
            done()
            assert header[0] == indices and len(cells) == capacity(m,14)
            for second_rank in range(1<<width):
                tape,done = digits(second_rank,width)
                addr = []
                def read(i):
                    addr.append(i)
                    return cells[i]
                second = client(m,header,read,tape,statistical)
                done()
                result = assemble(m,indices,first,second)
                assert result in valid
                A,B,X,Y = project(m,result)
                assert A == header[1] and sum(x*b for x,b in zip(X,B))%2 == Y
                counts[result] += 1
                assert len(addr) == (3 if statistical else 6)
                addresses.add(tuple(addr))
        assert set(counts) == valid and len(set(counts.values())) == 1
        stats.append(dict(statistical=statistical,tapes=sum(counts.values()),
                          outputs=len(counts),multiplicity=next(iter(counts.values())),
                          address_sequences=len(addresses)))
    return stats


def labels_hybrid():
    # Production k=1, rank 3. Exact event that all three active labels vanish.
    q = 16
    p0 = []
    for a in range(q):
        n = sum((a*s+u-v)%q == 0 for s,u,v in product(range(q),range(2),range(2)))
        p0.append(F(n,q*4))
    laws = [sum(x**i * F(1,q)**(3-i) for x in p0)/q for i in range(4)]
    assert laws[0] == F(1,q**3) and laws[3] > (sum(p0)/q)**3
    assert sum(laws[i+1]-laws[i] for i in range(3)) == laws[3]-laws[0] > 0
    return dict(same_A=list(map(str,laws)),fresh_A=str((sum(p0)/q)**3))


def general_schedules():
    rows = []
    found_tail = False
    for k,r,seed in ((2,12,SEEDS[0]),(2,15,SEEDS[1]),(3,16,SEEDS[0]),(3,32,SEEDS[1])):
        m = Model.at(k)
        rng = random.Random(seed)
        ids = finish(m,r,rng.randrange(m.p),
                     [rng.randrange(m.p) for _ in range(m.p*(r-1))])
        plan = layout(m,ids)
        assert plan is not None
        labels = independent_labels(m)
        assert schedule_rank(m,labels,ids) == plan.rho
        if plan.rho % m.a:
            found_tail = True
        for statistical in (True,False):
            head,first,cells = force_server(m,ids,rng.getrandbits,statistical)
            addr = []
            def read(i):
                addr.append(i)
                return cells[i]
            last = client(m,head,read,rng.getrandbits,statistical)
            word = assemble(m,ids,first,last)
            assert direct(m,word,labels) == (True,0)
            A,B,X,Y = project(m,word)
            assert A == head[1] and sum(a*b for a,b in zip(B,X))%m.q == Y
            lastA = {labels[i][1]:t for t,i in enumerate(ids) if labels[i][0] == 0}
            independent_A = [c for t,(i,c) in enumerate(word)
                             if labels[i][0]==0 and lastA[labels[i][1]] != t]
            assert A == tuple(independent_A[:m.a*m.k])
            c,d = divmod(plan.rho,m.a)
            h,b = noise_parameters(m)
            assert len(addr) == (plan.rho if statistical else c*(k+(m.a+b-1)//b)+d)
            assert min(addr)>=0 and max(addr)<len(cells) == capacity(m,len(ids))
            rows.append(dict(k=k,r=r,seed=seed,statistical=statistical,rho=plan.rho,
                             c=c,d=d,D=len(cells),reads=len(addr),scalar=Y))
    assert found_tail
    return rows


def multirow():
    # Independent a=3 surrogate. k, f, q, h, b obey the production arithmetic.
    # This exercises genuine two-entry addressing with a short block and tail.
    m = Model(1<<19,3,1<<80)
    h,b = noise_parameters(m)
    assert (h,b) == (400,2)
    k = m.k
    B = (3,5,7,11)
    A = (1,)*k + (2,)*k + (3,)*k
    width = k + (2*h+1)**2 + (2*h+1)
    D = width + m.a
    cells = table(m,A,B,D)
    assert len(cells) == D and all(x==34 for x in cells[:k])
    assert cells[width:] == (11,0,0)
    s = (17,) + (0,)*(k-1)
    cases = []
    for e in ((-400,-400,400),(0,1,-1),(400,400,-400),(13,-17,77)):
        X = tuple((17*(j+1)+v)%m.q for j,v in enumerate(e))+(113,)
        calls = 0
        high = []
        def read(i):
            nonlocal calls
            if calls < k:
                assert i == calls
            else:
                high.append(i)
            calls += 1
            return cells[i]
        y = witnessed(m,X,[(s,e)],read)
        expected = sum(u*v for u,v in zip(B,X))%m.q
        assert y == expected and calls == k+3
        assert high == [k+(e[0]+h)*(2*h+1)+e[1]+h,k+(2*h+1)**2+e[2]+h,width]
        cases.append(dict(error=e,reads=calls,address_suffix=high,scalar=y))
    return dict(k=k,a=m.a,h=h,b=b,D=D,cases=cases)


def mark_tail():
    tested = []
    for p,g in product((7,33),(4,5,8,16)):
        yes = (1-F(p-2,p)**p)**4
        assert yes > F(1,2)
        laws = [comb(g,i)*yes**i*(1-yes)**(g-i) for i in range(g+1)]
        assert sum(laws) == 1
        assert sum(mass/2**i for i,mass in enumerate(laws)) <= F(3,4)**g
        value = sum(mass for i,mass in enumerate(laws) if 4*i<g)
        assert value**4 <= (2*F(3,4)**4)**g
        tested.append(dict(p=p,g=g,tail_scaled_floor=int(value*10**9),
                           denominator_bits=value.denominator.bit_length()))
    return tested


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for suf in compositions(n-i,k-1):
                yield (i,*suf)


def scalar(q,b,x):
    return ((b & x).bit_count() % 2) if q == 2 else b*x%4


def clipping():
    # Product measures a,c with row and (x,y) distributions in thirds
    # and three choices of total mass. Scale all masses by D.
    D = 9*64*16*8
    stats = []
    for q,rho in ((2,2),(4,1)):
        H = q**rho
        tested = exact = excess = 0
        for c in compositions(3,H*q):
            cells = []
            for b,x in product(range(H),repeat=2):
                vec = c[x*q:(x+1)*q]
                sx = sum(vec)
                if not sx:
                    continue
                val = scalar(q,b,x)
                re = im = 0
                for y,count in enumerate(vec):
                    u,v = I4[((val-y)*(4//q))%4]
                    re += u*count
                    im += v*count
                cells.append((b,sx,sx-vec[val],6*re//sx,6*im//sx))
            for a in compositions(3,H):
                for weight in (1,8,64):
                    mu = D//weight
                    for hdr in (1,8):
                        u = D//(hdr*H*H)
                        e = d = re = im = 0
                        for b,sx,invalid,r,i in cells:
                            atom = a[b]*(mu//9)
                            mass = atom*sx
                            cut = min(mass,u)
                            re += cut*r
                            im += cut*i
                            e += mass-cut
                            d += atom*invalid
                        assert re >= 6*(mu-e-2*d)
                        assert re*re+im*im <= 36*H*u*mu
                        assert 3*mu <= 4*(e+2*d+H*u)
                        exact += (re*re+im*im == 36*H*u*mu)
                        excess += (0 < e < mu and d > 0)
                        tested += 1
        stats.append(dict(q=q,rho=rho,cases=tested,with_excess_and_error=excess,
                          exact_norm=exact))
    # Historical counterexample to subtracting marginal excess from
    # lost valid overlap and calling the result clipped mismatch.
    u = F(1,16)
    atom = 2*u
    overflow = atom-u
    lost = atom-min(atom/2,u)
    remaining_mismatch = min(atom,u)/2
    assert lost-overflow == 0 < remaining_mismatch
    return dict(grids=stats,old_rhs=str(lost-overflow),actual_left=str(remaining_mismatch))


def padding():
    # Two-cell private protocol. Include padding collisions, adaptive
    # termination, multiple header ranks and an exceptional header.
    total = 32*16
    ideal = {(2,):F(1,4)}
    for P,lambda_p in ((0,F(1,2)),(1,F(1,4))):
        H = 8 << P
        for b,x in product(range(H),repeat=2):
            ideal[P,b,x,scalar(2,b,x)] = lambda_p/(H*H)
    assert sum(ideal.values()) == 1
    reports = []
    for t in (0,1,2,3):
        records = defaultdict(list)
        counts = Counter()
        cheap = 0
        for s,c in product(range(32),range(16)):
            P = s//4 % 3
            H = 8 << P
            b = s%H
            cells = ((s//3)%2, s%2)
            hist = []
            if c % 5:
                a = int(c>=8)
                hist.append((a,cells[a]))
                if c % 3 != 1:
                    a = (a+cells[a])%2
                    hist.append((a,cells[a]))
                    if (c+cells[a]) % 4 == 2:
                        hist.append((a,cells[a]))
            steps = len(hist)
            x = (c+P+sum(a for a,r in hist))%H
            y = (sum(r for a,r in hist)+c)%2
            counts[(P,b,x,y) if P<2 else (2,)] += 1
            if steps <= t:
                cheap += 1
                hist.extend([(0,cells[0])]*(t-steps))
                records[P,tuple(hist)].append((s,c,steps,b,x,y))
        delta = 1-sum(min(ideal.get(z,0),F(n,total)) for z,n in counts.items())
        e = d = F(0)
        merges = repeated = 0
        for (P,hist),data in records.items():
            first = {s for s,c,*rest in data}
            second = {c for s,c,*rest in data}
            assert len(first)*len(second) == len(data)
            merges += len({a[2] for a in data})>1
            repeated += len({a for a,r in hist})<len(hist)
            if P == 2:
                continue
            H = 8 << P
            u = F(1,2 if P == 0 else 4)/(H*H)
            atoms = Counter((b,x) for _,_,_,b,x,y in data)
            e += sum(max(0,F(n,total)-u) for n in atoms.values())
            d += F(sum(scalar(2,b,x)!=y for _,_,_,b,x,y in data),total)
        assert e <= delta and d <= delta
        assert F(cheap,total) <= F(1,4)+5*delta+F(4,3)*F(4**t,8)
        reports.append(dict(t=t,records=len(records),merged_stop_times=merges,
                            repeated=repeated,delta=str(delta),e=str(e),d=str(d)))
    assert reports[-1]["repeated"] and reports[-1]["merged_stop_times"]
    return reports


def supplied():
    summaries = []
    for q,rho in ((2,2),(4,1)):
        H = q**rho
        servers = list(product(range(q),repeat=H)) if q==2 else [(0,)*H]
        # A constant answer or, at q=2, all four functions of the one response.
        choices = [(0,(y,)*q) for y in range(q)]
        if q == 2:
            choices += [(1,table) for table in product(range(q),repeat=q)]
        tested = 0
        for cells in servers:
            for rules in product(choices,repeat=H):
                diffs = [(rules[x][0],(scalar(q,b,x)-rules[x][1][cells[b]])%q)
                         for b,x in product(range(H),repeat=2)]
                err = sum(z != 0 for steps,z in diffs)
                for t in range(2 if q==2 else 1):
                    K = q**t
                    active = [z for steps,z in diffs if steps<=t]
                    P = len(active)
                    good = active.count(0)
                    assert P <= 4*err+K*H
                    for j in range(q):
                        phases = [I4[(j*z*(4//q))%4] for z in active]
                        r = sum(x for x,y in phases)
                        i = sum(y for x,y in phases)
                        order = q//gcd(q,j)
                        assert (r*r+i*i)*order**rho <= K*P*H*H
                    for threshold in (1,2):
                        residual = max(0,good*q-threshold*H*H)
                        assert residual**2*(2*threshold)**rho <= K*q*q*H**4
                    tested += 1
        summaries.append(dict(q=q,rho=rho,programs=len(servers)*len(choices)**H,tests=tested))
    zero = sum(b*x%4 == 0 for b,x in product(range(4),repeat=2))
    gram = sum(I4[2*b*2%4][0] for b in range(4))
    assert zero == 8 and gram == 4
    success = 0
    for v in product(range(4),repeat=4):
        b0,b1,x0,x1 = v
        packed = b0%2+2*(b1%2)
        low = (packed%2*x0+packed//2*x1)%2
        for guess in (0,1):
            success += (b0*x0+b1*x1)%4 == low+2*guess
    assert success == 256
    return dict(grids=summaries,zero_guess=str(F(zero,16)),gram_j2=gram,
                one_cell_low_bit=str(F(success,512)))


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise ValueError("use python3 -B review_c1p_v21.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent != ROOT or dest.suffix != ".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    files = ("review_c1p_v21.py","review_c1r_v1.py","check_f2q_s_v1.py",
             "stream_f2q_s_v1.py","stream_f2q_v1.py","../coordinator/c1_replay_v1.py",
             "../w1/c1_law_v1.py","../w1/freeze-law-01.md","../coordinator/c1_probe_v2.py",
             "../coordinator/C1P-statement-v1.md","../coordinator/C1P-statement-v2.md",
             "../coordinator/C1P-proof-v2.md","../coordinator/C1P-proof-v2.1.md",
             "../coordinator/probe-bounds-v2.md","../coordinator/batch-v1.md",
             "../coordinator/C1-core-v1.md")
    report = dict(base=BASE, python=sys.version, seeds=SEEDS,
                  command="python3 -B review_c1p_v21.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
                  ranks=ranks(), tiny=tiny_fibers(), hybrid=labels_hybrid(),
                  production=general_schedules(), multi=multirow(), marks=mark_tail(),
                  clipping=clipping(), adaptive=padding(), view=supplied())
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name, sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
