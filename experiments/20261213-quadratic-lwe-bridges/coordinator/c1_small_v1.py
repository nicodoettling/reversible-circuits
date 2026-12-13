"""C1-small v1. Exact requested length from k, limited retained workspace."""
from c1_replay_v1 import Model, tag, new_seed, bits, _adjustments


def _prime_powers(stop):
    """Emit maximal powers of distinct primes at most stop, storing no list."""
    for p in range(2, stop+1):
        d = 2
        while d*d <= p and p % d:
            d += 1
        if d*d > p:
            power = p
            while power <= stop//p:
                power *= p
            yield power


def _less(p, t):
    """Compare p**p with 2**t using only integers with O(log p) bits."""
    H = p*(p-1).bit_length()
    if p < 3 or not p % 2 or not 0 <= t <= H:
        raise ValueError("use odd p>=3, 0<=t<=p ceil(log2 p)")
    W = 2*H
    base = 1 << (W-1).bit_length()
    carry = 0
    for place in range(W+2, 0, -1):
        acc = carry
        for m in _prime_powers(W):
            reduced = 1
            for other in _prime_powers(W):
                if other != m:
                    reduced = (reduced*other) % m
            residue = (pow(p,p,m)-pow(2,t,m))*pow(reduced,-1,m) % m
            digit = (pow(base,place,base*m)*residue % (base*m))//m
            acc += digit
        carry, high = divmod(acc, base)
    return high >= base//2


def _interval(p, width):
    """Bounds on bit length of p**p, using outward rounded integer shifts."""
    lo = hi = 1
    exponent = 0
    for _ in range(p):
        lo *= p
        hi *= p
        drop = max(0, hi.bit_length()-width)
        lo >>= drop
        hi = (hi + (1 << drop) - 1) >> drop
        exponent += drop
    return (lo.bit_length()+exponent if lo else 1), hi.bit_length()+exponent


def clock_length(p):
    u = (p-1).bit_length()
    left, right = _interval(p,4*u+4)
    right = min(right,p*u)
    while left < right:
        mid = (left+right)//2
        if _less(p,mid):
            right = mid
        else:
            left = mid+1
    return left


def dimensions(m):
    """Compute n,L without forming the domain size."""
    n = clock_length(m.p) + m.w*(m.a*m.k+m.a+1)
    return n, m.p*((n*n+m.p-1)//m.p)


def index(k, d):
    if type(k) is not int or type(d) is not int or k < 1 or d < 1:
        raise ValueError("positive k and fixed positive d required")
    lo, hi = 1, k
    while lo < hi:
        mid = (lo+hi)//2
        if mid**d >= k:
            hi = mid
        else:
            lo = mid+1
    return lo


def _digit(m, width, take):
    value = 0
    while width:
        step = min(width, m.w)
        value = ((value << step) + take(step)) % m.p
        width -= step
    return value


def _raw(m, r, seed):
    p, length = m.p, m.p*r
    b = (p-1).bit_length() + m.k + length.bit_length() + 8
    take, lag = bits(seed), bits(seed)
    J = _digit(m,b,take)
    _digit(m,b,lag)
    for t in range(length):
        v, c = _digit(m,b,take), take(m.w)
        if t >= length-p:
            v = J + r*(t % p)
        if t >= p:
            v -= _digit(m,b,lag)
            lag(m.w)
        yield v % p, c


def _small_decode(m, r, seed, batch):
    """Select O(batch) records at a time, independent of the word length."""
    if r == 0:
        return
    if batch < 1:
        raise ValueError("use a nonempty chunk")

    def raw():
        return _raw(m, r, seed)

    # Accumulate contributions of disjoint groups of B,X coordinates.
    ys, pivot, residual = 0, None, 0
    for start in range(0,m.a,batch):
        stop = min(start+batch,m.a)
        keys = {(role,j) for role in ("B","X") for j in range(start,stop)}
        delta = _adjustments(m, raw, keys)
        row = [0]*(stop-start)
        for t,(i,c) in enumerate(raw()):
            role,j,sign = tag(m,i)
            if role == "Y" and start == 0:
                if pivot is None:
                    pivot = t
                ys = (ys+c) % m.q
            if (role,j) in keys:
                z = sign*(c+delta.get(t,0))
                if role == "B":
                    row[j-start] = (row[j-start]+z) % m.q
                else:
                    residual = (residual + z*row[j-start]) % m.q
        if pivot is None:
            for i,_ in raw():
                yield i,0
            return
    # In the small-label case keep all linear corrections in the budget.
    if m.M-1 <= batch:
        keys = {(role,j) for role,size in (("A",m.a*m.k),("B",m.a),("X",m.a))
                for j in range(size)}
        delta = _adjustments(m,raw,keys)
        delta[pivot] = (residual-ys) % m.q
        for t,(i,c) in enumerate(raw()):
            yield i,(c+delta.get(t,0)) % m.q
        return
    from itertools import islice
    feed = enumerate(raw())
    while chunk := list(islice(feed,batch)):
        keys = {tag(m,i)[:2] for t,(i,c) in chunk if i != m.p-1}
        delta = _adjustments(m,raw,keys)
        delta[pivot] = (residual-ys) % m.q
        for t,(i,c) in chunk:
            yield i,(c+delta.get(t,0)) % m.q


def sample(k, take, *, d=2, length=None):
    """Each fixed d defines one algorithm. Default L=p ceil(n²/p)."""
    m = Model.at(k)
    j = index(k,d)
    if length is None:
        _, length = dimensions(m)
    if type(length) is not int or length < 0 or length % m.p:
        raise ValueError("use a nonnegative multiple of p")
    return _small_decode(m,length//m.p,new_seed(j,take),8*j*j)
