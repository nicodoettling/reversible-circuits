"""Replay paths as literal fixed-length words, without using the search rules."""
import collections
import functools
import itertools
import json
import sys

gates = [None] + [(a,b,t) for t in range(9) for a,b in itertools.combinations(range(9),2) if t!=a and t!=b]
number = {g:i for i,g in enumerate(gates)}
free = (1,1)  # two copies of (1,2;0)
slots = 7
inputs = tuple(sum(1<<j for j in range(512) if j>>i&1) for i in range(9))
def unpack(x):
    return tuple(x.to_bytes((x.bit_length()+7)//8,"little"))
@functools.lru_cache(maxsize=131072)
def truth(word):
    columns = list(inputs)
    for letter in word[::-1]:
        a,b,t = gates[letter]
        columns[t] ^= columns[a] & columns[b]
    return tuple(columns)
def inessential(word):
    columns = truth(word)
    bits = set.union(*(set(gates[t]) for t in word))
    for j in list(bits):
        if inputs[j] != columns[j]:
            bits.remove(j)
            continue
        if any(((u^(u>>(1<<j))) & ~inputs[j]) for k,u in enumerate(columns) if k!=j):
            bits.remove(j)
    return len(bits)
def commute(i,j):
    a,b,t = gates[i]
    c,d,r = gates[j]
    return t not in (c,d) and r not in (a,b)
def pad(u):
    assert len(u)%2==1 and len(u)<=slots
    return u+free*((slots-len(u))//2)
def contract(u):
    """Cancel any matching pair separated by letters commuting with it."""
    path = [pad(u)]
    while True:
        choice = None
        for j,y in enumerate(u):
            for i in range(j-1,-1,-1):
                if u[i]==y:
                    choice = i,j
                    break
                if not commute(u[i],y):
                    break
            if choice is not None:
                break
        if choice is None:
            return u,path
        i,j = choice
        for k in range(j-1,i,-1):
            u = u[:k]+(y,u[k])+u[k+2:]
            path.append(pad(u))
        # Change the adjacent pair into the designated workspace letter, then slide right.
        u = u[:i]+free+u[i+2:]
        path.append(pad(u))
        for k in range(i,len(u)-2):
            u = u[:k]+(u[k+2],)+free+u[k+3:]
            path.append(pad(u))
        u = u[:-2]

def draw(u,v):
    """Connect a shorter subword p to a longer q when |p|+|q| <= 8."""
    if len(u)>len(v):
        path = draw(v,u)
        return path[::-1] if path is not None else None
    i = 0
    while i<len(u) and u[i]==v[i]:
        i+=1
    j = 0
    while i+j<len(u) and u[-j-1]==v[-j-1]:
        j+=1
    p,q = u[i:len(u)-j],v[i:len(v)-j]
    if len(p)+len(q)>8:
        return None
    r = list([pad(u)])
    positions = (len(q)-len(p))//2
    end = len(u)
    # First move the required number of pairs left across the common suffix.
    for _ in range(positions):
        y = r[-1]
        for k in range(end-1,end-1-j,-1):
            y = y[:k]+free+(y[k],)+y[k+3:]
            r.append(y)
        end+=2
    # q=ab, |a|=4 if |q|>4. Arrange p, padding and b^-1 b.
    b = q[4:]
    assert len(b)<=positions
    for z,item in enumerate(reversed(b)):
        k = i+len(q)-2*(z+1)
        y = r[-1]
        assert y[k:k+2]==free
        y = y[:k]+(item,item)+y[k+2:]
        r.append(y)
        # p (unused pairs) item item old_b^-1 old_b
        # becomes p (unused pairs) old_b^-1 item item old_b
        # so the new suffix is item old_b.
        for h in range(k,k+z):
            y = y[:h]+(y[h+2],)+y[h:h+2]+y[h+3:]
            r.append(y)
    r.append(pad(v))
    return r
def lift(u,v):
    r = draw(u,v)
    if r is not None:
        return r
    a,p = contract(u)
    if a==v:
        return p
    a,p = contract(v)
    assert a==u,(u,v)
    return p[::-1]
def check_edge(u,v):
    assert len(u)==len(v)==slots
    if u==v:
        return 0
    i = min(slots-4,next(i for i in range(slots) if u[i]!=v[i]))
    assert u[:i]==v[:i] and u[i+4:]==v[i+4:],(u,v,i)
    assert truth(u[i:i+4])==truth(v[i:i+4]),(u,v,i)
    return 1
def names(word):
    return len(set.union(*(set(gates[t]) for t in word)))
def check(words,width):
    global slots
    slots=max(map(len,words))
    result = 0
    peak = max(names(words[0]),names(words[-1]))
    loss = 0
    reserve = max(map(len,words))>5
    for u,v in itertools.pairwise(words):
        steps = lift(u,v)
        assert steps[0]==pad(u) and steps[-1]==pad(v)
        for q in steps:
            loss=max(loss,peak-names(q))
            assert all(1<=x<len(gates) and max(gates[x])<max(width,6) for x in q)
        for edge in itertools.pairwise(steps):
            result += check_edge(*edge)
    return result,loss

def rows(path):
    with open(path) as f:
        for line in f:
            j = json.loads(line)
            if j["m"]==10 and j["kind"]=="remaining":
                yield j["wires"],tuple(number[tuple(i)] for i in j["gates"])

def main(identities,proofs,first="1",step="1",last="999999999",*more):
    stats = collections.Counter()
    histogram = collections.Counter()
    retried = {}
    for path in more:
        with open(path) as f:
            for line in f:
                k,i,n,*nums=map(int,line.split())
                if nums:
                    retried[k,i] = n,nums
    losses=collections.Counter()
    missing = 0
    with open(proofs) as f:
        for k,(n,s) in enumerate(rows(identities),1):
            if k<int(first) or k>int(last) or (k-int(first))%int(step):
                continue
            assert len(s)==10 and truth(s)==inputs
            stats["relators"]+=1
            for i in range(5):
                a,b,c,*nums = map(int,next(f).split())
                assert (a,b,c)==(k,i,n)
                if not nums and (a,b) in retried:
                    c,nums = retried[a,b]
                    assert c==n
                    stats["retried"]+=1
                u,v = s[:5],s[5:][::-1]
                s = s[1:]+s[:1]
                assert truth(u)==truth(v)
                if not nums:
                    print(json.dumps(dict(kind="missing",id=k,cut=i,wires=n)),flush=True)
                    missing+=1
                    continue
                path = [unpack(x) for x in nums]
                assert path[0]==u and path[-1]==v
                length,drop = check(path,n)
                assert slots<=37
                stats["pairs"]+=1
                stats["moves"]+=length
                stats["max_literal_moves"]=max(stats["max_literal_moves"],length)
                stats["max_nodes"]=max(stats["max_nodes"],len(nums))
                needs = max(map(len,path))>5
                stats["peak_"+str(slots)]+=1
                if needs:
                    if drop>1:
                        print("drop",k,i,n,drop,file=sys.stderr,flush=True)
                    losses[str(slots)+","+str(drop)]+=1
                    histogram[str(slots)+","+str(max(inessential(u),inessential(v)))]+=1
                if stats["pairs"]%5000==0:
                    print("replayed",dict(stats),file=sys.stderr,flush=True)
        assert not f.readline()
    print(json.dumps(dict(kind="literal-check",**stats,extras_if_seven=histogram,support_drop=losses,missing=missing)))
    assert not missing

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    main(*sys.argv[1:])
