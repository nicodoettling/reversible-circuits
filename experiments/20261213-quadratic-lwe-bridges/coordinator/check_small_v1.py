"""Exact k-only length and small-state compiler tests. Coordinator jobs only."""
from fractions import Fraction as F
from hashlib import sha256
from random import Random

import c1_small_v1 as small
from check_replay_v1 import write_report, oracle, source
from c1_replay_v1 import bits, new_seed, widths
from c1_law_v1 import Model, endpoint


def integer_controls():
    results = []
    for p in (3,5,7,9,11,13,15):
        correct = (p**p).bit_length()
        tested = set((0,correct-1,correct,p*(p-1).bit_length()))
        if p <= 7:
            tested.update(range(p*(p-1).bit_length()+1))
        for t in tested:
            assert small._less(p,t) == (p**p < (1 << t))
        bounds = [small._interval(p,u) for u in (1,2,4,4*(p-1).bit_length()+4)]
        assert all(lo<=correct<=hi for lo,hi in bounds)
        assert small.clock_length(p)==correct
        results.append([p,correct,len(tested),bounds])
    lengths = []
    for k in range(1,21):
        m = Model.at(k)
        n,L = small.dimensions(m)
        assert (n,L)==(m.n,m.L)
        assert n*n<=L<n*n+m.p and L % m.p==0
        lengths.append([k,m.p,n,L])
    for d in (1,2,3,7,13):
        for j in range(1,51):
            for k in {(j-1)**d+1,j**d}:
                assert small.index(k,d)==j
    # Public inputs at distinct sizes can have the same seed index.
    assert small.index(2,2)==small.index(3,2)==small.index(4,2)==2
    return dict(crt=results, lengths=lengths, root_powers=[1,2,3,7,13])


def tapes():
    tests = []
    for k,d,r,seed in [(1,1,None,"max"),(1,2,None,4141),(1,3,None,"zeros"),
                       (2,2,None,4141),(2,1,2,5151),(3,2,3,4141),
                       (4,2,3,5151),(5,3,2,5151),(6,3,2,4141),
                       (3,2,0,5151),(3,2,1,4141)]:
        m = Model.at(k)
        j = small.index(k,d)
        L = None if r is None else r*m.p
        take = source(seed)
        widths_read = []
        def tape(width):
            widths_read.append(width)
            return take(width)
        word = tuple(small.sample(k,tape,d=d,length=L))
        w,_,rows,_,ell = widths(j)
        assert widths_read==[w]*(rows*j)+[ell]
        assert len(word)==(m.L if L is None else L)
        s = new_seed(j,source(seed))
        assert word==oracle(m,len(word)//m.p,bits(s))
        assert endpoint(m,word)==endpoint(m,())
        tests.append(dict(k=k,j=j,d=d,L=len(word),seed=seed,spent=sum(widths_read),
                          nonzero=sum(c!=0 for i,c in word),hash=sha256(repr(word).encode()).hexdigest()))
    return tests


def cursors():
    m = Model.at(1)
    singles = []
    for r in (1,2,3):
        for seed in (4141,5151,"max","zeros"):
            s = new_seed(1,source(seed))
            word = tuple(small._small_decode(m,r,s,1))
            assert word == oracle(m,r,bits(s))
            singles.append(len(set(word)))
    parts = []
    for k in (3,17,257,1027):
        m = Model.at(k)
        width = (m.p-1).bit_length()+k+(m.p**2*(m.p-1).bit_length()**2).bit_length()+8
        for seed in (4141,5151):
            rng = Random(seed)
            full = rng.getrandbits(width)
            left, seen = width, []
            def take(b):
                nonlocal left
                seen.append(b)
                left -= b
                return (full >> left) & ((1<<b)-1)
            assert small._digit(m,width,take)==full%m.p
            assert left==0 and max(seen)<=m.w
            parts.append([k,width,len(seen),max(seen)])
    return dict(unit_batch=singles, field_parts=parts)


def calibration():
    # j=2,d=2. Three admissible k, one padded. Opposite biases cancel
    # without calibration. Enumerate the sign-bit/complement rule directly.
    pairs = [(F(0),F(0)),(F(1,4),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,4))]
    def mix(a,b,x):
        return a*(1-b)*x+(1-a)*b*(1-x)
    raw = sum(a-b for a,b in pairs)/4
    calibrated = sum(mix(a,b,a)-mix(a,b,b) for a,b in pairs)/4
    assert raw==0 and calibrated==sum((a-b)**2 for a,b in pairs)/4==F(1,8)
    return dict(raw=str(raw),signed_calibration=str(calibrated))


if __name__=="__main__":
    write_report(dict(arithmetic=integer_controls(),program=tapes(),cursor=cursors(),
                      calibration=calibration()))
