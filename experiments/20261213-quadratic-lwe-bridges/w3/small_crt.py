"""Exact k-only length control. The streaming functions use no factor or digit list."""
import json
from pathlib import Path
import tempfile
import os
import sys


def moduli(limit):
    for p in range(2,limit+1):
        d = 2
        while d*d <= p and p%d:
            d += 1
        if d*d <= p:
            continue
        x = p
        while x*p <= limit:
            x *= p
        yield x


def residue(p,t,limit,mi):
    other = 1
    for mj in moduli(limit):
        if mi != mj:
            other = other*mj % mi
    inv = 1
    while other*inv % mi != 1:
        inv += 1
        assert inv < mi
    return (pow(p,p,mi)-pow(2,t,mi))*inv % mi


def sign_stream(p,t):
    """Return whether p^p < 2^t, for odd p>=3, 0<=t<=p*ceil(log2 p)."""
    H = p*(p-1).bit_length()
    assert p >= 3 and p%2 and 0 <= t <= H
    R = 4*H
    T = (R+2)*(R-1).bit_length()+2
    carry = 0
    for pos in range(T,0,-1):
        z = carry
        for mi in moduli(R):
            e = residue(p,t,R,mi)
            z += (pow(2,pos,2*mi)*e % (2*mi))//mi
        carry,leading = divmod(z,2)
        assert carry <= R
    return leading


def exact_length(k):
    """Small-space mathematical implementation with modular powering and binary search."""
    p = 2*k**3 + 4*k**2 + 1
    lo,hi = 0,p*(p-1).bit_length()
    while hi-lo>1:
        t = (lo+hi)//2
        if sign_stream(p,t):
            hi = t
        else:
            lo = t
    n = hi+4*k.bit_length()*(k**3+k**2+1)
    return n,p*((n*n+p-1)//p)


def accelerated_test_only(p,t):
    """Independent finite oracle caching factors and residues. Not the sampler."""
    R = 4*p*(p-1).bit_length()
    T = (R+2)*(R-1).bit_length()+2
    ms = tuple(moduli(R))
    P = 1
    for m in ms:
        P *= m
    assert (1<<(p*(p-1).bit_length()+2)) < P and (P*R) < (1<<T)
    delta = pow(p,p)-(1<<t)
    es = [delta*pow(P//m,-1,m)%m for m in ms]
    assert sum(e*(P//m) for m,e in zip(ms,es))%P == delta%P
    assert all(residue(p,t,R,m) == e for m,e in zip(ms,es))
    carry = 0
    for pos in range(T,0,-1):
        z = carry + sum((pow(2,pos,2*m)*e%(2*m))//m for m,e in zip(ms,es))
        carry,leading = divmod(z,2)
    assert leading == int(delta<0)
    return leading


def tests():
    results = []
    for p in [3,5,7,9,15,21,33]:
        H = p*(p-1).bit_length()
        exact = pow(p,p).bit_length()
        candidates = sorted({0,1,exact-1,exact,H})
        branches = []
        for t in candidates:
            bit = accelerated_test_only(p,t)
            if p <= 9 and t in [exact-1,exact]:
                assert sign_stream(p,t) == bit
            branches.append((t,bit))
        results.append(dict(p=p,exact=exact,branches=branches))
    legal = exact_length(1)
    assert legal == (32,1029)
    surrogate_n = pow(9,9).bit_length()+4
    assert surrogate_n == 33 and surrogate_n**2 % 9 == 0
    assert 9*((surrogate_n**2+8)//9) == surrogate_n**2
    return dict(powers=results,uncached_boundary_p=[3,5,7,9],
                uncached_k1_n_L=legal,surrogate_n=surrogate_n)


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("small_crt.py FRESH.json with assertions")
    dst = Path(sys.argv[1])
    if dst.name != sys.argv[1] or dst.suffix != '.json':
        raise ValueError("use a fresh bare .json name")
    dst = Path(__file__).resolve().with_name(dst.name)
    if dst.exists():
        raise FileExistsError(dst)
    result = dict(command=sys.argv, python=sys.version, seed=None, controls=tests())
    with tempfile.NamedTemporaryFile(mode='w', dir=dst.parent, delete=False) as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    os.rename(f.name,dst)
    print("ok",dst.name)
