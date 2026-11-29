"""Unmarked K144 graphical-current cells with honest unequal literal counts."""
from itertools import product
from math import comb, isqrt
from secrets import randbits

from clock_fiber_v1 import weight_word, weighted_rank
from grid_incidence_v1 import GRIDS, GridTemplate, moves


class TwoMarkArms:
    counts = (144,2)

    def unrank(self, active, rank):
        if not 0 <= rank < self.counts[active]:
            raise ValueError("arm rank out of range")
        if active:
            return ((9,41),(41,9))[rank]
        return (rank,rank)


class CompleteArms:
    """Streaming complete native dictionaries. The 234-literal default is impractical."""
    def __init__(self, s, length=234):
        from erased_near_v2 import short_identity
        self.identity = short_identity
        self.s = s
        self.length = length
        guard = sum((g.mixed_control() for g in GRIDS), ())
        self.active = guard+(41,9)+guard[::-1]
        if length<len(self.active) or length%2:
            raise ValueError("insufficient even cell")
        sizes=[0,0]
        for _,b in self.words():
            sizes[b]+=1
        self.counts=tuple(sizes)
        if not 0<self.counts[1]<=self.counts[0]:
            raise ArithmeticError("invalid even-length heat")

    def words(self):
        for w in product(range(144),repeat=self.length):
            if self.identity(self.s,w):
                yield w,0
            elif self.identity(self.s,w+self.active[::-1]):
                yield w,1

    def unrank(self, active, rank):
        if not 0<=rank<self.counts[active]:
            raise ValueError("arm rank out of range")
        for w,b in self.words():
            if b==active:
                if not rank:
                    return w
                rank-=1
        raise ArithmeticError("missing native label")


def exact_small(columns, counts, security, bits):
    """Small vertex sets admit direct exact weighted syndrome DP."""
    layers=[{} for _ in columns]+[{0:1}]
    for i in reversed(range(len(columns))):
        z,o=counts[i]
        row=layers[i]
        for s,n in layers[i+1].items():
            row[s]=row.get(s,0)+z*n
            v=s^columns[i]
            row[v]=row.get(v,0)+o*n
    rank=weighted_rank(layers[0][0],security,bits)
    mask=state=0
    for i,col in enumerate(columns):
        rest=layers[i+1]
        stay=counts[i][0]*rest.get(state,0)
        if rank>=stay:
            rank-=stay
            state^=col
            mask|=1<<i
        rank%=rest[state]
    return mask


def worm_step(columns, counts, mask, boundary, bits):
    if not bits(1):
        return mask,boundary
    i=bits((len(columns)-1).bit_length())
    if i>=len(columns):
        return mask,boundary
    other=boundary^columns[i]
    if other.bit_count()>2:
        return mask,boundary
    z,o=counts[i]
    limit=z if mask>>i&1 else o
    if bits((z-1).bit_length())<limit:
        return mask^(1<<i),other
    return mask,boundary


def even_mask(columns, counts, vertices, security, bits=randbits):
    if not columns:
        return 0
    if vertices<=12:
        return exact_small(columns,counts,security,bits)
    edges=len(columns)
    defect2=1+comb(vertices,2)
    defect4=defect2+comb(vertices,4)
    gap_inverse=16*edges*edges*defect4
    rounds=gap_inverse*(security+edges+defect2.bit_length()+6)
    for _ in range(2*defect2*(security+1)):
        mask=boundary=0
        for _ in range(rounds):
            mask,boundary=worm_step(columns,counts,mask,boundary,bits)
        if not boundary:
            return mask
    return 0


def forest_indices(table):
    dependent={mask.bit_length()-1 for mask in table.kernel}
    return [i for i in range(len(table.edges)) if i not in dependent]


def first_row_mask(mask, edge_count):
    return sum((((mask>>(2*i))^(mask>>(2*i+1)))&1)<<i for i in range(edge_count))


def flags(table, mask):
    half=2*len(table.edges)
    return [i for i in forest_indices(table)
            if ((mask>>(2*i))^(mask>>(half+2*i)))&1]


def program(table, mask, payload, width):
    selected=flags(table,mask)[:width]
    if len(selected)<width:
        return mask
    half=2*len(table.edges)
    coords=table.lift(table.syndrome(first_row_mask(mask,len(table.edges))),0)
    for j,i in enumerate(selected):
        if ((coords>>i)^(payload>>j))&1:
            mask^=(1<<(2*i))|(1<<(half+2*i))
    return mask


def payload_size(forest, counts):
    z,o=counts
    slots=forest*o*o//(4*z*z)
    return (isqrt(1+8*slots)-1)//4


def emit(table, mask, arms, security, bits, guarded):
    out=[]
    drives=sum((g.drives() for g in GRIDS),())
    guard=sum((g.mixed_control() for g in GRIDS),()) if guarded else ()
    i=0
    for _ in range(2):
        last=(0,0,0,0)
        for edge in table.edges:
            out.extend(moves(drives,last,edge))
            last=edge
            out.extend(guard)
            for _ in range(2):
                b=(mask>>i)&1
                out.extend(arms.unrank(b,weighted_rank(arms.counts[b],security,bits)))
                i+=1
            out.extend(guard[::-1])
        out.extend(moves(drives,last,(0,0,0,0)))
    return tuple(out)


def chart(s, full=False):
    if s<15:
        raise ValueError("M1 starts at s=15")
    guarded=not full or 36*s<936
    divisor=4000 if guarded else 6000
    table=GridTemplate(max(1,isqrt(36*s//divisor)))
    arms=TwoMarkArms() if guarded else CompleteArms(s)
    return table,arms,guarded


def lift(s, matrix, syndrome, bits=randbits, full=False):
    table,arms,guarded=chart(s,full)
    d=payload_size(len(table.pivots),arms.counts)
    if len(matrix)!=d or any(not 0<=i<1<<(2*d) for i in matrix) or not 0<=syndrome<1<<d:
        raise ValueError("invalid DSD input")
    cols=[col for _ in range(2) for col in table.columns for _ in range(2)]
    mask=even_mask(cols,[arms.counts]*len(cols),2*table.r*table.r,18*s,bits)
    payload=sum(x<<(2*d*i) for i,x in enumerate(matrix))|(syndrome<<(2*d*d))
    adjusted=program(table,mask,payload,2*d*d+d)
    w=emit(table,adjusted,arms,18*s,bits,guarded)
    if len(w)>36*s or (36*s-len(w))%2:
        raise ArithmeticError("incorrect native length")
    return w+(0,)*(36*s-len(w))


def sample(s, bits=randbits, planted=True):
    if s<15:
        raise ValueError("M1 starts at s=15")
    r=max(1,isqrt(36*s//4000))
    d=payload_size(2*r*r-1,TwoMarkArms.counts)
    matrix=tuple(bits(2*d) for _ in range(d))
    if planted:
        h=d//8
        e=weight_word(2*d,h,weighted_rank(comb(2*d,h),18*s,bits))
        y=sum(((x&e).bit_count()%2)<<i for i,x in enumerate(matrix))
    else:
        y=bits(d)
    return lift(s,matrix,y,bits)
