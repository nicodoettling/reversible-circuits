"""Exact checks for the single-pattern equality comparison."""
from point_toggle import pattern_word
from check_prefix import emit
from itertools import product
from fractions import Fraction as Q
from collections import Counter


def native(k,padded):
    zlist=list(product(range(2),repeat=k)) if k<=4 else [(0,)*k,(1,)*k,tuple(i%2 for i in range(k))]
    tests=0
    for z in zlist:
        w=pattern_word(z,padded)
        n=max(max(g) for g in w)+1
        assert all(0<=a<b and a!=c!=b for a,b,c in w)
        if padded:
            assert len(w)==2*(k+1)**4
        # Pack truth tables across every input of the controls, the old
        # destination, the source and four different dirty work states.
        live=1<<(k+3)
        mask=(1<<live)-1
        zbits=sum(t<<i for i,t in enumerate(z))
        inputs=[((mask//((1<<(1<<i))+1))<<(1<<i)) for i in range(k+3)]
        for dirty in range(4):
            regs=inputs+[0 if dirty==0 else mask if dirty==1 else
                         mask*int(i%2==0) if dirty==2 else inputs[i%len(inputs)]
                         for i in range(n-len(inputs))]
            expected=regs.copy()
            expected[2]^=(1<<((zbits<<3)|3))|(1<<((zbits<<3)|7))
            for a,b,c in reversed(w):
                regs[c]^=regs[a]&regs[b]
            assert regs==expected
            tests+=live
    emit("balanced all-positive pattern action",k=k,patterns=len(zlist),
         padded=padded,tests=tests,work_states_per_input=4)


def clauses():
    count=0
    for k in range(1,4):
        for clause in product(product(range(k),range(2)),repeat=3):
            for z in product(range(2),repeat=k):
                sat=any(z[i]==sign for i,sign in clause)
                for u in range(2):
                    for x in product(range(2),repeat=k):
                        coeff=1
                        for i,sign in clause:
                            coeff&=u^x[i] if sign else x[i]
                        coeff^=u
                        factor=u
                        for i in {i for i,_ in clause}:
                            factor&=x[i] if z[i] else u^x[i]
                        assert (factor&coeff)==(factor&u&sat)
                        count+=1
    emit("clause removal with repeated literals and both selector values",cases=count)


def score():
    grid=[Q(j,8) for j in range(9)]
    checked=0
    for a,b in product(grid,repeat=2):
        law=Counter()
        for x,y in product(range(2),repeat=2):
            law[x-y]+=(a if x else 1-a)*(b if y else 1-b)
        mean=sum(x*y*p*q for x,p in law.items() for y,q in law.items())
        assert mean==(a-b)**2
        checked+=1
    emit("four independent trials inside a fixed formula",rates=checked)


def isolation(k):
    # Avoid sampling or multiplication by an inverse advantage.
    tot=1<<k
    good=0
    formula=Counter()
    for witnesses in range(1,1<<tot):
        m=witnesses.bit_count()
        j=(2*m-1).bit_length()
        if j not in formula:
            outcomes=Counter({(1<<tot)-1:1})
            for _ in range(j):
                new=Counter()
                for w,c in outcomes.items():
                    for row in range(2*tot):
                        new[w&sum(1<<i for i in range(tot)
                                  if ((row&i).bit_count()^(row>>k))&1==0)]+=c
                outcomes=new
            formula[j]=outcomes
        isolated=Counter()
        for w,c in formula[j].items():
            mask=w&witnesses
            if mask.bit_count()==1:
                for a in range(tot):
                    isolated[(mask.bit_length()-1)^a]+=c
        assert len(isolated)==tot and len(set(isolated.values()))==1
        assert sum(isolated.values())*8>=tot*(2*tot)**j
        good+=1
    emit("all nonempty witness sets, isolation and uniform shift",k=k,sets=good)


if __name__=="__main__":
    for k in range(4):
        native(k,False)
        if k:
            isolation(k)
    native(15,True)
    clauses()
    score()
