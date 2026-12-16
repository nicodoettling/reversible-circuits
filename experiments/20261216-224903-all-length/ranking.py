"""Inverse of the full code with an arbitrary auxiliary integer."""
from math import comb,factorial
from all_length import shrink,permute
from cycles import graph,read,convert,marking,marking_index,Decorated


def subset_id(items,row):
    r,k=0,len(row)
    for i,x in enumerate(items):
        if not k:
            break
        if x in row:
            k-=1
        else:
            r+=comb(len(items)-i-1,k-1)
    assert not k
    return r


def perm_id(s):
    pool=list(range(len(s)))
    value=0
    size=1
    for x in s:
        value+=size*pool.index(x)
        size*=len(pool)
        pool.remove(x)
    return value


def split_components(n,w):
    lab=list(range(n))
    for a,b in w:
        x,y=lab[a],lab[b]
        lab=[x if j==y else j for j in lab]
    rows=[]
    for part in dict.fromkeys(lab):
        group=tuple(i for i,j in enumerate(lab) if j==part)
        pos=tuple(i for i,(a,b) in enumerate(w) if lab[a]==part)
        renumber={x:i for i,x in enumerate(group)}
        small=tuple((renumber[w[i][0]],renumber[w[i][1]]) for i in pos if w[i][0]!=w[i][1])
        rows.append((group,pos,small))
    return rows


def pack(S,n,w,rows,ranks,colors,tag):
    """Inverse of Tables.unpack on the returned component ranks."""
    table,part=(S.A,S.T) if tag else (S.Z,S.C)
    t=len(w)
    labels,slots=tuple(range(n)),tuple(range(t))
    records=[]
    for j,(group,pos,small) in enumerate(rows):
        v,u=len(group),len(pos)
        r=ranks[j]
        if tag:
            held=tuple(i for i in pos if w[i][0]==w[i][1])
            h=len(held)
            assert h>=2 and not h%2
            for i in reversed(held):
                r=r*v+group.index(w[i][0])
            r=r*comb(u,h)+subset_id(pos,held)
            r=2*r+((colors>>(len(rows)-1-j))&1)
            r+=sum(s for z,s in S.tag_counts(v,u) if z<h)
        offset=0
        for a,b,z in S.choices(n,t,table,part):
            if (a,b)==(v,u):
                break
            offset+=z
        else:
            raise ArithmeticError('component missing')
        records.append((offset,comb(n-1,v-1),subset_id(labels[1:],group[1:]),
                       comb(t,u),subset_id(slots,pos),part[v,u],r))
        labels=tuple(x for x in labels if x not in group)
        slots=tuple(x for x in slots if x not in pos)
        n,t=n-v,t-u
    r=0
    for offset,a,b,c,d,e,f in reversed(records):
        r=offset+((r*a+b)*c+d)*e+f
    return r


def encode(S,word,aux=0,check=False):
    """Each valid word has precisely S.reserve choices of aux."""
    if len(word)!=S.m or not 0<=aux<S.reserve:
        raise ValueError('bad input size')
    p=list(range(S.N))
    for a,b in word:
        if not 0<=a<b<S.N:
            raise ValueError('bad transposition')
        p[a],p[b]=p[b],p[a]
    if p!=list(range(S.N)):
        raise ValueError('wrong endpoint')
    top=[None]
    stack=[('enter',S.N,tuple(word),top,0,None)]
    digits=[]
    while stack:
        kind,n,data,parent,i,idx=stack.pop()
        if kind=='enter':
            t=len(data)
            if parent is not top:
                if n==1:
                    assert not t
                    parent[i]=0
                    continue
                base=shrink(n,t)
                aux,j=divmod(aux,base)
                j,s=divmod(j,factorial(n))
                j,mask=divmod(j,1<<t)
                G=graph(n,data,mask,permute(n,s))
                D=convert(Decorated(G,True,marking(G,True,j)),check)
                data,mask,s=read(D.G,check)
                h=sum(a==b for a,b in data)
                bits=(marking_index(D.G,D.active)<<(h//2))+D.bits
                bits=(bits<<h)+D.dummy
                bits=(bits<<(t-h))+mask
                rows=split_components(n-1,data)
                high,colors=divmod(bits,1<<len(rows))
                extra=high*factorial(n-1)+perm_id(s)
                idx=len(digits)
                digits.append([base,None])
            else:
                rows=split_components(n,data)
                colors=extra=0
            ranks=[None]*len(rows)
            stack.append(('finish',n,(data,rows,ranks,colors,extra),parent,i,idx))
            for k,(g,_,w) in reversed(list(enumerate(rows))):
                stack.append(('enter',len(g),w,ranks,k,None))
        else:
            w,rows,ranks,colors,extra=data
            tag=parent is not top
            r=pack(S,n-int(tag),w,rows,ranks,colors,tag)
            if tag:
                base=digits[idx][0]
                r,digits[idx][1]=divmod(r*(base//n)+extra,base)
            parent[i]=r
    for base,digit in reversed(digits):
        aux=aux*base+digit
    rank=aux*S.total+top[0]
    assert 0<=rank<S.space
    if check:
        assert S.decode(rank,True)==tuple(word)
    return rank
