"""Six simultaneous native cyclic-ring windings plus an F-neutralized clock source."""
from math import comb,isqrt
from secrets import randbits
import clock_parity_002 as raw
import clock_shuffle_001 as clock
import flag_bank_001 as lamp
import structural_001 as kernel
import syndrome_001 as dsd


def aligned_laurent(poly,n):
    if not poly:
        return 0
    return lamp.ring.laurent_bits(poly) << (n-(poly.bit_length()-1))


def fast_sweep(h,i,j,poly):
    if poly<0:
        raise ValueError("negative coefficient polynomial")
    if not poly:
        return ()
    even=odd=0
    for k in range(poly.bit_length()):
        if (poly>>k)&1:
            if k%2:
                odd|=1<<(k//2)
            else:
                even|=1<<(k//2)
    n=max(even.bit_length(),odd.bit_length())-1
    v=aligned_laurent(even,n)
    w=aligned_laurent(odd,n)
    k=3-i-j
    p=kernel.INDEX
    forward=(p[h,i,k,"B"],p[h,k,i,"B"])
    reverse=forward[::-1]
    result=list(reverse*n)
    for z in range(2*n+1):
        if v>>z&1:
            result.append(p[h,i,j,"I"])
        if w>>z&1:
            result.append(p[h,i,j,"B"])
        if z<2*n:
            result.extend(forward)
    result.extend(reverse*n)
    return tuple(result)


def frame(u,v):
    if (u,v) not in lamp.FLAGS:
        raise ValueError("a nonzero orthogonal flag is required")
    queue=[(1,2,())]
    seen={(1,2)}
    for a,b,path in queue:
        if (a,b)==(u,v):
            return path
        for i in range(3):
            for j in range(3):
                if i==j:
                    continue
                pair=lamp.elementary(i,j,a),lamp.elementary(i,j,b,True)
                if pair not in seen:
                    seen.add(pair)
                    queue.append(pair+(((i,j),)+path,))
    raise AssertionError("unreachable rank-one flag")


def six(s,choices):
    if s<15 or len(choices)!=6:
        raise ValueError("six actual-axis jet instructions required")
    g=kernel.INDEX[0,1,2,"G"]
    out=[g]
    for h,(u,v,a,b) in enumerate(choices):
        if a not in (0,1) or b not in (0,1):
            raise ValueError("two binary jet coefficients required")
        route=tuple(kernel.INDEX[h,i,j,"I"] for i,j in frame(u,v))
        if not (a or b):
            continue
        poly=((1<<s)|1)*(a+2*b)
        # Multiplication here has no overlapping bits for s>=15 and a,b in {0,1}.
        w=route+fast_sweep(h,0,1,poly)+route[::-1]
        if b:
            w+=kernel.menu_b(h,0,2)
        if len(w)%2:
            x,y=kernel.INDEX[h,0,1,"I"],kernel.INDEX[h,1,2,"I"]
            w+=(x,y,x,y,kernel.INDEX[h,0,2,"I"])
        out.extend(w)
    out.append(g)
    return tuple(out)


def parameters(s):
    if s<15:
        raise ValueError("s>=15 required")
    r=s//500
    k=isqrt((r>>12)//3)
    return r,k


def raw_shuffles(r,s,bits):
    def one():
        arr=[h for h in range(6) for _ in range(r)]
        for i in range(len(arr)-1,0,-1):
            j=kernel.bounded(i+1,s,bits)
            arr[i],arr[j]=arr[j],arr[i]
        return tuple(arr)
    return one()+one()+tuple(j if bits(1) else -1 for j in range(6))


def witness(s,rows,y,choices,bits=randbits):
    r,k=parameters(s)
    if len(rows)!=k or not 0<=y<1<<k or any(not 0<=u<1<<(2*k) for u in rows):
        raise ValueError("malformed DSD input")
    width=2*k*k+k
    if width:
        chart=raw.Decorated(r,6)
        val=y
        for row in reversed(rows):
            val=(val<<(2*k))|row
        lo=val*chart.total>>width
        hi=(val+1)*chart.total>>width
        if lo==hi:
            return ()
        seq=chart.unrank(lo+kernel.bounded(hi-lo,s,bits))
    else:
        seq=raw_shuffles(r,s,bits)
    banks=tuple(tuple(bits(1) for _ in range(r)) for h in range(6))
    body=[]
    for mode in range(2):
        counts=[0]*6
        for h in seq[mode*6*r:(mode+1)*6*r]:
            i=r-1-counts[h] if mode else counts[h]
            w=clock.clock(s,h,banks[h][i])
            body.extend(w[::-1] if mode else w)
            counts[h]+=1
    for h in seq[12*r:]:
        if h>=0:
            body.extend(raw.parity_tail(h))
    shell=six(s,choices)
    extra=lamp.full_bank(bits)
    t=2*max(1,(s.bit_length()-1)//8)
    out=[]
    for i in range(0,len(body),4*t):
        out.extend(body[i:i+4*t])
        out.extend(lamp.guard_cell(s,t,bits))
    out.extend(shell)
    out.extend(extra)
    if len(out)>36*s:
        # Finite-only capacity branch. Each retained component is genuinely true.
        out=list(shell) if len(shell)<=36*s else []
    if len(out)%2:
        raise AssertionError("odd six-winding budget")
    return tuple(out)


def sample(s,choices,bits=randbits,planted=True):
    r,k=parameters(s)
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(rows,e)
    else:
        y=bits(k)
    w=witness(s,rows,y,choices,bits)
    return w+(0,)*(36*s-len(w))
