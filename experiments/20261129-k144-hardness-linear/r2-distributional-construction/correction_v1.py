"""Certified local correction for a sparse / polynomial / sparse semantic sandwich."""
from itertools import combinations,product
from secrets import randbits
import degree_compare_v1 as degree
import intertwining_v1 as it

short,c=it.short,it.c


def initial(f,s,pins=None):
    fields=[[f.var(i%s) for i in range(3*s)] for h in range(6)]
    if pins is None:
        for row in fields:
            f.require(short.any_bits(f,s,row))
    else:
        for h,pin in enumerate(pins):
            f.require(fields[h][pin])
    return fields


def shifted(fields,s,x):
    return [[-v if (x>>(3*h*s+i))&1 else v for i,v in enumerate(row)]
            for h,row in enumerate(fields)]


def guarded_literal(f,s,word,fields):
    valid=1
    for row in fields:
        valid=f.both(s-1,valid,short.any_bits(f,s,row))
    moved=it.literal_path(f,s,word,fields)
    result=[]
    for row,end in zip(fields,moved):
        out=[]
        for i,(a,b) in enumerate(zip(row,end)):
            diff=f.xor(i%s,a,b)
            out.append(f.xor(i%s,a,f.both(i%s,valid,diff)))
        result.append(out)
    return result


def xor_fields(f,s,rows):
    acc=[[-1]*(3*s) for h in range(6)]
    for item in rows:
        for h,row in enumerate(item):
            for i,b in enumerate(row):
                acc[h][i]=f.xor(i%s,acc[h][i],b)
    return acc


def majority_bit(f,col,bits):
    # Constant number of replicas for fixed degree/error exponents.
    need=len(bits)//2+1
    threshold=[1]+[-1]*need
    for b in bits:
        old=threshold
        threshold=[1]
        for i in range(1,need+1):
            both=f.both(col,b,old[i-1])
            threshold.append(-f.both(col,-old[i],-both))
    return threshold[need]


def offsets(directions):
    sums=[0]
    for v in directions:
        sums.extend([a^v for a in sums])
    return tuple(sums[1:])


class Decoder:
    def __init__(self,s,word,degree_bound,replicas,bits=randbits):
        if replicas<=0 or replicas%2==0:
            raise ValueError("positive odd number of correction cubes required")
        self.s,self.word=s,tuple(word)
        self.offsets=tuple(offsets(tuple(bits(18*s) for i in range(degree_bound+1)))
                           for _ in range(replicas))

    def evaluate(self,p):
        s=self.s
        x=degree.packed(s,p)
        sums=[]
        for shifts in self.offsets:
            acc=0
            for shift in shifts:
                q=degree.unpack(s,x^shift)
                acc^=degree.packed(s,c.apply_point(s,self.word,q))
            sums.append(acc)
        majority=sum(int(sum(v>>j&1 for v in sums)>len(sums)//2)<<j for j in range(18*s))
        return degree.unpack(s,majority)

    def narrow(self,f,fields):
        s=self.s
        evaluations=[]
        for shifts in self.offsets:
            evaluations.append(xor_fields(f,s,(guarded_literal(f,s,self.word,shifted(fields,s,v))
                                                for v in shifts)))
        return [[majority_bit(f,i%s,[v[h][i] for v in evaluations])
                 for i in range(3*s)] for h in range(6)]


def any_difference(f,s,left,right):
    vals=[f.xor(i%s,a,b) for row,new in zip(left,right) for i,(a,b) in enumerate(zip(row,new))]
    f.require(short.any_bits(f,s,vals))


def certify_decoder(decoder,target,d):
    s=decoder.s
    for pins in product(range(3*s),repeat=6):
        base=degree.cube_origin(s,pins)
        free=tuple(i for i in range(18*s) if not (base>>i&1))
        for size in range(min(d,len(free))+1):
            for subset in combinations(free,size):
                x=base
                for bit in subset:
                    x^=1<<bit
                p=degree.unpack(s,x)
                if decoder.evaluate(p)!=target(p):
                    return False
        for subset in combinations(free,d+1):
            f=short.Formula()
            fields=initial(f,s,pins)
            masks=(0,*offsets(tuple(1<<i for i in subset)))
            total=xor_fields(f,s,(decoder.narrow(f,shifted(fields,s,w)) for w in masks))
            f.require(short.any_bits(f,s,[b for row in total for b in row]))
            if short.satisfiable(f):
                return False
    return True


def certified(s,word,left_sparse,dense,right_sparse,d,effect_bits=1,security_bits=20,bits=randbits):
    """effect_bits is positive integer B such that each sparse mass <=2^(-s/B).

    security_bits gives desired exponential fallback 2^(-security_bits*s) for
    all sufficiently large s, with absolute d and B. The checks stay exact
    on every tape, including at small s where the asymptotic confidence need
    not apply. left_sparse and right_sparse expose narrow(f,s,fields) methods.
    """
    B=effect_bits
    if type(B) is not int or B<1 or security_bits<1:
        raise ValueError("positive security parameters required")
    replicas=4*B*(19+security_bits)+1
    decoder=Decoder(s,word,d,replicas,bits)
    if not certify_decoder(decoder,dense,d):
        return False
    f=short.Formula()
    fields=initial(f,s)
    rhs=left_sparse.narrow(f,s,decoder.narrow(f,right_sparse.narrow(f,s,fields)))
    lhs=it.literal_path(f,s,word,fields)
    any_difference(f,s,lhs,rhs)
    return not short.satisfiable(f)
