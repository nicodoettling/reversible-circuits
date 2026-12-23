"""Exact semantics and finite reductions for the ordinary equivalence ensemble."""
from fractions import Fraction as Q
from itertools import product
import json


def emit(case, **data):
    print(json.dumps(dict(test=case, **data),sort_keys=True))


def atom(clause):
    # Monomials are tuples of controls. Base wire 0 is the selector.
    terms=[()]
    for literal in clause:
        factor=[(abs(literal),)]
        if literal>0:
            factor.append((0,))
        terms=[a+b for a in terms for b in factor]
    return [(0,)]+terms


def build(clauses,nvar):
    # Deterministic balanced commutators with distinct dirty registers.
    src,dst=nvar+1,nvar+2
    reg=dst+1
    def fresh():
        nonlocal reg
        q=reg
        reg+=1
        return q
    def bracket(u,v):
        return u+v+u[::-1]+v[::-1]
    def monomial(a,i,j):
        if len(a)==1:
            return [(a[0],i,j)]
        h=fresh()
        mid=len(a)//2
        return bracket(monomial(a[:mid],i,h),monomial(a[mid:],h,j))
    def tree(atoms,i,j):
        if len(atoms)==1:
            return [gate for a in atoms[0] for gate in monomial(a,i,j)]
        h=fresh()
        mid=len(atoms)//2
        return bracket(tree(atoms[:mid],i,h),tree(atoms[mid:],h,j))
    atoms=[[(0,)]]*(nvar+1)+[atom(c) for c in clauses]
    atoms.extend([[(0,)]]*(max(8,1<<(len(atoms)-1).bit_length())-len(atoms)))
    gates=tree(atoms,src,dst)
    assert all(len(set(g))==3 and g[0]<=nvar<min(g[1:]) for g in gates)
    assert len(gates)%2==0
    return gates,reg


def evaluate(clauses,nvar):
    gates,reg=build(clauses,nvar)
    active=0
    for v in product((0,1),repeat=nvar+1):
        # Each dirty register is an independent linear basis vector at fixed v.
        state=[1<<i for i in range(reg)]
        wanted=state[:]
        sat=all(any(v[abs(x)]==(x>0) for x in c) for c in clauses)
        if v[0] and sat:
            wanted[nvar+2]^=state[nvar+1]
            active+=1
        for a,b,c in reversed(gates):
            if v[a]:
                state[c]^=state[b]
        assert state==wanted
    return active,len(gates),reg


def semantics():
    for t in (1,2,3):
        assignments=0
        for target in product((0,1),repeat=t):
            pattern=[((i+2 if bit else -i-2),)*3 for i,bit in enumerate(target)]
            for contradiction in (False,True):
                cs=[(1,)*3]+([(-1,)*3] if contradiction else [])+pattern
                active,gates,wires=evaluate(cs,t+1)
                assert active==int(not contradiction)
                if active:
                    # Half of the arbitrary source-register values are 1.
                    assert Q(active,2**(t+3))<=Q(1,2**(t+2))
                assignments+=2**(t+2)
        emit("actual Toffoli words",pattern=t,base_assignments=assignments,
             final_length=gates,final_wires=wires)
    mx=0
    for c in product((-2,-1,1,2),repeat=3):
        cnt,ng,_=evaluate([c],2)
        assert cnt>0
        mx=max(mx,ng)
    emit("signed clauses",clauses=64,assignments=512,max_raw_gates=mx)


def oracle():
    # A toggle with t pattern bits, selector, source and destination.
    for t in (1,2,3,4):
        n=1<<(t+3)
        mask=(1<<t)-1
        for u in range(1<<t):
            A=lambda y:y^(1<<(t+2)) if y&mask==u and y>>t&3==3 else y
            assert sum(A(y)!=y for y in range(n))==2
            assert all(A(A(y))==y for y in range(n))
        # A nontrivial common permutation with public inverse. Query sets are
        # computed along the equality path, then evaluated in all planted cases.
        P=lambda x:(3*x+1)%n
        Pinv=lambda y:((y-1)*pow(3,-1,n))%n
        cases=0
        for first in range(n):
            for q in (1,2,3,4):
                different=0
                for u in range(1<<t):
                    a=b=first
                    diverged=False
                    for i in range(q):
                        if (i+first)%2:
                            a=Pinv(a)
                            b=Pinv(A(b))
                        else:
                            a=P(a)
                            b=A(P(b))
                        diverged|=a!=b
                        a=(a+first+i+1)%n
                        b=(b+first+i+1)%n
                    different+=diverged
                assert different<=q
                cases+=1
        emit('adaptive oracle',pattern=t,cases=cases)


def signature(word):
    def act(a):
        for g in reversed(word):
            if (a | 1<<g)==7:
                a^=1<<g
        return a
    return tuple(map(act,range(8)))


def fallback():
    for m in (4,5,6,7):
        total=0
        for x in product(range(3),repeat=m):
            y=((x[0]+1)%3,)+x[1:]
            assert signature(x)!=signature(y)
            total+=1
        emit('fallback',length=m,words=total)


def cnf():
    # A whole four-letter window has a legal one-step rewrite precisely
    # at equal product. Encode a two-bit gate label with a CNF truth table.
    # Variables are local codes for each symbolic transition book-keeping bit.
    for op in ('and','xor','equal'):
        def F(a,b):
            return a&b if op=='and' else a^b if op=='xor' else int(a==b)
        clauses=[tuple(1-v for v in row) for row in product((0,1),repeat=3)
                 if F(row[0],row[1])!=row[2]]
        for x in product((0,1),repeat=3):
            assert all(any(v==q for v,q in zip(x,c)) for c in clauses)==(x[2]==F(x[0],x[1]))
        emit('truth table clauses',op=op,clauses=len(clauses))
    words=list(product(range(3),repeat=4))
    signatures=[signature(x) for x in words]
    equal=sum(a==b for a,b in product(signatures,repeat=2))
    assert 0<equal<len(words)**2
    emit('one-edit relation',yes=equal,no=len(words)**2-equal)
    for t in (1,2,3):
        for collision in (False,True):
            G=[(x if not collision else x//2)*(1+2**t) for x in range(2**t)]
            cnt=[sum(x==y for x in G) for y in range(4**t)]
            assert all(cnt[x]>0 for x in G)
            assert sum(bool(c) for c in cnt)<=2**t
            emit('range counting',t=t,collision=collision,targets=len(cnt),yes=len(set(G)))


def budgets():
    for g,u in product((Q(1,3),Q(1,7)),(2,5,17)):
        lam=g/2
        rho=g/(8*u)
        p=3//lam+1
        assert p*lam>3 and 4*u*rho<g and 0<rho*g<g and lam<g
        for base in (2,3,11):
            assert base**(3*lam.denominator)<base**(p*lam.numerator)
        emit("nested exponents",outer=str(g),description_degree=u,rho=str(rho),
             lam=str(lam),p=p,result=str(rho*g/2))
    # Gap composition with opposite directions of the two hybrids.
    values=[Q(i,12) for i in range(13)]
    for a,b,c in product(values,repeat=3):
        assert abs(a-c)<=abs(a-b)+abs(b-c)
        assert (a+1-c)/2-Q(1,2)==(a-c)/2
    emit("binary branch accounting",tests=len(values)**3)


if __name__=="__main__":
    semantics()
    oracle()
    fallback()
    cnf()
    budgets()
