"""Finite surrogate and boundary regressions. Requires blind_reference.py."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, prod
import json
import os
from pathlib import Path
import sys
import tempfile
from blind_reference import Clock, Signed


def monitor():
    """Two equiprobable ideal diagonal atoms. Two states, just one cheap."""
    total = nonvacuous = tight = imperfect = 0
    N = 16
    for A in product(range(4), repeat=4):  # state and prefix label
        cheap = 4*sum(i < 2 for i in A)
        for B in product(range(2), repeat=8):  # suffix labels for state, two private bits
            good = [0,0]
            for i in A:
                s,x = divmod(i,2)
                for j in range(4):
                    good[x] += B[4*s+j] == x
            gap = N - sum(min(x,N//2) for x in good)
            bound = N//2+2*gap
            assert cheap <= bound
            total += 1
            if bound < N:
                nonvacuous += 1
                tight += cheap == bound
                imperfect += 0 < sum(good) < N
    assert nonvacuous and tight and imperfect
    return dict(total=total, nonvacuous=nonvacuous, tight_nonvacuous=tight,
                imperfect_nonvacuous=imperfect)


def permutations(d):
    """Full permutation group action, direct DP over literal words up to three turns."""
    q = 4
    points = tuple(product(range(q), repeat=d))
    indexes = {x:i for i,x in enumerate(points)}
    I = tuple(range(q**d))
    gates = []
    for u,b in product(range(q), range(2)):
        images = []
        for x in points:
            y = [((-1)**b)*v % q for v in x[-1:]+x[:-1]]
            y[0] = (y[0]+u) % q
            images.append(indexes[tuple(y)])
        gates.append(tuple(images))
    assert len(set(gates)) == 2*q
    profiles = []
    layers = [Counter({I:1})]
    for m in range(3*d+2):
        if m:
            layer = Counter()
            for g,count in layers[-1].items():
                for h in gates:
                    layer[tuple(g[j] for j in h)] += count
            layers.append(layer)
        hist = layers[m]
        assert len(set(hist.values())) == 1
        nc = hist[I]
        assert nc == (1 if m == 0 else (2**(m-1)*q**(m-d) if m % d == 0 else 0))
        sizes = []
        for t in range(m+1):
            pairs = []
            for g,n in layers[t].items():
                inv = [0]*len(g)
                for i,j in enumerate(g):
                    inv[j] = i
                f = n*layers[m-t][tuple(inv)]
                if f:
                    pairs.append(f)
            assert sum(pairs) == nc and len(set(pairs)) <= 1
            if nc:
                expected = 1 if t in [0,m] else 2*q**(min(t,d)+min(m-t,d)-d)
                assert len(pairs) == expected
            sizes.append(len(pairs))
        profiles.append(dict(m=m, ids=nc, endpoint_count=len(hist), cut_sizes=sizes))
    assert len(set().union(*layers)) == 2*d*q**d
    return profiles


def cyclic_rank(c, tags):
    names = [(c.kind[i][0].upper(), c.kind[i][1]) for i in tags]
    rho = 0
    for j in range(c.a):
        seq = [s for s,l in names if l == j and s in 'SZ']
        starts = sum(x == 'S' and seq[t-1] == 'Z' for t,x in enumerate(seq))
        rho += max(0,starts-1)
    return len(set(names)), rho, ('W',0) in names


def fiber(c, tags):
    """Direct point images on the single z-coordinate surrogate."""
    assert c.a == 1
    assert len(tags)%c.p == 0 and not any(c.clock(tags))
    q = c.q
    I = ((0,)*c.b,0,0,0)  # v, z, scalar at zero, scalar at unit z
    hist = Counter({I:1})
    for i in reversed(tags):
        name,j = c.kind[i]
        layer = Counter()
        for (v,z,y0,y1), mass in hist.items():
            for value in range(q):
                vv,zz,t,u = list(v),z,y0,y1
                x = value if name.isupper() else -value
                if name in 'Vv':
                    vv[j] = (vv[j]+x) % q
                elif name in 'Zz':
                    zz = (zz+x) % q
                elif name in 'Ss':
                    t += x*z
                    u += x*(z+1)
                else:
                    t -= x
                    u -= x
                layer[tuple(vv),zz,t%q,u%q] += mass
        hist = layer
    assert sum(hist.values()) == q**len(tags)
    count = hist[I]
    d,rho,Y = cyclic_rank(c,tags)
    if Y:
        assert count == q**(len(tags)-d)
    else:
        # Evaluate the integer-scaled divisor formula without negative exponents.
        den = q**rho
        num = den + sum((2**(i-1))*(q//2**i)**rho for i in range(1,q.bit_length()))
        assert count*q*den == q**(len(tags)-d)*num
    return dict(p=c.p,q=q,tags=tags,classes=d,rho=rho,Y=Y,count=count)


def fixture_tags(c):
    p = c.p
    tags = []
    for r in [1,2,3]:
        for shift in range(2):
            tags.append(tuple((i+shift)%p for i in range(p*r)))
    if c.p == 7:
        for allow in [(0,1,2,4), (0,1,3,5), (0,1,2,3,4,5)]:
            for J in range(p):
                pairs = [next((u,v) for u,v in product(allow,repeat=2) if (u+v-J-2*j)%p == 0)
                         for j in range(p)]
                tags.append(tuple(u for u,v in pairs)+tuple(v for u,v in pairs))
        tags.append((0,)*(p*p))
        # Two forced rows with only B/X slots in most positions.
        beta = (2,3,2,3,2,3,2)
        tags.append(beta*2 + tuple((3*j-2*beta[j])%p for j in range(p)))
    return tags


def legal_clock_small():
    all_fibers = []
    intersections = []
    for b,a,q in [(1,1,2),(1,1,4),(2,1,2)]:
        c = Clock(b,a,q)
        all_fibers.extend(fiber(c,t) for t in fixture_tags(c))
        if c.p == 7:
            ids = []
            for shift in range(c.p):
                tags = tuple((shift+i)%c.p for i in range(c.p))
                for vec in product(range(q), repeat=c.p):
                    word = tuple(zip(tags,vec))
                    if c.identity(c.p,c.direct(word)):
                        ids.append(word)
            assert len(ids) == {2:56,4:448}[q]
            if q == 2:
                for h in range(c.p+1):
                    prefix = Counter(c.direct(w[:h]) for w in ids)
                    predicted = sum(n*n for n in prefix.values())
                    actual = 0
                    for a0,b0 in product(ids,repeat=2):
                        v = a0[h:]+b0[:h]
                        u = b0[h:]+a0[:h]
                        truth = c.identity(c.p,c.direct(v))
                        assert truth == c.identity(c.p,c.direct(u))
                        actual += truth
                    assert actual == predicted
                    assert (actual == len(ids)**2) == (h % c.p == 0)
                    intersections.append(actual)
    assert any(not item['Y'] and item['rho'] > 0 for item in all_fibers)
    return dict(fibers=all_fibers, r2_q2_intersections=intersections)


def core(k):
    f = k.bit_length()
    h = f*f
    W = 4*f
    b = 4*k
    D = b*(2*h).bit_length()+k
    ell = k*W+D
    assert b*W-ell > 0
    return h,W,b,D,ell


def quantile(k,z):
    h,W,b,D,ell = core(k)
    weights = [comb(2*h,h+j) for j in range(-h,h+1)]
    # Locate z/2^D on the common denominator 2^(D+2hb).
    at = z << (2*h*b)
    left = 0
    width = 1 << (D+2*h*b)
    result = []
    for i in range(b):
        unit = width >> (2*h)
        for t,w in enumerate(weights):
            until = left + unit*w
            if at < until:
                result.append(t-h)
                width = until-left
                break
            left = until
        assert left <= at < left+width
    return tuple(result)


def expansion(k,matrix_scalar,state,length):
    h,W,b,D,ell = core(k)
    mask = (1<<W)-1
    out = []
    rem = length
    while rem > 0:
        s = state >> D
        values = [(s>>(j*W)) & mask for j in range(k)]
        errors = quantile(k,state & ((1<<D)-1))
        output = ''.join(format((matrix_scalar*sum(values)+e) & mask,'0%db'%W) for e in errors)
        state = int(output[:ell],2)
        out.append(output[ell:])
        rem -= b*W-ell
    return ''.join(out)[:length]


def quantile_tests():
    h,W,b,D,ell = core(1)
    observed = Counter(quantile(1,z) for z in range(1<<D))
    assert len(observed) == (2*h+1)**b
    for row,count in observed.items():
        assert count*(1<<(2*h*b)) == (1<<D)*prod(comb(2*h,h+x) for x in row)
    result = []
    for k in (1,2,3,4):
        h,W,b,D,ell = core(k)
        assert quantile(k,0) == (-h,)*b
        assert quantile(k,1<<(D-1)) == (0,)*b
        result.append(dict(k=k,D=D,ell=ell,slack=b*W-ell,top_vector=quantile(k,(1<<D)-1)))
    return result


def signed_cursors():
    result = []
    for k in (2,3,4):
        h,W,b,D,ell = core(k)
        d = k**4
        w = (4*k-1).bit_length()
        q0 = 1<<w
        sig = Signed(d,q0)
        for r in (2,3):
            for high in (0,1):
                bits = expansion(k,high*((1<<W)-1),high*((1<<ell)-1),(r-1)*d*w)
                Y = [0]*d + [int(bits[j:j+w],2) for j in range(0,len(bits),w)] + [0]*d
                signs = [high]*(r*d-1)+[high*(r*d-1)%2]
                word = tuple((((-1)**(t*high))*(Y[t+d]-Y[t])%q0,bit)
                             for t,bit in enumerate(signs))
                assert sig.direct(word) == sig.formula(word)
                assert sig.identity(r*d,sig.direct(word))
                result.append(dict(k=k,r=r,high=high,trailing_parity=signs[-1]))
    a = expansion(2,0,0,48)
    b = expansion(2,0,1<<33,48)
    assert (a[:3],b[:3]) == ('111','000')
    word = tuple((int(a[i:i+3],2),0) for i in range(0,48,3))
    word += tuple(((-int(b[i:i+3],2))%8,0) for i in range(0,48,3))
    failed = Signed(16,8).direct(word)
    assert failed[0][0] == 7
    return dict(shared_seed=result, independent_seed_endpoint=failed)


def replayed_clock(k,r,high):
    h,W,b,D,ell = core(k)
    c = Clock(k**3,k**2,1<<W)
    p,q = c.p,c.q
    L = r*p
    size = (p-1).bit_length()+k+L.bit_length()+8
    bits = expansion(k,high*(q-1),high*((1<<ell)-1),size+L*(size+W))
    J = int(bits[:size],2)%p
    raw,V = [],[]
    for i in range(L):
        j = size+i*(size+W)
        V.append(int(bits[j:j+size],2)%p if i < L-p else 0)
        raw.append(int(bits[j+size:j+size+W],2))
    tags = tuple((V[t]-(V[t-p] if t>=p else 0)+(J+r*(t%p) if t>=L-p else 0))%p
                 for t in range(L))
    assert not any(c.clock(tags))
    types = defaultdict(list)
    for t,i in enumerate(tags):
        s,j = c.kind[i]
        types[s.upper(),j].append((t,1 if s.isupper() else -1))
    if ('W',0) not in types:
        raw = [0]*L
    else:
        for key,row in types.items():
            if key[0]!='W':
                t,s = row[0]
                raw[t] = (-s*sum(d*raw[j] for j,d in row[1:]))%q
        A = [0]*c.a
        y = 0
        for t,i in enumerate(tags):
            name,j = c.kind[i]
            z = raw[t] if name.isupper() else -raw[t]
            if name in 'Ss':
                A[j] += z
            elif name in 'Zz':
                y += A[j]*z
        row = types['W',0]
        raw[row[0][0]] = (y-sum(raw[t] for t,d in row[1:]))%q
    word = tuple(zip(tags,raw))
    assert c.direct(word) == c.formula(word)
    assert c.identity(L,c.direct(word))
    return dict(k=k,r=r,high=high,types=len(types),Y=('W',0) in types)


def carry():
    out = []
    for k in (1,2):
        q0 = 1 << (4*k-1).bit_length()
        D,M = q0**5,q0**6
        m = k*k
        for e in range(-m,m+1):
            carry_counts = Counter((((x+e)%M)//D - x//D)%q0 for x in range(M))
            assert set(carry_counts) <= {0,1,q0-1}
            assert M-carry_counts[0] == q0*abs(e)
        if k == 2:
            # One column with every row at D-1, e_i=1, attainable by a unit secret.
            corrections = [((D-1+1)//D - (D-1)//D)%q0]*m
            assert sum(bool(x) for x in corrections) == m > k
            clipped = corrections[:k] + [0]*(m-k)
            assert clipped == [1,1,0,0]
        out.append(dict(k=k,q0=q0,M=M,checked_pairs=M*(2*m+1)))
    return out


if __name__ == '__main__':
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("supplement.py FRESH.json with assertions")
    dst = Path(sys.argv[1])
    if dst.name != sys.argv[1] or dst.suffix != '.json':
        raise ValueError("use a fresh bare .json name")
    dst = Path(__file__).resolve().with_name(dst.name)
    if dst.exists():
        raise FileExistsError(dst)
    result = dict(command=sys.argv, python=sys.version, seed=None, state=monitor(),
                  q4_full_permutations={d:permutations(d) for d in (1,2,3)},
                  C1=legal_clock_small(), CDF=quantile_tests(), F2QS=signed_cursors(),
                  C1R=[replayed_clock(k,r,high) for k,r in [(1,2),(1,3),(1,147),(2,2),(2,3)]
                       for high in (0,1)], F2Q=carry())
    with tempfile.NamedTemporaryFile(mode='w', dir=dst.parent, delete=False) as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    os.rename(f.name,dst)
    print("ok",dst.name)
