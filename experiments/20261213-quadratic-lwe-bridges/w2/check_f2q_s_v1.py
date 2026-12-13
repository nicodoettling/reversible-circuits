"""F2Q-S controls for authorized bounded jobs only. Standard library."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import random
import sys

from stream_f2q_s_v1 import _emit, bits, new_seed, parameters, sample
from stream_f2q_v1 import Parameters
from c1_replay_v1 import Seed, ranked_error, widths

ROOT = Path(__file__).resolve().parent
BASE = "4b5cb79bf83783255d84557a24dc89490fa559d1"
SEEDS = (121341,121342)


def independent_widths(k):
    f = (k+1-1).bit_length()
    w, h, m = 4*f, f*f, 4*k
    x = 0
    while (1 << x) < 2*h+1:
        x += 1
    D = m*x+k
    return w, h, m, D, k*w+D


def error_counts(m,h):
    table = Counter()
    for tape in product(range(2),repeat=2*h*m):
        table[tuple(sum(tape[2*h*i:2*h*(i+1):2])-sum(tape[2*h*i+1:2*h*(i+1):2])
                    for i in range(m))] += 1
    return table


def rank_controls():
    tests = []
    for m,h,D in ((4,1,9),(2,3,8),(2,3,7)):
        counts = tuple(comb(2*h,j) for j in range(2*h+1))
        hist = error_counts(m,h)
        by_rank = sorted(hist.elements())
        q = 2**D
        out = Counter()
        for z in range(q):
            decoded = tuple(ranked_error(m,h,z,D,counts))
            assert decoded == by_rank[z*len(by_rank)//q]
            out[decoded] += 1
        tv = sum(abs(F(out[t],q)-F(hist[t],len(by_rank))) for t in hist)/2
        assert tv <= F(len(hist),q)
        tests.append(dict(m=m,h=h,D=D,tapes=len(by_rank),grid=q,tv=str(tv)))
    assert tests[0]["tv"] == "0" and tests[1]["tv"] != "0"
    return tests


def toy_trajectories():
    # k=1 is a C1R bit-expansion fixture only. Its challenge law lacks 4
    # rows, so no finite security implication is tested here.
    assert widths(1) == (4,1,4,9,13)
    e = sorted(error_counts(4,1).elements())
    rows = []
    for H in ((0,0,0,0), (1,3,7,9), (15,)*4):
        matrix = tuple((x,) for x in H)
        zero = [0]*4
        transitions = []
        for state in range(8192):
            s = state >> 9
            err = e[(state % 512)//2]
            raw = sum(((a*s+b)%16) * 16**j for j,(a,b) in enumerate(zip(H[::-1],err[::-1])))
            transitions.append(divmod(raw,8))
        for state in range(8192):
            key = Seed(1,matrix,state)
            stream = bits(key)
            x, value = state, 0
            zero[0] += 1
            for t in range(1,4):
                x, v = transitions[x]
                value = value * 8 + v
                zero[t] += (value == 0)
            assert stream(9) == value
            stream2 = bits(key)
            assert (stream2(1) << 8) + (stream2(6) << 2) + stream2(2) == value
        probs = [F(zero[3-i],8192*8**i) for i in range(4)]
        assert probs[-1] == F(1,512)
        padded = sum(probs[j]-probs[j+1] for j in range(3))/4
        assert 4*padded == probs[0]-probs[-1]
        rows.append(dict(H=H, zero_counts=zero, hybrids=list(map(str,probs)),
                         padded_gap=str(padded)))
    assert any(r["padded_gap"] != "0" for r in rows)
    return rows


def indexed(rank):
    def take(w):
        nonlocal rank
        digit, rank = rank % (1 << w), rank >> w
        return digit
    return take


def repeated_payload():
    cases = []
    for m,r in ((1,3),(2,2)):
        p = Parameters(1,m,2,2,1,1,r)
        observed = set()
        for rank in range(4**((r-1)*p.d)):
            for sign in range(2**(p.length-1)):
                w = tuple(_emit(p,indexed(sign),indexed(rank),indexed(rank)))
                assert w not in observed
                observed.add(w)
                z = [0]*p.d
                factor = 1
                for l,(u,b) in enumerate(w):
                    z[l % p.d] += factor*u
                    factor *= (-1)**b
                assert all(x%4 == 0 for x in z) and factor == 1
        assert len(observed) == 4**(p.length-p.d) * 2**(p.length-1)
        cases.append(dict(d=p.d, turns=r, support=len(observed)))
    # Extreme valid seeds on the two different cursors must not be mixed.
    p = parameters(2,32)
    a = new_seed(2,lambda w: 0)
    b = new_seed(2,lambda w: (1<<w)-1)
    word = tuple(_emit(p,lambda w: 0,bits(a),bits(b)))
    diff = [(word[i][0]+word[i+p.d][0])%p.q0 for i in range(p.d)]
    assert any(diff)
    return dict(cases=cases, mismatch_translation=diff)


def quantile(z,D,m,h,counts):
    # Keep absolute CDF endpoints with a common denominator 2**(2hm).
    # No division by a chosen mass, used to cross-check ranked_error.
    lo, width = 0, 1 << (2*h*m)
    target = z * width
    answer = []
    for i in range(m):
        assert width % (1 << (2*h)) == 0
        base = width >> (2*h)
        for j,c in enumerate(counts):
            width = base*c
            if (lo+width) << D > target:
                answer.append(j-h)
                break
            lo += width
        else:
            raise AssertionError("exhausted intervals")
    assert lo << D <= target < (lo+width) << D
    return answer


def dense_source(k, take, B):
    w,h,m,D,ell = independent_widths(k)
    assert widths(k) == (w,h,m,D,ell)
    H = [[take(w) for _ in range(k)] for _ in range(m)]
    state = take(ell)
    gap = m*w - ell
    assert gap > 0
    table = [comb(2*h,t) for t in range(2*h+1)]
    blocks = []
    for _ in range((B+gap-1)//gap):
        binary = format(state, f"0{ell}b")
        s = [int(binary[j*w:(j+1)*w],2) for j in range(k)]
        e = quantile(int(binary[-D:],2),D,m,h,table)
        raw = [sum(x*y for x,y in zip(row,s)) + z for row,z in zip(H,e)]
        packed = "".join(format(x%(1<<w), f"0{w}b") for x in raw)
        blocks.append(packed[ell:])
        state = int(packed[:ell],2)
    return "".join(blocks)[:B],len(blocks)


def scripted(seed):
    if seed == "zero":
        return lambda w: 0
    if seed == "max":
        return lambda w: (1 << w)-1
    return random.Random(seed).getrandbits


def production(k,seed,length=None):
    p = parameters(k,length)
    B = p.n*max(0,p.turns-1)
    pred, tape = scripted(seed), scripted(seed)
    source, steps = dense_source(k,pred,B) if B else ("",0)
    used = Counter()
    def take(width):
        used[width] += 1
        return tape(width)

    parity = 0
    cumulative = [0]*p.d
    data = bytearray()
    for t,(u,b) in enumerate(sample(k,take,length=length)):
        expect = pred(1) if t < p.length-1 else parity
        assert b == expect
        l = t % p.d
        cumulative[l] = (cumulative[l]+(-1)**parity*u) % p.q0
        target = 0 if t*p.w >= B else int(source[t*p.w:(t+1)*p.w],2)
        assert cumulative[l] == target
        parity ^= b
        data.append(u*2+b)
    assert len(data) == p.length and not any(cumulative) and parity == 0
    W,h,m,D,ell = independent_widths(k)
    expected = Counter({1:max(0,p.length-1)})
    if B:
        expected[W] += m*k
        expected[ell] += 1
    assert expected == used
    return dict(k=k, seed=seed, n=p.n, turns=p.turns, L=p.length,
                bits=sum(w*v for w,v in used.items()), logical_transitions=steps,
                digest=sha256(data).hexdigest())


def main():
    if not __debug__ or len(sys.argv) != 2:
        raise ValueError("use python3 -B check_f2q_s_v1.py <new-json-name>")
    dest = (ROOT / sys.argv[1]).resolve()
    if dest.parent != ROOT or dest.suffix != ".json" or dest.exists():
        raise ValueError("provide a fresh output name under w2")
    tmp = dest.with_suffix(".json.new")
    files = ("freeze-f2q-s-01.md", "proof-f2q-s-01.md", "stream_f2q_s_v1.py",
             "stream_f2q_v1.py", "check_f2q_s_v1.py", "../coordinator/c1_replay_v1.py",
             "../w1/c1_law_v1.py")
    report = dict(base=BASE, python=sys.version, seeds=SEEDS,
                  command="python3 -B check_f2q_s_v1.py <fresh-result.json>",
                  source_sha256={f:sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
                  ranks=rank_controls(), toy=toy_trajectories(), replay=repeated_payload(),
                  production=[production(k,s) for k,s in product((2,3,4),SEEDS)]
                             + [production(2,s) for s in ("zero","max")]
                             + [production(2,SEEDS[0],length=L) for L in (0,16,32,48)]
                             + [production(5,SEEDS[1],length=3*5**4)])
    with tmp.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, sort_keys=True, indent=2)
        handle.write("\n")
    tmp.rename(dest)
    print(dest.name, sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
