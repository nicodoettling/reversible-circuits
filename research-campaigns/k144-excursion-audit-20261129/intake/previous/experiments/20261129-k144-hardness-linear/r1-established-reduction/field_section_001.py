"""A linear-size class-invariant payload in a rank-three extension-field factor."""
from functools import lru_cache
from math import isqrt
from secrets import randbits

import matrix_section_001 as marks
import mixed_voltage_001 as tower
import product_section_001 as product


def degree(s):
    if s<15:
        raise ValueError("invalid M1 parameter")
    exp=(s.bit_length()-1)-120
    return (1<<exp) if exp>=1 else 0


class Field:
    def __init__(self,n):
        if n<2 or n&(n-1):
            raise ValueError("a power-of-two field degree >=2 is required")
        self.n=n
        self.q=1<<n
        self.alpha=1<<(n//2)
        basis={}
        power=1
        for i in range(n):
            v,code=power,1<<i
            while v and v.bit_length()-1 in basis:
                old,rep=basis[v.bit_length()-1]
                v^=old
                code^=rep
            if not v:
                raise ArithmeticError("tower top failed to generate the field")
            basis[v.bit_length()-1]=(v,code)
            power=self.mul(power,self.alpha)
        self.basis=basis

    def mul(self,x,y):
        return tower.field_product(self.n,x,y)

    def invert(self,x):
        if not 0<x<self.q:
            raise ValueError("unit field element required")
        p=self.q-2
        y=1
        while p:
            if p&1:
                y=self.mul(y,x)
            x=self.mul(x,x)
            p>>=1
        return y

    def polynomial(self,x):
        if not 0<=x<self.q:
            raise ValueError("field element outside binary encoding")
        rep=0
        while x:
            row,mask=self.basis[x.bit_length()-1]
            x^=row
            rep^=mask
        return rep

    def elementary(self,i,j,c):
        if not c:
            return ()
        k=3-i-j
        # Even parity of all six independently tracked marks.
        return marks.comm(marks.cyclic(i,k,self.polynomial(c)),marks.iconstant(k,j))

    def word_left(self,word,rows):
        out=[list(row) for row in rows]
        for g in reversed(word):
            if g in (3,5):
                continue
            i,j,c=marks.MARKS[g]
            val=self.alpha if c=="B" else 1
            out[i]=[a^self.mul(val,b) for a,b in zip(out[i],out[j])]
        return tuple(tuple(row) for row in out)

    def navigate(self,rows):
        if len(rows)!=3 or any(len(row)!=3 or any(not 0<=x<self.q for x in row) for row in rows):
            raise ValueError("invalid field matrix")
        state=[list(row) for row in rows]
        word=[]
        def emit(i,j,c):
            word.extend(self.elementary(i,j,c))
        for k in range(3):
            if state[k][k]==0:
                r=next((r for r in range(k+1,3) if state[r][k]),None)
                if r is None:
                    raise ValueError("singular field matrix")
                emit(k,r,1)
                emit(r,k,1)
                emit(k,r,1)
                state[k],state[r]=state[r],state[k]
            unit=self.invert(state[k][k])
            for i in range(3):
                if i!=k and state[i][k]:
                    c=self.mul(state[i][k],unit)
                    emit(i,k,c)
                    state[i]=[a^self.mul(c,b) for a,b in zip(state[i],state[k])]
        a,b,c=(state[i][i] for i in range(3))
        if self.mul(self.mul(a,b),c)!=1:
            raise ValueError("determinant must be one")
        for i,j,u in ((0,1,a),(1,2,self.mul(a,b))):
            if u!=1:
                emit(i,j,u)
                emit(j,i,self.invert(u))
                emit(i,j,u)
                emit(i,j,1)
                emit(j,i,1)
                emit(i,j,1)
        return tuple(word)


def companion(a,b):
    return ((0,0,1),(1,0,b),(0,1,a))


def program(n,l,matrix,tuple_targets,parity,prefix):
    start=list(prefix)
    actual=0
    for mark in start:
        actual^=1<<mark
    start.extend(i for i in range(6) if ((actual^parity)>>i)&1)
    if n:
        field=Field(n)
        residual=field.word_left(start[::-1],matrix)
        start.extend(field.navigate(residual))
    return product.program_marks(l,tuple_targets,parity,tuple(start))


def challenge_coefficients(s,h,y,bits=randbits):
    n=degree(s)
    k=isqrt((2*n)//3)
    if len(h)!=k or any(not 0<=row<1<<(2*k) for row in h) or not 0<=y<1<<k:
        raise ValueError("incorrect field payload")
    val=y
    for row in reversed(h):
        val=(val<<(2*k))|row
    used=2*k*k+k
    val|=bits(2*n-used)<<used
    mask=(1<<n)-1
    return val&mask,val>>n
