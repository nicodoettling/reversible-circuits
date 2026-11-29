"""Goldwasser--Micali residue bits compiled into a hidden K144 work shear."""
import math
import secrets

from formula_001 import formula_program, scheduled_symbols


class BooleanCNF:
    def __init__(self):
        self.variables=0
        self.clauses=[]
        self.gates=[]

    def fresh(self):
        self.variables+=1
        return self.variables

    def pin(self,x,b):
        self.clauses.append((x if b else -x,))

    def logic(self,kind,x,y):
        v=self.fresh()
        if kind=="and":
            constraints=((-v,x),(-v,y),(v,-x,-y))
        elif kind=="or":
            constraints=((v,-x),(v,-y),(-v,x,y))
        elif kind=="xor":
            constraints=((-x,-y,-v),(x,y,-v),(x,-y,v),(-x,y,v))
        else:
            raise ValueError("unsupported Boolean operation")
        self.clauses.extend(constraints)
        self.gates.append((v,kind,x,y))
        return v

    def add(self,left,right,zero):
        carry=zero
        result=[]
        for a,b in zip(left,right):
            partial=self.logic("xor",a,b)
            result.append(self.logic("xor",partial,carry))
            direct=self.logic("and",a,b)
            indirect=self.logic("and",partial,carry)
            carry=self.logic("or",direct,indirect)
        return result

    def multiply(self,left,right,zero):
        width=len(left)+len(right)
        total=[zero]*width
        for j,b in enumerate(right):
            row=[zero]*width
            for i,a in enumerate(left):
                row[i+j]=self.logic("and",a,b)
            total=self.add(total,row,zero)
        return total


def square_cnf(bits,modulus,residue):
    if not 1<modulus<1<<bits or not 0<=residue<modulus:
        raise ValueError("bad public residue instance")
    c=BooleanCNF()
    zero=c.fresh()
    c.pin(zero,0)
    u=tuple(c.fresh() for _ in range(bits))
    quotient=tuple(c.fresh() for _ in range(bits))
    modulus_vars=tuple(c.fresh() for _ in range(bits))
    residue_vars=tuple(c.fresh() for _ in range(bits))
    for j in range(bits):
        c.pin(modulus_vars[j],(modulus>>j)&1)
        c.pin(residue_vars[j],(residue>>j)&1)
    squared=c.multiply(u,u,zero)
    product=c.multiply(quotient,modulus_vars,zero)
    other=c.add(product,(*residue_vars,*([zero]*bits)),zero)
    for a,b in zip(squared,other):
        c.clauses.extend(((-a,b),(a,-b)))
    return c,(zero,u,quotient,modulus_vars,residue_vars)


def filled_assignment(c,wires,modulus,residue,u,quotient):
    zero,us,vs,ms,zs=wires
    values={zero:0}
    for variable_bits,value in ((us,u),(vs,quotient),(ms,modulus),(zs,residue)):
        values.update((var,(value>>j)&1) for j,var in enumerate(variable_bits))
    for v,kind,a,b in c.gates:
        x,y=values[a],values[b]
        values[v]={"and":x&y,"or":x|y,"xor":x^y}[kind]
    return values


def min_s(prime_bits):
    # A common schedule permits all modulus and residue values in the same game.
    payload_bound=(1<<30)*(2*prime_bits+1)**6
    return max(15,(payload_bound+5+35)//36)


def prime_bits_for_s(s):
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


def from_challenge(s,prime_bits,modulus,residue):
    if s<min_s(prime_bits):
        raise ValueError("insufficient common schedule for this challenge width")
    matrix,_=square_cnf(2*prime_bits,modulus,residue)
    labels,program=formula_program(matrix.clauses)
    return scheduled_symbols(s,labels,program)


def probable_blum_prime(bits,excluded,getbits):
    # For candidates equal to 3 mod 4, a strong Miller--Rabin round has one
    # exponent and passes exactly on +/-1. Uniform-prime sampling is coupled
    # in the accompanying proof, while real pointwise identity only uses 3 mod 4.
    for _ in range(bits**3):
        candidate=(1<<(bits-1)) | (getbits(bits-3)<<2) | 3
        if candidate==excluded:
            continue
        for _ in range(bits):
            base=1+(getbits(2*bits)%(candidate-1))
            value=pow(base,(candidate-1)//2,candidate)
            if value not in (1,candidate-1):
                break
        else:
            return candidate
    return None


def game_input(bits,nonresidue,getbits):
    p=probable_blum_prime(bits,None,getbits)
    if p is None:
        return None
    q=probable_blum_prime(bits,p,getbits)
    if q is None:
        return None
    modulus=p*q
    for _ in range(bits):
        unit=1+getbits(3*bits)%(modulus-1)
        if math.gcd(unit,modulus)==1:
            residue=unit*unit%modulus
            return modulus,(-residue%modulus if nonresidue else residue)
    return None


def sample(s,getbits=secrets.randbits,nonresidue=True):
    bits=prime_bits_for_s(s)
    challenge=game_input(bits,nonresidue,getbits) if bits is not None else None
    if challenge is None:
        return (0 for _ in range(36*s))
    return from_challenge(s,bits,*challenge)
