"""Optional native voltage tokens and bounded-ambiguity owner normalization."""
from functools import lru_cache
from itertools import combinations,product
from math import comb
from pathlib import Path
from secrets import randbits
import sys
import carry_bank_v1 as bank
import currents_v1 as lit

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"r1-established-reduction"))
import quotient_001 as quotient


def short_menu():
    result=[]
    for a,(h,i,j,coef) in enumerate(lit.SYMBOLS):
        k=3-i-j
        x,y=lit.ID[h,i,k,coef],lit.ID[h,k,j,"I"]
        result.append((x,y,x,y,a))
    return tuple(result)


@lru_cache(maxsize=None)
def partitions(colors):
    """All monochromatic noncrossing partitions, Catalan-bounded enumeration."""
    m=len(colors)
    if not m:
        return ((),)
    same=[i for i in range(1,m) if colors[i]==colors[0]]
    result=[]
    for size in range(len(same)+1):
        for chosen in combinations(same,size):
            block=(0,)+chosen
            limits=block+(m,)
            segments=[(p+1,q) for p,q in zip(block,limits[1:])]
            options=[partitions(colors[i:j]) for i,j in segments]
            for nested in product(*options):
                shifted=tuple(tuple(a+i for a in b) for (i,j),part in zip(segments,nested)
                              for b in part)
                result.append((block,)+shifted)
    return tuple(result)


def composition_count(total,parts):
    return comb(total+parts-1,parts-1)


def composition(total,parts,rank):
    result=[]
    while parts>1:
        for j in range(total+1):
            count=composition_count(total-j,parts-1)
            if rank<count:
                break
            rank-=count
        else:
            raise ArithmeticError("bad composition rank")
        result.append(j)
        total-=j
        parts-=1
    return tuple(result+[total])


class NativeTokens:
    def __init__(self,s,n):
        if n<1 or n&(n-1) or n>s:
            raise ValueError("native bank rank must be dyadic and at most s")
        self.s,self.n=s,n
        self.k=n.bit_length()-1
        self.menu=short_menu()
        # Both delimiter letters are no-B, distinct, and absent from h=0,t=5
        # bank interiors, though separation of candidate starts only needs d!=a.
        key=lit.ID[3,0,1,"G"]
        filler=lit.ID[4,0,1,"I"]
        self.delimiter=(key,)+(filler,)*(2*n)+(key,)
        self.large_length=len(self.delimiter)+104*n-16
        self.short_length=5
        base=bank.bank(self.k,0)
        basis=[]
        for bit in range(n):
            changed=bank.bank(self.k,1<<bit)
            site=next(j for j,(a,b) in enumerate(zip(base,changed)) if a!=b)
            basis.append((site,base[site]))
        self.addresses=tuple(basis)

    def large(self,z):
        return self.delimiter+bank.bank(self.k,z)

    def read_large(self,word):
        if len(word)!=self.large_length or word[:len(self.delimiter)]!=self.delimiter:
            return None
        body=word[len(self.delimiter):]
        z=sum(int(body[site]!=base)<<i for i,(site,base) in enumerate(self.addresses))
        return z if self.large(z)==word else None


class Domain:
    def __init__(self,space,fiber,tokens,m,small_cap=144):
        self.space,self.fiber,self.tokens,self.m=space,fiber,tokens,m
        self.small_cap=small_cap
        self.r=fiber.counts(())
        self.menu_index={w:i for i,w in enumerate(tokens.menu)}
        self.types=[]
        self.total=0
        for big in range(m//tokens.large_length+1):
            bound=min(small_cap,(m-big*tokens.large_length)//tokens.short_length)
            for small in range(bound+1):
                count=big+small
                colors=tuple(i%2 for i in range(2*count+1))
                for starts in combinations(range(count),big):
                    bb=set(starts)
                    kinds=tuple(i in bb for i in range(count))
                    for partition in partitions(colors):
                        size=self.weight(kinds,partition)
                        if size:
                            self.types.append((kinds,partition,size))
                            self.total+=size

    @lru_cache(maxsize=None)
    def gap_dp(self,sizes,length):
        if not sizes:
            return int(length==0)
        return sum(composition_count(j,sizes[0])*self.r[j]*self.gap_dp(sizes[1:],length-j)
                   for j in range(length+1))

    def unpack_type(self,kinds,partition):
        qblocks=tuple(tuple(i//2 for i in b) for b in partition if b[0]%2==0)
        eblocks=tuple(tuple(i//2 for i in b) for b in partition if b[0]%2)
        free=sum(max(0,sum(kinds[i] for i in block)-1) for block in eblocks)
        rest=self.m-sum(self.tokens.large_length if b else self.tokens.short_length for b in kinds)
        return qblocks,eblocks,free,rest

    def weight(self,kinds,partition):
        q,e,free,rest=self.unpack_type(kinds,partition)
        return ((1<<(free*self.tokens.n))*len(self.tokens.menu)**kinds.count(False)
                *self.gap_dp(tuple(map(len,q)),rest))

    def draw(self,rank):
        if not 0<=rank<self.total:
            raise ValueError("representation rank outside range")
        for kinds,partition,count in self.types:
            if rank<count:
                break
            rank-=count
        qgroups,egroups,free,rest=self.unpack_type(kinds,partition)
        atoms=[None]*len(kinds)
        for group in egroups:
            live=[i for i in group if kinds[i]]
            xor=0
            for i in live[:-1]:
                rank,z=divmod(rank,1<<self.tokens.n)
                atoms[i]=self.tokens.large(z)
                xor^=z
            if live:
                atoms[live[-1]]=self.tokens.large(xor)
        for i,big in enumerate(kinds):
            if not big:
                rank,k=divmod(rank,len(self.tokens.menu))
                atoms[i]=self.tokens.menu[k]
        sizes=tuple(map(len,qgroups))
        gaps=[None]*(len(kinds)+1)
        for i,group in enumerate(qgroups):
            r=len(group)
            for ell in range(rest+1):
                following=self.gap_dp(sizes[i+1:],rest-ell)
                comps=composition_count(ell,r)
                block_size=self.r[ell]*comps*following
                if rank<block_size:
                    local,rank=divmod(rank,following)
                    w_rank,l_rank=divmod(local,comps)
                    word=self.fiber.unrank((),ell,w_rank)
                    end=0
                    for target,ln in zip(group,composition(ell,r,l_rank)):
                        gaps[target]=word[end:end+ln]
                        end+=ln
                    rest-=ell
                    break
                rank-=block_size
            else:
                raise ArithmeticError("unranking of grouped gaps failed")
        result=[]
        for gap,atom in zip(gaps,atoms):
            result.extend(gap)
            result.extend(atom)
        result.extend(gaps[-1])
        return tuple(result)

    def choices(self,word):
        large=[]
        small=[]
        for i in range(self.m):
            word_big=word[i:i+self.tokens.large_length]
            z=self.tokens.read_large(word_big)
            if z is not None:
                large.append((i,i+self.tokens.large_length,z,True))
            word_small=word[i:i+self.tokens.short_length]
            if word_small in self.menu_index:
                small.append((i,i+self.tokens.short_length,0,False))
        return large,small

    def multiplicity(self,word):
        if len(word)!=self.m:
            return 0
        large,small=self.choices(word)
        count=0
        for lnum in range(len(large)+1):
            for chosen in combinations(large,lnum):
                for snum in range(min(self.small_cap,len(small))+1):
                    for selected in combinations(small,snum):
                        marks=sorted(chosen+selected)
                        if any(a[1]>b[0] for a,b in zip(marks,marks[1:])):
                            continue
                        ends=[0]+[x[1] for x in marks]
                        starts=[x[0] for x in marks]+[self.m]
                        gaps=[word[i:j] for i,j in zip(ends,starts)]
                        colors=tuple(i%2 for i in range(2*len(marks)+1))
                        for partition in partitions(colors):
                            for block in partition:
                                if block[0]%2:
                                    charge=0
                                    for ix in block:
                                        charge^=marks[ix//2][2]
                                    if charge:
                                        break
                                elif self.space.value(tuple(a for ix in block for a in gaps[ix//2])):
                                    break
                            else:
                                count+=1
        return count

    def bound(self):
        # Every delimiter start needs its following long interior (given by the
        # token scheme); NativeTokens has spacing 2n+1. Toy tests may override.
        spacing=getattr(self.tokens,"spacing",2*self.tokens.n+1)
        sites=self.m//spacing+1
        b=self.m//self.tokens.large_length+self.small_cap
        return (1<<sites)*(self.m+1)**self.small_cap*4**(2*b+1)

    def sample(self,s,bits=randbits):
        B=self.bound()
        tries=2*B*(18*s+1)
        accuracy=3*18*s+tries.bit_length()+3
        for _ in range(tries):
            w=self.draw(lit.choice(self.total,accuracy,bits))
            mu=self.multiplicity(w)
            if mu<=0:
                raise ArithmeticError("generated unrepresented word")
            # Truncate the exact interval coin after a union-bound-safe cap.
            width=(mu-1).bit_length()
            for _ in range(accuracy):
                r=bits(width)
                if r<mu:
                    if r==0:
                        return w
                    break
        return (0,)*self.m


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    m=36*s
    limit=max(1,s//max(16,(s+1).bit_length()))
    n=1<<(limit.bit_length()-1)
    space=quotient.Quotient(s)
    return Domain(space,quotient.Fiber(space,m),NativeTokens(s,n),m).sample(s,bits)
