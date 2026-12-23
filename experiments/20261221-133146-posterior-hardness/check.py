"""Deterministic finite checks of support, table laws, and exact interpolation."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod, lcm
import json
import sys


def report(**record):
    print(json.dumps(record,sort_keys=True,default=str),flush=True)


def constraints(clauses,k):
    nxt=2*k
    rows=[(2*i,2*i+1) for i in range(k)]
    for clause in clauses:
        s=tuple(range(nxt,nxt+3))
        nxt+=3
        rows.append(s)
        for selector,literal in zip(s,clause):
            complement=2*(abs(literal)-1)+int(literal>0)
            rows.append((selector,complement,nxt))
            nxt+=1
    # Fresh variable per occurrence, with a chain enforcing equality.
    uses=defaultdict(list)
    result=[]
    nv=0
    for row in rows:
        new=[]
        for j in row:
            uses[j].append(nv)
            new.append(nv)
            nv+=1
        result.append(tuple(new))
    for ids in uses.values():
        for a,b in zip(ids,ids[1:]):
            result.extend([(a,nv),(b,nv)])
            nv+=1
    degrees=Counter(i for row in result for i in row)
    assert set(degrees)==set(range(nv)) and max(degrees.values())<=3
    return result,nv


def solutions(rows,n):
    # Direct backtracking on the exact-one constraints with unit propagation.
    def rec(assignment):
        while True:
            changed=False
            for row in rows:
                fixed=sum(assignment.get(v,0) for v in row)
                todo=[v for v in row if v not in assignment]
                if fixed>1 or fixed+len(todo)<1:
                    return
                if todo and (fixed==1 or len(todo)==1):
                    for v in todo:
                        assignment[v]=1-fixed
                    changed=True
            if not changed:
                break
        if len(assignment)==n:
            yield tuple(assignment[i] for i in range(n))
            return
        i=next(i for i in range(n) if i not in assignment)
        for b in (0,1):
            yield from rec(assignment|{i:b})
    yield from rec({})


def gate(j,which):
    # Common control 0. Variables of private pair j are wires 2j+1 and 2j+2.
    return (0,2*j+1+which,2*j+2-which)


def apply(state,word):
    for a,b,c in reversed(word):
        if (state>>a)&(state>>b)&1:
            state^=1<<c
    return state


def table(word):
    wires=sorted(set(x for g in word for x in g))
    renamed=tuple(tuple(wires.index(v) for v in g) for g in word)
    return tuple(apply(i,renamed) for i in range(1<<len(wires)))


def equivalent(a,b):
    wires=sorted({x for g in a+b for x in g})
    def rename(w):
        return tuple(tuple(wires.index(v) for v in g) for g in w)
    p,q=rename(a),rename(b)
    assert all(apply(i,p)==apply(i,q) for i in range(1<<len(wires)))
    return 1<<len(wires)


def makeword(rows,bits):
    dummy=gate(len(rows),0)
    word=[]
    for i,b in enumerate(bits):
        incidences=[j for j,row in enumerate(rows) if i in row]
        assert 1<=len(incidences)<=3
        for bit in (b,0):
            word.extend(gate(j,bit) for j in incidences)
            word.extend([dummy]*(3-len(incidences)))
    for j in range(len(rows)):
        word.extend([gate(j,0),gate(j,1)])
    word.extend([dummy]*5)  # all further native padding is untouched
    return word,dummy


def validate_path(rows,bits):
    word,dummy=makeword(rows,bits)
    size=len(word)
    costs=[]
    def group(g):
        return (min(g[1:])-1)//2
    def edit(i,w):
        k=min(i,size-4)
        old=word[k:k+4]
        word[i:i+len(w)]=w
        after=word[k:k+4]
        assert len(after)==4 and len(word)==size
        costs.append(equivalent(old,after))
    def sort(key):
        for j in range(1,size):
            i=j
            while i>0 and key(word[i-1])>key(word[i]):
                edit(i-1,[word[i],word[i-1]])
                i-=1
    sort(group)
    for i in range(0,size-5,2):
        if word[i]==word[i+1] and word[i]!=dummy:
            edit(i,[dummy,dummy])
    sort(lambda g:g==dummy)
    for i in range(0,4*len(rows),4):
        assert word[i:i+4]==[gate(i//4,b) for b in (1,0,0,1)]
        edit(i,[dummy]*4)
    assert word==[dummy]*size and len(costs)<size**3
    return len(costs),sum(costs)


def support():
    examples=[((1,1,1),),((1,1,1),(-1,-1,-1)),
              ((1,2,-1),(-1,2,2)),((1,-2,3),(-1,2,-3))]
    for clauses in examples:
        k=max(abs(x) for clause in clauses for x in clause)
        derived,n=constraints(clauses,k)
        true_count=0
        for a in product(range(2),repeat=k):
            votes=[sum(a[abs(x)-1]==int(x>0) for x in row) for row in clauses]
            true_count+=prod(votes)
        choices=list(solutions(derived,n))
        assert len(choices)==true_count
        moves=states=0
        if choices:
            moves,states=validate_path(derived,choices[0])
        report(test="encoding",clauses=clauses,variables=n,rows=len(derived),
               witnesses=true_count,edits=moves,all_state_checks=states)
    for k in (2,3):
        for a in product((0,1),repeat=k):
            word=[gate(0,b) for x in a for b in (x,0)]+[gate(0,0),gate(0,1)]
            assert all(apply(s,word)==s for s in range(8))==(sum(a)==1)
    report(test="private_pair",assignments=12,states=8)


def trim(a):
    while len(a)>1 and not a[-1]:
        a.pop()
    return a


def divide(a,b):
    a=trim(a[:])
    b=trim(b[:])
    c=[Q(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b)
        x=Q(a[-1],b[-1])
        c[k]=x
        for j,z in enumerate(b):
            a[k+j]-=x*z
        trim(a)
    return trim(c),a


def nullvector(rows):
    # Small exact linear systems with a free variable.
    m=len(rows[0])
    pivots=[]
    for i in range(m):
        j=next((k for k in range(len(pivots),len(rows)) if rows[k][i]),None)
        if j is None:
            continue
        r=len(pivots)
        rows[r],rows[j]=rows[j],rows[r]
        lead=rows[r][i]
        rows[r]=[Q(a,lead) for a in rows[r]]
        for k in range(r+1,len(rows)):
            v=rows[k][i]
            if v:
                rows[k]=[x-v*y for x,y in zip(rows[k],rows[r])]
        pivots.append(i)
    vec=[Q(0)]*m
    free=next(j for j in range(m) if j not in pivots)
    vec[free]=Q(1)
    for k,i in reversed(list(enumerate(pivots))):
        vec[i]=-sum(a*b for a,b in zip(rows[k],vec))
    return vec


def decode(values,d,err):
    assert len(values)>2*(d+err)
    rows=[]
    for t,y in enumerate(values,1):
        col=[t**i for i in range(d+err+1)]
        rows.append([y.denominator*x for x in col]+[-y.numerator*x for x in col])
    z=nullvector(rows)
    p=trim(z[:d+err+1])
    q=trim(z[d+err+1:])
    a,b=p,q
    while b!=[0]:
        a,b=b,divide(a,b)[1]
    p,rp=divide(p,a)
    q,rq=divide(q,a)
    assert rp==rq==[0]
    return p,q


def value(poly,x):
    return sum(a*x**i for i,a in enumerate(poly))


def decode_bounds():
    # Test the stated 16D and 6D bounds at two degrees.
    for d in (1,2,4):
        num=[Q(3)]+[Q(0)]*(d-1)+[Q(2**d)]
        denom=[Q(5)]+[Q(0)]*(d-1)+[Q(2**(d+1))]
        for errors in (0,6*d):
            vals=[Q(1,7) if i<=errors else value(num,i)/value(denom,i)
                  for i in range(1,16*d+1)]
            p,q=decode(vals,d,6*d)
            k=p[-1]/num[-1]
            assert p==[k*t for t in num] and q==[k*t for t in denom]
            report(test="decoder",degree=d,samples=len(vals),wrong=errors)


def channel():
    for q,H in ((2,2),(3,2),(2,4)):
        for delta in (Q(1,8),Q(1)):
            total=[Q(0)]*q
            count=0
            for r in range(q):
                for grid in product(range(1,2*H,2),repeat=q):
                    for a in range(q):
                        true=(1-delta)*int(a==r)*Q(1,H**q)+delta*Q(grid[a],q*H**(q+1))
                        w=grid[a]+q*H*(1/delta-1)*int(r==a)
                        assert true==delta*w/(q*H**(q+1))
                        total[a]+=true
                        count+=1
            assert total==[1]*q
            report(test="channel",q=q,H=H,delta=delta,entries=count)


def native_lines():
    # Three wires, four slots, one window. Compare K^3 with R K^3.
    letters=[(0,1,2),(0,2,1),(1,2,0)]
    words=list(product(letters,repeat=4))
    cells=defaultdict(list)
    for j,x in enumerate(words):
        cells[table(x)].append(j)
    den=lcm(*(len(g) for g in cells.values()))
    masses=[]
    for g in cells.values():
        for i,j in product(g,repeat=2):
            a=7*den//len(g)+int(i==j)*den
            b=8*den//len(g)
            masses.append(((i//3,i%3,j//3,j%3),a,b))
    total=len(words)*8*den
    assert sum(c for _,c,_ in masses)==sum(c for _,_,c in masses)==total
    def likelihood(z):
        a,b=0,0
        for ix,p,q in masses:
            c=z[0][ix[0]]*z[1][ix[1]]*z[2][ix[2]]*z[3][ix[3]]
            a+=p*c
            b+=q*c
        return Q(a,total),Q(b,total)
    for tag in (0,1):
        sizes=(27,3,27,3)
        w=[[2*((13+37*j+81*k+7*k*k+j*k)%257)+1+int(k==j%q)*q*512*7
             for k in range(q)] for j,q in enumerate(sizes)]
        e=[[int(k==0) for k in range(q)] for q in sizes]
        if tag:
            e[0][0]=0
            e[0][1]=1
        exact=likelihood(e)[0]
        d,err,L=4,2,14
        vals=[]
        for s in range(1,L+1):
            row=[]
            for t in range(1,L+1):
                z=[[a+2*s*b+2*t for a,b in zip(wj,ej)] for wj,ej in zip(w,e)]
                a,b=likelihood(z)
                row.append(Q(1,3) if t in (3,7) else a/(a+b))
            p,q=decode(row,d,err)
            assert len(p)==len(q)==d+1 and q[-1]==2*p[-1]
            a0=2**d*p[0]/p[-1]
            direct=likelihood([[a+2*s*b for a,b in zip(wj,ej)] for wj,ej in zip(w,e)])[0]
            assert a0==direct
            vals.append(a0 if s not in (2,11) else Q(7,11))
        p,q=decode(vals,d,err)
        assert len(q)==1
        recovered=(p[d] if len(p)>d else Q(0))/(2**d*q[0])
        assert recovered==exact and (exact>0)==(tag==0)
        report(test="native_lines",wires=3,M=4,T=3,expected=exact,quantities=len(masses),
               rows=L,queries=L**2,errors_per_row=err,bad_rows=err)


if __name__=="__main__":
    report(test="metadata",version=sys.version.split()[0],seed=None,
           base_commit="2fd03c2d382715024983f6dbe1bc3a86f889259d")
    support()
    decode_bounds()
    channel()
    native_lines()
