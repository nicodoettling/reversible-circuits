"""Dense conditional-linear and coordinatewise-product banks in native literals."""
from dataclasses import dataclass
from secrets import randbits
import currents_v1 as lit
import cosets_v2 as c
import degree_compare_v1 as degree
import marked_transport_v1 as mark

def drive(h,i,j):
    return (lit.ID[h,i,j,"B"],lit.ID[h,j,i,"I"])


@dataclass(frozen=True)
class Bank:
    h:int
    t:int
    u:int|None=None

    def __post_init__(self):
        axes=(self.h,self.t) if self.u is None else (self.h,self.t,self.u)
        if len(set(axes))!=len(axes) or any(not 0<=a<6 for a in axes):
            raise ValueError("distinct native axes are needed")

    def primitive(self):
        first=lit.controlled(self.h,0,2,self.t,1)
        if self.u is None:
            return first
        other=lit.controlled(self.t,1,2,self.u,1)
        return lit.comm(first,other)

    def cursor(self):
        hdrive=drive(self.h,0,1)
        tdrive=drive(self.t,1 if self.u is None else 2,0)
        return hdrive[::-1]+tdrive+(drive(self.u,1,0) if self.u is not None else ())

    def cost(self,n):
        return n*len(self.primitive())+2*(n-1)*len(self.cursor())

    def literal(self,n,z):
        if n<1 or z<0 or z.bit_length()>n:
            raise ValueError("mask must fit the positive length")
        w=[]
        cursor=self.cursor()
        primitive=self.primitive()
        for j in range(n):
            if j:
                w.extend(cursor[::-1])
            w.extend(primitive if z>>j&1 else (0,)*len(primitive))
        w.extend(cursor*(n-1))
        return tuple(w)

    def apply(self,s,n,z,p,force=None,allow_invalid=False):
        if not allow_invalid and 0 in p:
            return p
        if force is None:
            force=p[self.h]>>(2*s)&1
        if not force:
            return p
        first,second=1,0
        mask=(1<<s)-1
        tsource=1 if self.u is None else 2
        def plane(field,i,j):
            return field>>(i*s)&mask,field>>(j*s)&mask
        def step(q):
            a,b=q
            b^=a
            return a^((b>>1)|((b&1)<<(s-1))),b
        tv=plane(p[self.t],tsource,0)
        uv=plane(p[self.u],1,0) if self.u is not None else None
        diff=0
        for j in range(n):
            enabled=(z>>j&1) and (tv[0]&1) and (uv is None or uv[0]&1)
            if enabled:
                diff^=first|(second<<s)
            first,second=step((first,second))
            tv=step(tv)
            if uv is not None:
                uv=step(uv)
        result=list(p)
        result[self.h]^=diff
        return tuple(result)


@dataclass(frozen=True)
class TableOp:
    table:Bank
    n:int
    z:int

    def apply(self,s,p,inverse=False):
        return self.table.apply(s,self.n,self.z,p)

    def degree(self):
        return 2 if self.table.u is None else 3


@dataclass(frozen=True)
class CursorOp:
    letters:tuple
    power:int

    def apply(self,s,p,inverse=False):
        q=-self.power if inverse else self.power
        word=self.letters if q>=0 else self.letters[::-1]
        return c.apply_point(s,word*abs(q),p)

    def degree(self):
        return 1


def prefix_descriptors(s,operations,pad=0):
    """Chronological literal spelling; products act on points rightmost first."""
    done=()
    word=[]
    states=[(done,())]
    for op in operations:
        cursor=op.table.cursor()
        primitive=op.table.primitive()
        mask=0
        for j in range(op.n):
            if j:
                start=done+(TableOp(op.table,op.n,mask),CursorOp(cursor,1-j))
                for i,a in enumerate(cursor[::-1],1):
                    word.append(a)
                    states.append((start,cursor[::-1][:i]))
            before=done+(TableOp(op.table,op.n,mask),CursorOp(cursor,-j))
            leaf=primitive if op.z>>j&1 else (0,)*len(primitive)
            for i,a in enumerate(leaf,1):
                word.append(a)
                states.append((before,leaf[:i]))
            if op.z>>j&1:
                mask^=1<<j
            states[-1]=(done+(TableOp(op.table,op.n,mask),CursorOp(cursor,-j)),())
        for remaining in range(op.n-1,0,-1):
            before=done+(op,CursorOp(cursor,-remaining))
            for i,a in enumerate(cursor,1):
                word.append(a)
                states.append((before,cursor[:i]))
        done=done+(op,)
        states[-1]=(done,())
    for i in range(pad):
        word.append(0)
        states.append((done,(0,) if i%2==0 else ()))
    return tuple(word),states


def apply_ops(s,ops,p,inverse=False):
    sequence=ops if inverse else reversed(ops)
    for op in sequence:
        p=op.apply(s,p,inverse=inverse)
    return p


class Comparator:
    def __init__(self,s):
        self.s=s
        self.probes=tuple(tuple(1<<(i+(s if t==h else 0)) if t==h else 1
                                for t in range(6)) for h in range(6) for i in range(s))

    def equal(self,left,right):
        left_ops,u=left
        right_ops,v=right
        # Common left prefix cancels literally before bounding comparison degree.
        first=0
        while first<min(len(left_ops),len(right_ops)) and left_ops[first]==right_ops[first]:
            first+=1
        la,rb=left_ops[first:],right_ops[first:]
        delta=c.short.cancel(u+v[::-1])
        if not la and not rb:
            return c.short.identity(self.s,delta)
        def target(p):
            return apply_ops(self.s,la,apply_ops(self.s,rb,p),True)
        if any(c.apply_point(self.s,delta,p)!=target(p) for p in self.probes):
            return False
        bound=1
        for op in la+rb:
            bound*=op.degree()
        return degree.equal(self.s,delta,target,bound)


def paired_source(s,z,n,table,bits=randbits):
    """Two closed rows visiting the same possibly nonzero dense action."""
    if (n<1 or n>s or z<0 or z.bit_length()>n or 4*table.cost(n)>36*s):
        raise ValueError("boundary charge must fit four native banks")
    samples=[]
    for _ in range(2):
        a,b=bits(n),bits(n)
        ops=tuple(TableOp(table,n,m) for m in (a,a^z,b,b^z))
        samples.append(prefix_descriptors(s,ops,36*s-4*table.cost(n)))
    rows,ends,names=mark.joint_current(samples,Comparator(s).equal)
    midpoint=2*table.cost(n)
    root=names[0][midpoint]
    if ends!=(0,0) or root!=names[1][midpoint]:
        raise ArithmeticError("inconsistent marked dense intersection")
    return mark.canonical_joint(rows,ends,root)


def sample(s,bits=randbits):
    """A strict one-word pointwise sampler, with finite small-s mixed fallback."""
    if s<15:
        raise ValueError("s must be at least 15")
    table=Bank(0,1,2)
    n=(36*s+48)//976
    if n<1:
        w=lit.batched(0,0,1)
        return w+(0,)*(36*s-len(w))
    z=bits(n)
    rows,ends,mark_vertex=paired_source(s,z,n,table,bits)
    return lit.euler_word(lit.canonical(0,rows[0]),s,bits)
