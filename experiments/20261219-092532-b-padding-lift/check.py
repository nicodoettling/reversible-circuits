"""Finite exact checks. No external modules, randomness or sampler estimates."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations, permutations
import json
import sys


def report(**info):
    print(json.dumps(info, sort_keys=True), flush=True)


def native(n):
    return [(u, v, w) for w in range(n)
            for u, v in combinations([i for i in range(n) if i != w], 2)]


def run(x, word):
    for a, b, j in reversed(word):
        x ^= (((x >> a) & (x >> b)) & 1) << j
    return x


def stationary(n, cases):
    gates = native(n)
    d = len(gates)
    letters = range(d)

    def action(word):
        native_word = [gates[i] for i in word]
        return tuple(run(x, native_word) for x in range(1 << n))

    fibers = defaultdict(list)
    for w in product(letters, repeat=4):
        fibers[action(w)].append(w)
    lookup = {w: block for block in fibers.values() for w in block}

    def redraw(x, i):
        f = lookup[x[i:i+4]]
        return [(x[:i]+b+x[i+4:], F(1, len(f))) for b in f]

    @lru_cache(None)
    def walk(x, t):
        if t == 0:
            return {x: F(1)}
        y = defaultdict(F)
        for a, p in walk(x, t-1).items():
            y[a] += p / 2
            for i in range(len(x)-3):
                for b, q in redraw(a, i):
                    y[b] += p*q/(2*(len(x)-3))
        assert sum(y.values()) == 1
        return y

    for M, m, j, t in cases:
        # Force repeated occurrences with a constant word where feasible.
        a = (0,)*4
        b = lookup[a][-1]
        assert a != b
        w0 = (0,)*m
        w1 = w0[:j]+b+w0[j+4:]
        assert action(w0) == action(w1)
        L = M-m+1
        wrapper = defaultdict(F)
        reduced = defaultdict(F)
        const = F(0)
        for J in range(L):
            for pad in product(letters, repeat=M-m):
                p, q = pad[:J], pad[J:]
                for sign, w in [(1,w0), (-1,w1)]:
                    for y, mass in walk(p+w+q, t).items():
                        assert action(p[::-1]+y+q[::-1]) == action(w0)
                        wrapper[J,p,y,q] += sign*mass/(L*d**(M-m))
        # Independently enumerate the public game. For a complement keep
        # the affine constant in addition to the signed coefficients.
        for x in product(letters, repeat=M):
            for i in range(M-3):
                J = i-j
                if J < 0 or J >= L:
                    continue
                sign = {w0: 1, w1: -1}.get(x[J:J+m], 0)
                if not sign:
                    continue
                for z, prob in [(x, F(1))]+[(b,-q) for b,q in redraw(x,i)]:
                    for y, mass in walk(z,t).items():
                        weight = prob*mass/(d**M*(M-3))
                        reduced[J,x[:J],y,x[J+m:]] += sign*weight
                        if sign < 0:
                            const += weight
        loss = F((M-3)*d**m, L)
        residual = max(abs(wrapper[v]-loss*reduced[v])
                       for v in set(wrapper)|set(reduced))
        assert const == residual == 0
        report(test="B", n=n, d=d, M=M, m=m, j_zero_based=j, T=t,
               loss=str(loss), full_view_coefficients=len(wrapper),
               max_residual=str(residual), constant=str(const),
               wrapper_tv=str(sum(map(abs, wrapper.values()))/2),
               classes=len(fibers), singleton_classes=sum(len(f)==1 for f in fibers.values()),
               self_redraw=all(redraw(x,0)==[(x,F(1))] for x,f in lookup.items() if len(f)==1))


def E(i, j, labels, aux):
    if len(labels) == 1:
        return [(i,b,j) for b in labels[0]]
    r = len(labels)//2
    h = aux[r-1]
    u = E(i,h,labels[:r],aux[:r-1])
    v = E(h,j,labels[r:],aux[r:])
    return u+v+u[::-1]+v[::-1]


def prefix_checks(k):
    s, t, p = k, k+1, 0
    free = list(range(3,k))
    aux = list(range(k+2,k+2+2+len(free)))
    n = k+2+len(aux)
    count = 0

    def cover(b):
        stack = [('',0,1<<len(free))]
        while stack:
            z,l,r = stack.pop()
            if r <= b:
                yield z
            elif l < b:
                h = (l+r)//2
                stack.extend([(z+'1',h,r),(z+'0',l,h)])

    def node(z):
        f = [(s,), (1,), (2,)]+[(q,) if b=='1' else (s,q)
                                  for q,b in zip(free,z)]
        return E(t,p,f,aux)

    for b in range(1+(1<<len(free))):
        word = sum((node(z) for z in cover(b)),[])
        for x in range(1<<n):
            rank = sum(((x>>q)&1)<<(len(free)-j-1) for j,q in enumerate(free))
            fire = (x>>s)&(x>>t)&(x>>1)&(x>>2)&1
            assert run(x,word) == x^(fire*(rank<b))
            count += 1
    for length in range(len(free)):
        for z in product('01',repeat=length):
            z = ''.join(z)
            left,right = node(z),node(z+'0')+node(z+'1')
            for x in range(1<<n):
                assert run(x,left) == run(x,right)
                count += 1
    report(test="prefix",k=k,n=n,all_state_checks=count,cuts=(1<<len(free))+1)


def code(k,a,b,p=None):
    s,t = k,k+1
    if p is None:
        p = ((a^b)&-(a^b)).bit_length()-1
    tr = [(s,t,r) for r in range(k) if (a>>r)&1]
    fan = [(s,p,r) for r in range(k) if r!=p and ((a^b)>>r)&1]
    labels = [(s,)]+[(s,r) for r in range(k) if r!=p]
    core = E(t,p,labels,list(range(k+2,2*k+1)))
    return tr+fan+core+fan[::-1]+tr[::-1]


def point_checks(k):
    s,t = k,k+1
    space = 1<<(2*k+1)
    pairs = list(combinations(range(1<<k),2))
    table = {}
    pivots = 0
    for a,b in permutations(range(1<<k),2):
        for p in range(k):
            if (a^b)>>p & 1:
                word = code(k,a,b,p)
                images = [run(x,word) for x in range(space)]
                for x,y in enumerate(images):
                    active = (x>>s)&(x>>t)&1
                    assert y == x^((a^b) if active and x%(1<<k) in (a,b) else 0)
                table[tuple(sorted([a,b]))] = images
                pivots += 1
    def move(pair, f):
        return tuple(sorted(map(f,pair)))
    for a in pairs:
        u = table[a]
        for b in pairs:
            v = table[b]
            w = table[move(b,lambda x: a[0]^a[1]^x if x in a else x)]
            assert all(u[v[u[x]]] == w[x] for x in range(space))
        for i,j in permutations(range(k),2):
            c = [(s,i,j)]
            w = table[move(a,lambda x: x^(((x>>i)&1)<<j))]
            assert all(run(u[run(x,c)],c)==w[x] for x in range(space))
    report(test="points", k=k, physical_states=space, oriented_pivots=pivots,
           hurwitz_pairs=len(pairs)**2, affine_cases=len(pairs)*k*(k-1))


def elementary():
    s,p,q,u,v,t = range(6)
    A,B = (s,p,q),(s,q,p)
    C,D = (s,p,u),(s,q,u)
    S = [A,B,A]
    pairs = [([A,B,A],[B,A,B]),([D,A],[A,C,D]),
             ([B]+S,[A,B]),([D,B]+S,[C,A,D,B]),
             ([(s,t,p),(s,t,q),A],[A,(s,t,p)])]
    for g,h in [((s,u,p),(s,u,q)), ((s,q,v),(s,p,v))]:
        pairs.append((S+[g],[h]+S))
    def comm(g,h):
        return [g,h,g,h]
    pairs.append((comm((q,t,v),(s,v,u)),comm((s,q,v),(t,v,u))))
    for left,right in pairs:
        assert all(run(x,left)==run(x,right) for x in range(64))
    report(test="elementary", identities=len(pairs), inputs=64)


def normal(word,N):
    if not word:
        return ()
    v=N-1
    rest=[]
    end=None
    for a,b in word:
        if b!=v:
            rest.append((a,b))
            if end in (a,b):
                end ^= a^b
        elif end is None:
            end = a
        elif end == a:
            end = None
        else:
            rest.append(tuple(sorted((end,a))))
    return normal(rest,N-1)+(() if end is None else ((end,v),))


def logical(N):
    def action(word):
        p = list(range(N))
        for a,b in word:
            p[a],p[b] = p[b],p[a]
        return tuple(p)
    pairs = list(combinations(range(N),2))
    forms = {}
    total = 0
    for l in range(5):
        for w in product(pairs,repeat=l):
            nf = normal(w,N)
            assert action(nf)==action(w)
            assert nf == forms.setdefault(action(w),nf)
            total += 1
    report(test="normal_forms",N=N,words=total,permutations=len(forms))


def through(k):
    s,t = k,k+1
    N=1<<k
    width=2*k+1
    size=1<<width
    codes = {(a,b): [run(x,code(k,a,b)) for x in range(size)]
             for a,b in combinations(range(N),2)}
    special = general = values = 0
    for b,c,u in native(k):
        gate = E(t,u,[(s,),(b,),(c,)],[k+2,k+3])
        g = [run(x,gate) for x in range(size)]
        for (i,j), perm in codes.items():
            dest=tuple(sorted(run(x,[(b,c,u)]) for x in (i,j)))
            assert all(g[perm[g[x]]] == codes[dest][x] for x in range(size))
            if i^j == 1<<u:
                special+=1
                continue
            general+=1
            p=next(r for r in range(k) if r!=u and ((i^j)>>r)&1)
            base=N-1-(1<<p)
            # H = translation after fanout. First endpoint uses p=0.
            mask=i^base
            trans=[(s,t,r) for r in range(k) if mask>>r&1]
            fan=[(s,p,r) for r in range(k) if r!=p and ((i^j)>>r)&1]
            H=trans+fan
            def active(x):
                return x|(1<<s)|(1<<t)
            assert all(run(active(base|(z<<p)),H)==active(y)
                       for z,y in enumerate([i,j]))
            table={}
            for x in range(N):
                z=active(x)
                delta=run(z,H[::-1]+gate+H)^z
                assert delta in (0,1<<u)
                key=tuple(x>>r&1 for r in (p,b,c))
                assert delta>>u==table.setdefault(key,delta>>u)
                values+=1
            assert len(table)<=8
            f0=table[tuple(base>>r&1 for r in (p,b,c))]
            f1=table[(1,1,1)]
            D=[(s,t,u)]*f0+[(s,p,u)]*(f0^f1)
            for x in (i,j):
                z=active(x)
                assert run(z,H+D+H[::-1])==run(z,gate)
    report(test="gate_transport",k=k,parallel=special,other=general,
           restricted_values=values,full_state_checks=(special+general)*size)


def merges():
    total=0
    for f in range(13):
        stack=[]
        for j in range(1<<f):
            z=format(j,"0%db"%f) if f else ''
            stack.append(z)
            count=0
            while len(stack)>1 and stack[-1].endswith('1') and stack[-2]==stack[-1][:-1]+'0':
                stack[-2:]=[stack[-1][:-1]]
                count+=1
            assert count<=f and len(stack)==(j+1).bit_count()
            total+=1
        assert stack==['']
    report(test="carry",max_free=12,updates=total)


def support():
    # A canonical release uses no wire 5. A four-gate padding
    # replacement always has positive native probability.
    a,b=(0,1,2),(0,1,5)
    replacement = [b,b,a,a]
    same = all(run(x,[a]*4)==run(x,replacement)==x for x in range(64))
    allowed = all(5 not in gate for gate in replacement)
    assert same and not allowed
    report(test="support", wire=5, native_replacement=same, coded_replacement=allowed)


if __name__ == '__main__':
    report(python=sys.version.split()[0], random=False)
    stationary(3,[(4,4,0,0),(5,4,0,1),(6,4,0,2),
                  (6,5,0,2),(6,5,1,2),(6,6,1,1)])
    stationary(4,[(4,4,0,1)])
    for k in range(3,7):
        prefix_checks(k)
    for k in range(1,4):
        point_checks(k)
    elementary()
    for N in [2,3,4]:
        logical(N)
    for k in (3,4):
        through(k)
    merges()
    support()
