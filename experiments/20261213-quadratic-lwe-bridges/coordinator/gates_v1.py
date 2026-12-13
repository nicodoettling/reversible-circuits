"""Execution-order NOT/CNOT/Toffoli networks for individual C1 and F2Q letters.

Wire numbers start at zero, with little-endian point encoding. Every tuple
lists the target first and then its controls. An inverse reverses the list.
No operator touches the symbolic sampler's state.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Network:
    n: int
    width: int
    ops: tuple

    def apply(self, x, inverse=False):
        if not 0 <= x < (1 << self.n):
            raise ValueError("input outside point register")
        for t, *ctrl in (reversed(self.ops) if inverse else self.ops):
            if all((x >> c) & 1 for c in ctrl):
                x ^= 1 << t
        if x >> self.n:
            raise AssertionError("ancillas not restored")
        return x


def _swap(a,b):
    return [(b,a),(a,b),(b,a)]


class _Compute:
    """Straight-line Boolean computation saved into clean wires."""
    def __init__(self,n):
        self.z = 2*n
        self.one = 2*n+1
        self.next = 2*n+2
        self.ops = [(self.one,)]

    def xor(self,a,b):
        if self.z in (a,b):
            return b if a==self.z else a
        if a==b:
            return self.z
        t = self.next
        self.next += 1
        self.ops.extend(((t,a),(t,b)))
        return t

    def both(self,a,b):
        if a==b or b==self.one or a==self.z:
            return a
        if a==self.one or b==self.z:
            return b
        t = self.next
        self.next += 1
        self.ops.append((t,a,b))
        return t

    def choose(self,flag,yes,no):
        return [self.xor(y,self.both(flag,self.xor(x,y)))
                for x,y in zip(yes,no,strict=True)]

    def const(self,x,size):
        return [self.one if (x >> j)&1 else self.z for j in range(size)]

    def add(self,x,y):
        carry, out = self.z, []
        for a,b in zip(x,y,strict=True):
            z = self.xor(a,b)
            out.append(self.xor(z,carry))
            carry = self.xor(self.both(a,b),self.both(z,carry))
        return out,carry

    def plus(self,x,c):
        return self.add(x,self.const(c,len(x)))[0]

    def multiply(self,x,c):
        size = len(x)
        result = [self.z]*size
        for j in range(size):
            if (c >> j)&1:
                result = self.add(result,[self.z]*j+x[:size-j])[0]
        return result

    def reduce_once(self,x,p):
        # x has u+1 bits, with value below 2p.
        diff,ge = self.add(x,self.const(-p,len(x)))
        return self.choose(ge,diff[:-1],x[:-1]),ge

    def mod_add(self,x,c,p):
        return self.reduce_once(self.plus(x+[self.z], c%p),p)[0]

    def divide(self,x,p):
        rem = [self.z]*(p-1).bit_length()
        q = []
        for bit in reversed(x):
            rem,ge = self.reduce_once([bit]+rem,p)
            q.append(ge)
        return q[::-1],rem


def _oracle(b,a,w,i,c,inv):
    p = 2*b+4*a+1
    count = p**p
    width = count.bit_length()
    data = w*(b+a+1)
    n = data+width
    comp = _Compute(n)
    x = list(range(n))
    low = [x[j:j+w] for j in range(0,data,w)]
    high = x[data:]
    _,bad = comp.add(high,comp.const(-count,width))
    clock = []
    left = high
    for _ in range(p):
        left,digit = comp.divide(left,p)
        clock.append(digit)
    if not inv:
        clock = clock[-1:]+clock[:-1]
    polarity = -1 if inv else 1
    clock[0] = comp.mod_add(clock[0],polarity*i,p)
    clock[1] = comp.mod_add(clock[1],-polarity*(i+1),p)
    if inv:
        clock = clock[1:]+clock[:1]
    high = comp.const(0,width)
    for digit in reversed(clock):
        high = comp.add(comp.multiply(high,p),digit+[comp.z]*(width-len(digit)))[0]

    c *= polarity
    if i < 2*b:
        j = i%b
        low[j] = comp.plus(low[j],c if i<b else -c)
    elif i == p-1:
        low[-1] = comp.plus(low[-1],-c)
    else:
        kind,j = divmod(i-2*b,a)
        delta = c if kind < 2 else -c
        if kind%2:
            low[b+j] = comp.plus(low[b+j],delta)
        else:
            low[-1] = comp.add(low[-1],comp.multiply(low[b+j],delta))[0]
    result = comp.choose(bad,x,[v for field in low for v in field]+high)
    compute = comp.ops
    copy = [(n+j,s) for j,s in enumerate(result)]
    return n,comp.next,compute+copy+compute[::-1]


def c1_network(b,a,w,i,c):
    """C1 with b A entries and a translation entries. Production b=a*k."""
    if min(b,a)<0 or b+a<1 or w<1 or not 0<=i<2*b+4*a+1 or not 0<=c<1<<w:
        raise ValueError("invalid C1 dimensions or symbol")
    n,s,forward = _oracle(b,a,w,i,c,False)
    _,t,inverse = _oracle(b,a,w,i,c,True)
    swap = [g for j in range(n) for g in _swap(j,n+j)]
    return Network(n,max(s,t),tuple(forward+swap+inverse))


def c1(k,i,c):
    if type(k) is not int or k<1:
        raise ValueError("use k>=1")
    return c1_network(k**3,k*k,4*k.bit_length(),i,c)


def f2_network(d,w,u,b):
    if d<1 or w<2 or b not in (0,1) or not 0<=u<1<<w:
        raise ValueError("invalid F2 dimensions or symbol")
    n = d*w
    ops = []
    for j in reversed(range(1,d)):
        for t in range(w):
            ops.extend(_swap(j*w+t,(j-1)*w+t))

    def increment(start,end):
        for target in reversed(range(start,end)):
            controls = list(range(start,target))
            if len(controls)<=2:
                ops.append((target,*controls))
                continue
            chain = [(n,controls[0],controls[1])]
            for h in range(2,len(controls)-1):
                chain.append((n+h-1,n+h-2,controls[h]))
            ops.extend(chain)
            ops.append((target,chain[-1][0],controls[-1]))
            ops.extend(reversed(chain))
    if b:
        for j in range(d):
            ops.extend((t,) for t in range(j*w,(j+1)*w))
            increment(j*w,(j+1)*w)
    for t in range(w):
        if (u>>t)&1:
            increment(t,w)
    return Network(n,n+max(0,w-3),tuple(ops))


def f2(k,u,b):
    if type(k) is not int or k<2:
        raise ValueError("use k>=2")
    return f2_network(k**4,(4*k-1).bit_length(),u,b)
