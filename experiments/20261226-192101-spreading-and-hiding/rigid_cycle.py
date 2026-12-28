"""Find and independently certify an arbitrarily long rigid extension."""
import collections
import itertools
import json
from proof_paths import truth,number,gates,check_edge,inessential

with open("rigid.jsonl") as stream:
    sample=json.load(stream)
u=tuple(number[tuple(g)] for g in sample["u"])
v=tuple(number[tuple(g)] for g in sample["v"])
assert truth(u)==truth(v) and u!=v
A,B,C,D,E=u
steps=[u+(C,C),(A,B,C,B,B,D,E),(B,C,B,A,B,D,E),(B,C,E,A,D,E,E),(B,C,E,A,D,C,C),v+(C,C)]
assert all(check_edge(x,y) for x,y in itertools.pairwise(steps))
letters=tuple(i for i,t in enumerate(gates) if t and max(t)<5)
def dep(i,j):
    a,b,t=gates[i]
    c,d,r=gates[j]
    return t in (c,d) or r in (a,b)
short=[w for w in itertools.product(letters,repeat=2)]
pairs=collections.defaultdict(list)
for a,b in short:
    pairs[truth((a,b))].append((a,b))
def one(w):
    # To match P=A B C D, test B A P=C D for every A,B.
    for a,b in short:
        t=truth((b,a)+w)
        for cd in pairs.get(t,()):
            if (a,b)+cd!=w:
                return False
    return True
def expand(path,at,limit):
    if len(path)>limit:
        return None
    abc=path[-3:]
    if abc in at:
        return path,at[abc]
    at[abc]=len(path)
    for t in letters:
        if not dep(path[-1],t) or not one(abc+(t,)):
            continue
        found=expand(path+(t,),at,limit)
        if found:
            return found
    del at[abc]
    return None

def large(p):
    # Independent verifier by matching on output columns, P (D C) = A B.
    # Cache tables on all 512 states but no search labels.
    dct=collections.defaultdict(list)
    for a,b in itertools.product(range(1,len(gates)),repeat=2):
        dct[truth((a,b))].append((a,b))
    checked=0
    for i in range(len(p)-3):
        q=p[i:i+4]
        names=set.union(*(set(gates[t]) for t in q))
        e=len(names)-inessential(q)
        assert e+(12-e)//2 <=9
        hits=[]
        for c,d in itertools.product(range(1,len(gates)),repeat=2):
            for ab in dct.get(truth(q+(d,c)),()):
                hits.append(ab+(c,d))
        assert hits==[q], (q,hits)
        checked+=1
    return checked

def main():
    assert one(u[:4]) and one(u[1:])
    found=expand(u,{},32)
    if found is None:
        print(json.dumps({"extension":None,"limit":32}))
        return
    q,k=found
    assert q[k-3:k]==q[-3:]
    print("witness",q,k,file=__import__("sys").stderr,flush=True)
    tested=large(q)
    print(json.dumps(dict(prefix=q[:k],cycle=q[k:],width=5,translation={t:gates[t] for t in set(q)},length=len(q),
        checked=tested,truth_width=9,equality=list(v),padded_path=steps)))
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
