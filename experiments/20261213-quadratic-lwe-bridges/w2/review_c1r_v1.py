"""Independent C1R v1 checks. Only in an authorized bounded reservation."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys

from check_f2q_s_v1 import dense_source, scripted
from c1_law_v1 import Model
from c1_replay_v1 import _decode, sample, widths

ROOT = Path(__file__).resolve().parent
BASE = "4b5cb79bf83783255d84557a24dc89490fa559d1"
SEEDS = (121361,121362)


def independent_labels(m):
    # A,B,X,Y class indices. The implementation uses string-valued kinds.
    ak,a = m.a*m.k,m.a
    table = []
    for family,size,sign in ((0,ak,1),(0,ak,-1),(1,a,1),(2,a,1),
                             (1,a,-1),(2,a,-1),(3,1,-1)):
        table.extend((family,j,sign) for j in range(size))
    assert len(table) == m.p
    return table


def direct(m, word, table):
    """Apply gates backwards to a symbolic affine input, literal clock rotation."""
    A, B, X, center = [0]*(m.k*m.a), [0]*m.a, [0]*m.a, 0
    clock = [0]*m.p
    assert len(word) % m.p == 0
    for i,c in reversed(word):
        clock = clock[-1:] + clock[:-1]
        clock[0] += i
        clock[1] -= i+1
        family,j,sign = table[i]
        value = sign*c
        if family == 0:
            A[j] += value
        elif family == 1:
            B[j] += value
            center += X[j]*value
        elif family == 2:
            X[j] += value
        else:
            center += value
    assert all(x % m.p == 0 for x in clock)
    return all(x % m.q == 0 for x in A+B+X), center % m.q


def tags(m,r,J,pot):
    assert len(pot) == r*m.p
    out = []
    for t in range((r-1)*m.p):
        old = 0 if t < m.p else pot[t-m.p]
        out.append((pot[t]-old)%m.p)
    for j in range(m.p):
        out.append((J+r*j-sum(out[j::m.p]))%m.p)
    return out


def dense(m, ids, raw, table):
    groups = defaultdict(list)
    for t,i in enumerate(ids):
        groups[table[i][:2]].append(t)
    if (3,0) not in groups:
        return tuple((i,0) for i in ids)
    out = list(raw)
    for key, positions in groups.items():
        first = positions[0]
        if key == (3,0):
            out[first] = 0
        else:
            rest = sum(table[ids[t]][2]*out[t] for t in positions[1:])
            out[first] = (-table[ids[first]][2]*rest) % m.q
    linear, center = direct(m,tuple(zip(ids,out)),table)
    assert linear
    out[groups[3,0][0]] = center
    return tuple(zip(ids,out))


def fields(m,r):
    L = m.p*r
    size = 0
    while (1 << size) < L+1:
        size += 1
    return m.k + (m.p-1).bit_length() + size + 8


def explicit_cursors(m, r, J, pot, c):
    b = fields(m,r)
    reads = []
    def cursor():
        reads.append(0)
        ix = len(reads)-1
        def take(w):
            pos = reads[ix]
            reads[ix] += 1
            if pos == 0:
                assert w == b and 0 <= J < 1<<b
                return J
            if pos % 2:
                v = pot[(pos-1)//2]
                assert w == b and 0 <= v < 1<<b
                return v
            assert w == m.w
            return c[pos//2-1]
        return take
    word = tuple(_decode(m,r,cursor))
    assert 6 <= len(reads) <= 2*(3+(m.p*r+8*m.a-1)//(8*m.a))
    assert reads[::2] == [1+2*m.p*r] * (len(reads)//2)
    assert reads[1::2] == [1+2*m.p*(r-1)] * (len(reads)//2)
    return word, len(reads)//2


def fiber(q, r, J, active):
    # Include maximum ignored V fields. The displayed tag schedule is fixed.
    m = Model(1,1,q)
    assert len(active) == (r-1)*m.p
    pot = active + ((1<<fields(m,r))-1,) * m.p
    ids = tags(m,r,J,pot)
    table = independent_labels(m)
    valid = set()
    observed = Counter()
    for c in product(range(q),repeat=r*m.p):
        if direct(m,tuple(zip(ids,c)),table) == (True,0):
            valid.add(c)
        word,scans = explicit_cursors(m,r,J,pot,c)
        assert word == dense(m,ids,c,table)
        observed[tuple(c for _,c in word)] += 1
    assert set(observed) <= valid
    if m.p-1 in ids:
        assert set(observed) == valid and len(set(observed.values())) == 1
    else:
        assert len(observed) == 1 and (0,)*(r*m.p) in observed and len(valid)>1
    return dict(q=q,r=r,J=J,ids=ids,raw=q**len(ids),lawful=len(valid),
                support=len(observed),multiplicity=next(iter(observed.values())),scans=scans)


def scripted_batches():
    checks = []
    fixtures = ((9,2,"full"),(9,3,"full"),(2,33,"only_Y"),
                (2,33,"no_Y"),(2,33,"mixed"),(1,7,"only_Y"))
    for k,r,kind in fixtures:
        m = Model.at(k)
        p = m.p
        table = independent_labels(m)
        if kind == "full":
            pot = tuple((1+t//p)*(t%p) for t in range(p*r))
        elif kind == "only_Y":
            pot = tuple((1+t//p)*(p-1) % p for t in range(p*r))
        elif kind == "no_Y":
            pot = (0,)*(p*r)
        else:
            pot = tuple((t*t+7*t+3)%p for t in range(p*r))
        ids = tags(m,r,0,pot)
        raw = tuple((11*t*t+19*t+7)%m.q for t in range(p*r))
        if kind == "full":
            assert ids == list(range(p))*r
        elif kind == "only_Y":
            assert set(ids) == {p-1}
        elif kind == "no_Y":
            assert set(ids) == {0}
        expected = dense(m,ids,raw,table)
        got,scans = explicit_cursors(m,r,0,pot,raw)
        assert got == expected and direct(m,got,table) == (True,0)
        if k == 9:
            assert scans > 3
        checks.append(dict(k=k,p=p,r=r,kind=kind,scans=scans,tags=len(set(ids)),
                           changed=sum(c != old for (_,c),old in zip(got,raw))))
    return checks


def decode_fair(m,r,stream):
    b = fields(m,r)
    J = int(stream[:b],2)
    pos = b
    pot,c = [],[]
    for _ in range(m.p*r):
        pot.append(int(stream[pos:pos+b],2))
        pos += b
        c.append(int(stream[pos:pos+m.w],2))
        pos += m.w
    assert pos == len(stream)
    table = independent_labels(m)
    ids = tags(m,r,J,pot)
    word = dense(m,ids,c,table)
    assert direct(m,word,table) == (True,0)
    return word, sum(x!=v for (i,x),v in zip(word,c))


def production(k,seed,turns):
    m = Model.at(k)
    if turns is None:
        L = (m.p*(m.p-1).bit_length())**2
    else:
        L = m.p*turns
    r = L//m.p
    size = fields(m,r)*(1+L) + m.w*L
    expansion,nsteps = dense_source(k,scripted(seed),size)
    expected, changed = decode_fair(m,r,expansion)
    spent = Counter()
    generator = scripted(seed)
    def take(w):
        spent[w] += 1
        return generator(w)
    word = tuple(sample(k,take,length=None if turns is None else L))
    assert word == expected
    w,_,nrows,_,ell = widths(k)
    assert spent == Counter({w:nrows*k,ell:1})
    table = independent_labels(m)
    assert direct(m,word,table) == (True,0)
    y_count = sum(i==m.p-1 for i,c in word)
    if not y_count:
        assert all(c==0 for i,c in word)
    return dict(k=k,seed=seed,L=L,r=r,p=m.p,default=turns is None,steps=nsteps,
                y_count=y_count,changes=changed,nonzero_A=sum(0<=i<2*m.a*k and c!=0 for i,c in word),
                digest=sha256(repr(word).encode()).hexdigest())


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise ValueError("use python3 -B review_c1r_v1.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent != ROOT or dest.suffix != ".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    files = ("review_c1r_v1.py","check_f2q_s_v1.py","stream_f2q_s_v1.py","stream_f2q_v1.py",
             "../coordinator/c1_replay_v1.py","../w1/c1_law_v1.py","../w1/freeze-law-01.md",
             "../coordinator/C1R-statement-v1.md","../coordinator/C1R-proof-v1.md",
             "../coordinator/batch-v1.md","../coordinator/C1-core-v1.md")
    turns = [fiber(q,1,J,()) for q,J in product((2,4),range(7))]
    turns += [fiber(2,2,0,active) for active in (tuple(range(7)),(0,)*7,
                                               (0,0,0,1,0,0,0),(0,1,1,0,0,0,0))]
    cases = [production(1,s,None) for s in ("zero","max",*SEEDS)]
    cases.extend(production(2,s,33) for s in SEEDS)
    cases.extend(production(9,s,r) for s,r in zip(SEEDS,(2,4)))
    # If both precommitted k=9 seeds omit Y, find a positive case under an
    # explicitly finite search. These are control-flow tests, not estimates.
    for seed in range(121363,121367):
        if any(c["k"] == 9 and c["nonzero_A"] for c in cases):
            break
        cases.append(production(9,seed,4))
    assert any(c["k"] == 9 and c["nonzero_A"] for c in cases)
    report = dict(base=BASE, python=sys.version, seeds=SEEDS,
                  command="python3 -B review_c1r_v1.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
                  fibers=turns, scripted=scripted_batches(), cases=cases)
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name, sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
