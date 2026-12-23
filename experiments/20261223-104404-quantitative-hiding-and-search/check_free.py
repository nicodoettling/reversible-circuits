"""All small words, the endpoint table and reversible tile operations."""
from collections import Counter,defaultdict
from itertools import product,permutations
from math import comb,factorial
from sample_free import FreeSampler,reduce_word
from check_prefix import emit


def parse(w):
    stack=[]
    pops=[]
    for i,x in enumerate(w):
        if stack and w[stack[-1]]==x:
            stack.pop()
            pops.append(i)
        else:
            stack.append(i)
    anchors=[-1]+stack+[len(w)]
    gaps=[(i+1,j) for i,j in zip(anchors,anchors[1:])]
    assert all(not reduce_word(w[a:b]) for a,b in gaps)
    return tuple(w[i] for i in stack),gaps,pops


def palette(d,left):
    return [x for x in range(d) if x!=(left[-1] if left else 0)]


def flatten(w,d):
    r,gaps,pops=parse(w)
    z=list(w)
    record={}
    for i,(a,b) in enumerate(gaps):
        if i and b-a<4:
            continue
        record.update({j:w[j] for j in range(a,b)})
    bcount=len(record)//2
    close=0
    while pops:
        t=pops.pop(0)
        if pops and pops[0]-t<=4:
            pops.pop(0)
            close+=1
    assert bcount<=8*close+1
    count=0
    for i,(a,b) in enumerate(gaps):
        if i and b-a<4:
            continue
        while a<b:
            j=next(j for j in range(a,b-1) if z[j]==z[j+1])
            while j>a:
                z[j-1:j+2]=z[j:j+2]+[z[j-1]]
                j-=1
                assert reduce_word(z)==r
                assert tuple(record.get(u,x) for u,x in enumerate(z))==w
                count+=1
            color=palette(d,r[:i])[0]
            z[a:a+2]=[color,color]
            assert reduce_word(z)==r
            assert tuple(record.get(u,x) for u,x in enumerate(z))==w
            count+=1
            a+=2
    return tuple(z),bcount,count


def flat_code(w,d):
    r,gaps,_=parse(w)
    kinds=[]
    colors=[]
    for j,(a,b) in enumerate(gaps):
        if j:
            kinds.append(0)
        for i in range(a,b,2):
            assert w[i]==w[i+1]
            colors.append(palette(d,r[:j]).index(w[i]))
            kinds.append(1)
    return (r,tuple(kinds),tuple(colors))


def uncode(code,d):
    r,kinds,colors=code
    result=[]
    i=j=0
    for k in kinds:
        if not k:
            result.append(r[i])
            i+=1
        else:
            c=palette(d,r[:i])[colors[j]]
            j+=1
            result.extend((c,c))
    return tuple(result)


def swap(w,d,i):
    r,s,c=flat_code(w,d)
    t=s[:i]+s[i:i+2][::-1]+s[i+2:]
    v=uncode((r,t,c),d)
    assert flat_code(v,d)==(r,t,c)
    j=i+sum(s[:i])
    assert w[:j]==v[:j] and w[j+3:]==v[j+3:]
    return v


def test(d,m):
    groups=defaultdict(set)
    flat=defaultdict(set)
    checks=steps=maxbad=0
    for w in product(range(d),repeat=m):
        r=reduce_word(w)
        groups[r].add(w)
        f,b,c=flatten(w,d)
        steps+=c
        maxbad=max(b,maxbad)
        code=flat_code(f,d)
        assert uncode(code,d)==f
        for i in range(len(code[1])-1):
            v=swap(f,d,i)
            assert swap(v,d,i)==f
            checks+=1
    cases=0
    for r,words in groups.items():
        s=FreeSampler(d,m,r)
        assert s.total==len(words)
        assert {s.decode(i) for i in range(s.total)}==words
        q=(m-len(r))//2
        n=len(r)+q
        t=0
        for w in words:
            try:
                code=flat_code(w,d)
            except (ValueError,AssertionError):
                continue
            assert uncode(code,d)==w
            t+=1
        assert t==comb(n,q)*(d-1)**q
        for a in range(q+1):
            short=FreeSampler(d,m-2*a,r).total
            assert 0<short<=s.total<=(m*d)**a*short
            cases+=1
    emit("free endpoint counts, short word and tile inverse",
         d=d,m=m,words=d**m,targets=len(groups),swaps=checks,exception_steps=steps,
         max_exception_pairs=maxbad,ratios=cases)


def shuffle():
    cases=0
    for r in range(5):
        for q in range(4):
            kinds=(0,)*r+(1,)*q
            c=Counter(tuple(kinds[j] for j in p)
                      for p in permutations(range(q+r)))
            assert len(c)==comb(q+r,q)
            assert set(c.values())=={factorial(r)*factorial(q)}
            cases+=1
    emit("multiplicity of a uniform tile permutation",cases=cases)
    assert FreeSampler(2,1,()).total==0
    assert FreeSampler(4,2,(0,1,2,1)).total==0


if __name__=="__main__":
    shuffle()
    for d,m in [(2,0),(2,1),(2,2),(2,9),(3,4),(3,6),(3,8),(4,7)]:
        test(d,m)
