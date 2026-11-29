"""Rotated 30-pair physical bank traces and exact column-comparable marked source."""
from functools import lru_cache
from secrets import randbits
import hybrid_source_v2 as hybrid
import correction_v1 as corr
import intertwining_v1 as it
import marked_transport_v2 as inverse

lit,c,short=it.lit,it.c,it.short
ZERO=(0,)*6


def drive(h):
    return (lit.ID[h,0,2,"B"],lit.ID[h,2,0,"I"])


def pulse(h,t):
    return lit.comm(lit.shear(h,0,1,(("B",("A","B")),(("G","B"),"A"))),
                    lit.shear(t,0,1,("B","A")))


def signs(h):
    return {v:1 if i%2==0 else -1 for i,v in enumerate(x for x in range(6) if x!=h)}


def reverse_bits(z,k):
    return sum(((z>>i)&1)<<(k-1-i) for i in range(k))


@lru_cache(maxsize=None)
def vector(s,power):
    a,b=1,0
    mask=(1<<s)-1
    def B(v):
        return (v>>1)|((v&1)<<(s-1))
    for _ in range(abs(power)):
        if power>0:
            b^=a
            a^=B(b)
        else:
            a^=B(b)
            b^=a
    return (a&mask)|((b&mask)<<(2*s))


def update(groups,h,t,z):
    if not z:
        return groups
    old=groups[-1][1] if groups and groups[-1][0]==h else ZERO
    prefix=groups[:-1] if old!=ZERO else groups
    new=old[:t]+(old[t]^z,)+old[t+1:]
    return prefix+((h,new),) if new!=ZERO else prefix


def join(g,h):
    for axis,masks in h:
        for t,z in enumerate(masks):
            g=update(g,axis,t,z)
    return g


def trace_bank(k,h,t,mask,previous=()):
    n=1<<k
    if mask<0 or mask.bit_length()>n or h==t:
        raise ValueError("bad native rotated table")
    cursor=drive(h)
    edges=(drive(t),drive(t)+lit.shear(t,0,1,("B","A")))
    out=[]
    groups=previous
    power=0
    tail=()
    index=0
    states=[(groups,h,power,tail)]
    def emit(a):
        nonlocal tail
        tail=tail[:-1] if tail and tail[-1]==a else tail+(a,)
        out.append(a)
        states.append((groups,h,power,tail))
    def shift(step):
        nonlocal tail,power
        saved=tail
        for a in (cursor if step>0 else cursor[::-1]):
            emit(a)
        power+=step
        tail=saved
        states[-1]=(groups,h,power,tail)
    def tour(level,b):
        nonlocal index,groups,tail
        if level==k:
            if index:
                shift(1)
            saved=tail
            active=(mask>>b)&1
            for a in (pulse(h,t) if active else (0,)*88):
                emit(a)
            if active:
                groups=update(groups,h,t,1<<b)
            tail=saved
            states[-1]=(groups,h,power,tail)
            index+=1
            return
        for bit,edge in enumerate(edges):
            for a in edge[::-1]:
                emit(a)
            tour(level+1,b|(bit<<level))
            for a in edge:
                emit(a)
    tour(0,0)
    for _ in range(n-1):
        shift(-1)
    if len(out)!=108*n-20 or power or tail:
        raise ArithmeticError("unclosed native rotated traversal")
    return tuple(out),states


def signed_add(f,s,acc,row,sign):
    if sign>0:
        return short.add_mod(f,s,acc,row)
    shift=[-1]*s
    shift[0]=1
    return short.add_mod(f,s,short.add_mod(f,s,acc,[-b for b in row]),shift)


def table_narrow(f,s,k,h,t,z,fields,offset=0):
    sig=signs(h)
    sign=sig[t]
    # target = -sign*C + 1[sign<0], with C=sum_{v!=h,t} sig[v]*(x_v-1).
    const=int(sign<0)+sum(sign*sign_v for v,sign_v in sig.items() if v!=t)
    target=[1 if (const>>i)&1 else -1 for i in range(s)]
    for v,sign_v in sig.items():
        if v!=t:
            target=signed_add(f,s,target,fields[v][:s],-sign*sign_v)
    plane=it.literal_path(f,s,drive(t)*k,fields)[t][:s]
    diff=[f.xor(i,a,b) for i,(a,b) in enumerate(zip(plane,target))]
    enabled=f.both(s-1,-short.any_bits(f,s,diff[1:s-k]),-target[0])
    enabled=f.both(s-1,enabled,fields[h][s])
    enabled=f.both(s-1,enabled,fields[t][s])
    keys=it.high_keys(s,k)
    vecs=[vector(s,reverse_bits(b,k)+offset) if z>>b&1 else 0 for b in range(1<<k)]
    result=[r.copy() for r in fields]
    for i in (*range(s),*range(2*s,3*s)):
        if not any((v>>i)&1 for v in vecs):
            continue
        lookup=f.var(i%s)
        for key,v in zip(keys,vecs):
            miss=[-x if (key>>p)&1 else x for p,x in enumerate(diff[s-k:])]
            f.require(*miss,lookup if (v>>i)&1 else -lookup)
        result[h][i]=f.xor(i%s,result[h][i],f.both(i%s,enabled,lookup))
    return result


def table_point(s,k,h,t,z,p,offset=0):
    if 0 in p or not(z and p[h]>>s&1 and p[t]>>s&1):
        return p
    sig=signs(h)
    sign=sig[t]
    mask=(1<<s)-1
    target=(-sign*sum(v*(p[i]-1) for i,v in sig.items() if i!=t)+int(sign<0))&mask
    diff=(c.apply_point(s,drive(t)*k,p)[t]&mask)^target
    if target&1 or diff&(((1<<(s-k))-1)^1):
        return p
    b=it.high_keys(s,k).index(diff>>(s-k))
    if not(z>>b&1):
        return p
    new=list(p)
    new[h]^=vector(s,reverse_bits(b,k)+offset)
    return tuple(new)


def apply_state(s,k,state,p):
    groups,h,power,tail=state
    p=c.apply_point(s,tail,p)
    if power:
        p=c.apply_point(s,drive(h)*power,p)
    for axis,masks in reversed(groups):
        for t,z in enumerate(masks):
            if z:
                p=table_point(s,k,axis,t,z,p)
    return p


class Comparator:
    def __init__(self,s,k):
        self.s,self.k=s,k
        self.probes=[tuple(1<<s if h in pair else 1 for h in range(6))
                     for pair in ((0,5),(0,1),(1,4),(2,3),(2,5))]

    @lru_cache(maxsize=None)
    def equal(self,left,right):
        s,k=self.s,self.k
        A,h,j,u=left
        B,t,l,v=right
        if left==right:
            return True
        delta=short.cancel(u+v[::-1])
        difference=join(tuple(reversed(A)),B)
        if h==t and j==l and not difference:
            return short.identity(s,delta)
        for p in self.probes:
            if apply_state(s,k,left,p)!=apply_state(s,k,right,p):
                return False
        if h==t and all(axis==h for axis,group in difference):
            if abs(l-j)>len(delta) and s>15+len(delta):
                return False
            right_drive=drive(h)*(l-j) if l>=j else drive(h)[::-1]*(j-l)
            left_drive=()
            offset=-j
        else:
            if h!=t and max(j,l)>len(delta) and s>15+len(delta):
                return False
            if h==t and max(j,l)>len(delta)+15:
                raise ArithmeticError("long same-axis cursor outside its target chart")
            right_drive=drive(t)*l if l else ()
            left_drive=drive(h)[::-1]*j if j else ()
            offset=0
        f=short.Formula()
        args=corr.initial(f,s)
        rhs=it.literal_path(f,s,right_drive,args)
        for axis,masks in reversed(difference):
            for a,z in enumerate(masks):
                if z:
                    rhs=table_narrow(f,s,k,axis,a,z,rhs,offset)
        rhs=it.literal_path(f,s,left_drive,rhs)
        corr.any_difference(f,s,it.literal_path(f,s,delta,args),rhs)
        return not short.satisfiable(f)


def row(s,k,H,parity,bits):
    groups=()
    states=[((),None,0,())]
    w=[]
    for h in (*range(6),*reversed(range(6))):
        for t in range(6):
            if h==t:
                continue
            mask=bits(1<<k)
            for q in (mask,mask^H[h,t]):
                word,desc=trace_bank(k,h,t,q,groups)
                w.extend(word)
                states.extend(desc[1:])
                groups=states[-1][0]
        if len(w)==60*(108*(1<<k)-20):
            mid=len(w)
    if groups:
        raise ArithmeticError("target-phase traversal failed to close symbolically")
    # The 720 sites are appended at root; previous marks keep their indices.
    menu=am_short()
    tail=tuple(a for i in range(144) if parity>>i&1 for a in menu[i])
    tail+=(0,)*(36*s-len(w)-len(tail))
    pos=0
    for i in range(144):
        if (parity>>i)&1:
            for j,a in enumerate(menu[i],1):
                w.append(a)
                states.append(((),None,0,menu[i][:j] if j<5 else ()))
            pos+=5
    for i in range(len(tail)-pos):
        w.append(0)
        states.append(((),None,0,(0,) if i%2==0 else ()))
    return (tuple(w),states),mid


@lru_cache(maxsize=1)
def am_short():
    import owner_voltage_v1
    return owner_voltage_v1.short_menu()


def source(s,bits=randbits):
    budget=(36*s-720+120*20)//(120*108)
    if budget<1:
        w=lit.batched(0,0,1)
        graph=lit.polygon(w+(0,)*(36*s-len(w)))
        return (graph,graph),(0,0),0
    k=budget.bit_length()-1
    n=1<<k
    H={(h,t):((1<<((n+1)//2))-1)|(bits(n//2)<<((n+1)//2))
       for h in range(6) for t in range(6) if h!=t}
    items=[]
    for _ in range(2):
        p=bits(143)
        p|=(p.bit_count()%2)<<143
        items.append(row(s,k,H,p,bits))
    return hybrid.fold_traces([i[0] for i in items],[i[1] for i in items],Comparator(s,k).equal)


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    return inverse.decode(s,lambda:source(s,bits),bits)
