"""Identify products admitting a 2-to-3 expansion on the four incident names."""
from eleven import *
from six import alphabet
from itertools import product,permutations

def pairs():
    A=alphabet(set(range(4)))
    table=defaultdict(list)
    for x in product(A,repeat=3):
        if len(set(chain.from_iterable(x)))==4 and not reducible(x):table[tuple(sorted(forms(x,4)))].append(x)
    return {x:table[tuple(sorted(forms(x,4)))] for x in product(A,repeat=2) if len(set(chain.from_iterable(x)))==4 and table[tuple(sorted(forms(x,4)))]}

def expansion(v,table):
    for i,j in combinations(range(len(v)),2):
        s=sorted(set(v[i]+v[j]))
        if len(s)!=4:continue
        L=tuple(tuple(s.index(a) for a in v[p]) for p in (i,j))
        if L not in table:continue
        left=list(v[:i]);mid=[v[i]]
        for x in v[i+1:j]:
            if all(commute(x,y) for y in mid):left.append(x)
            else:mid.append(x)
        if not all(commute(v[j],x) for x in mid[1:]):continue
        for triple in table[L]:
            p=tuple(tuple(s[a] for a in g) for g in triple)
            w=tuple(left)+p+tuple(mid[1:])+v[j+1:]
            if not reducible(w) and connected(w):return w

def main():
    table=pairs()
    for n in (4,6,8,10):
        m=n//2
        seen=set();count=0
        for w in words(m,3*m-n):
            if not connected(w) or not simple(w,n):continue
            u=expansion(w,table)
            if u:
                assert sorted(forms(w,n))==sorted(forms(u,n))
                key,_=align(w,n)
                seen.add(key)
                count+=1
        emit(names=n,expanded_orders=count,expanded_classes=len(seen))
if __name__=="__main__":main()
