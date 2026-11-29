"""Two exact identity-word laws with a quadratic-residuosity hidden mode.

The common free prefix left by the masked repair admits a matched attack.
No setup or cryptographic key is present in the public K144 model.
"""
import secrets
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"coordinator"))
from core_fiber_v1 import inflate, reduce_word
from ring_sweep_v1 import INDEX
from formula_001 import formula_program
from residue_001 import game_input, square_cnf


def min_s(bits):
    bound=(1<<30)*(2*bits+1)**6+5
    return max(15,(bound+12)//13)


def bits_for_s(s):
    if s<15:
        raise ValueError("s must be at least 15")
    lo,hi=2,3
    while min_s(hi)<=s:
        lo,hi=hi,2*hi
    while lo+1<hi:
        mid=(lo+hi)//2
        if min_s(mid)<=s:
            lo=mid
        else:
            hi=mid
    return lo if lo>=3 else None


def choose(n,s,getbits):
    return getbits(n.bit_length()+18*s)%n


def permute(items,s,getbits):
    items=list(items)
    for i in range(len(items)-1,0,-1):
        j=choose(i+1,s,getbits)
        items[i],items[j]=items[j],items[i]
    return tuple(items)


def relation_core(s,clauses,getbits):
    rearranged=permute([permute(c,s,getbits) for c in clauses],s,getbits)
    labels,program=formula_program(rearranged)
    if len(labels)>s:
        raise ValueError("not enough read-only input bits")
    word=tuple(program.symbols())
    if len(word)%2:
        x,y,z=(INDEX[0,0,1,"I"], INDEX[0,1,2,"I"], INDEX[0,0,2,"I"])
        word+=(x,y,x,y,z)
    return reduce_word(word)


def free_mask(s,size,getbits):
    if not size:
        return ()
    result=[]
    for i in range(size):
        candidates=range(48,72) if i==size-1 else range(144)
        allowed=[a for a in candidates if not result or a!=result[-1]]
        result.append(allowed[choose(len(allowed),s,getbits)])
    return tuple(result)


def paired_formula(s,clauses,getbits=secrets.randbits,masked=True):
    n=18*s
    width=2*((36*s)//16) if masked else 0
    left=relation_core(s,clauses,getbits)
    right=relation_core(s,clauses,getbits)
    if width+max(len(left),len(right))>n:
        raise ValueError("formula payload exceeds a scheduled half")
    mask=free_mask(s,width,getbits)
    x=inflate(s,mask+left,getbits,length=n)
    y=inflate(s,mask+right,getbits,length=n)
    return x+y[::-1]


def from_challenge(s,bits,modulus,residue,getbits=secrets.randbits,masked=True):
    if s<min_s(bits):
        raise ValueError("insufficient common schedule")
    c,_=square_cnf(2*bits,modulus,residue)
    return paired_formula(s,c.clauses,getbits,masked)


def sample(s,getbits=secrets.randbits,nonresidue=True,masked=True):
    bits=bits_for_s(s)
    pair=game_input(bits,nonresidue,getbits) if bits is not None else None
    if pair is None:
        return paired_formula(s,((),),getbits,masked)
    return from_challenge(s,bits,*pair,getbits=getbits,masked=masked)
