"""Independent identity audit, up to renaming, cyclic shift, and inversion."""
from collections import Counter
import hashlib
import itertools
import json
import sys


def canonical_one(s):
    # Choose the lexicographically least sequence of (target, small, large).
    # At first appearance only a simultaneous pair has a nontrivial choice.
    # Retain exactly the tied choices after each letter.
    candidates=[{}]
    key=[]
    for a,b,t in s:
        new=[]
        least=None
        for seen in candidates:
            z=seen.copy()
            v=z.setdefault(t,len(z))
            alt=None
            if a not in z and b not in z:
                alt=z.copy()
                alt[b]=len(alt)
                alt[a]=len(alt)
            x=z.setdefault(a,len(z))
            y=z.setdefault(b,len(z))
            e=(v,min(x,y),max(x,y))
            if least is None or e<least:
                new=[]
                least=e
            if least==e:
                new.append(z)
                if alt is not None:
                    new.append(alt)
        key.extend(least)
        candidates=new
    return bytes(key)


def canon(s):
    return min(canonical_one(w[i:]+w[:i]) for w in (s,s[::-1]) for i in range(len(s)))


def parts(m):
    if not m:
        return 1
    import math
    return sum(math.comb(m-1,s-1)*parts(m-s) for s in range(2,m+1))


def action(sequence,n):
    # Integer bitplanes in the truth tables on the active support.
    raw=[((1<<(1<<n))-1)//((1<<(1<<j))+1)<<(1<<j) for j in range(n)]
    y=raw.copy()
    for a,b,t in sequence[::-1]:
        assert 0<=a<b<n and 0<=t<n and t not in (a,b)
        y[t] ^= y[a]&y[b]
    assert y==raw


def inspect(s,n):
    assert set(itertools.chain(*s))==set(range(n))
    assert min(Counter(t for a,b,t in s).values())>=2
    assert min(Counter((a,b) for a,b,t in s).values())>=2
    for i,(a,b,t) in enumerate(s):
        for j in range(i):
            if s[j]==s[i]:
                for middle in (s[j+1:i],s[i+1:]+s[:j]):
                    assert any(t in (c,d) or r in (a,b) for c,d,r in middle)
    action(s,n)


def sets(path,limit):
    found={}
    counts=Counter()
    reported=Counter()
    rows=[]
    with open(path) as f:
        for line in f:
            j=json.loads(line)
            m=j["m"]
            if m>limit:
                break
            kind=j["kind"]
            if kind=="remaining":
                s=j["gates"]
                assert len(s)==m
                n=j["wires"]
                inspect(s,n)
                key=canon(s)
                found.setdefault((m,n),set()).add(key)
                counts[m,n]+=1
            else:
                rows.append(j)
                if kind in ("summary","stats"):
                    reported[m,j["wires"]]+=j["remaining"]
                elif kind in ("slots","pairs"):
                    assert j.get("partitions",j.get("parts"))==parts(m)
    assert counts==reported
    return found,counts,rows


def run(x,y,limit="10"):
    mmax=int(limit)
    one,c1,r1=sets(x,mmax)
    two,c2,r2=sets(y,mmax)
    for name,r in [("primary",r1),("alternate",r2)]:
        for j in r:
            print(json.dumps({"run":name,**j}))
    for m in range(4,mmax+1,2):
        for n in range(3,3*m//2+1):
            a=one.get((m,n),set())
            b=two.get((m,n),set())
            assert a==b,(m,n,len(a),len(b),min(a-b or b-a).hex())
            if m<=8:
                assert not a or n<=7
            h=hashlib.sha256(b''.join(sorted(a))).hexdigest()
            print(json.dumps(dict(kind="agreement",length=m,wires=n,primary=c1[m,n],alternate=c2[m,n],distinct=len(a),digest=h)))
    for runname,rows in [("primary",r1),("alternate",r2)]:
        assert {j["m"] for j in rows}==set(range(4,mmax+1,2))
        for m in range(4,mmax+1,2):
            assert {j["wires"] for j in rows if "wires" in j and j["m"]==m}==set(range(3,3*m//2+1))
        print(json.dumps(dict(kind="validated",run=runname,length=mmax)))
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run(*sys.argv[1:])
