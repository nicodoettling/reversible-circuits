"""Independent check of all forced four-letter pairing cases and small whole arms."""
from itertools import permutations, product, combinations
import json
from identity_core import count

def image(x,w):
    # Evaluate inverse. The sets of changed targets and moved pairs are unchanged.
    for i,j,t in w:
        if (x & (1<<i)) and (x & (1<<j)):
            x^=1<<t
    return x
def test(w):
    n=max(max(g) for g in w)+1
    tab=tuple(image(x,w) for x in range(1<<n))
    changed=set()
    for x,z in enumerate(tab):
        changed.update(k for k in range(n) if (x^z)>>k&1)
    pairs=[]
    for i,j in combinations(range(n),2):
        x=(1<<i)|(1<<j)
        if tab[x]!=x:pairs.append((i,j))
    assert min(len(pairs),len(changed))>=3
    # Cover by a permutation of the mandatory list with one repeat if necessary.
    def lists(a):
        if len(a)==4:
            return sorted(permutations(a))
        return sorted(set(z for b in a for z in permutations(tuple(a)+(b,))))
    hits=[]
    tries=0
    for p,d in product(lists(pairs),lists(changed)):
        if any(t in q for q,t in zip(p,d)):continue
        v=tuple((a,b,c) for (a,b),c in zip(p,d))
        tries+=1
        if all(image(x,v)==tab[x] for x in range(1<<n)):
            hits.append(v)
    assert hits==[w] and count(w)==1
    return dict(word=w,D=len(changed),P=len(pairs),quadruples=tries,matched=len(hits))
def main():
    a,b,c=(1,2,0),(0,2,1),(1,3,2)
    s=(a,b,c)
    heads=((8,9,6),(6,7,4),(4,5,1))
    found=[]
    for j in range(3):found.append((s+s)[j:j+4])
    for h in range(1,4):
        for r in (s,s[::-1]):found.append(heads[-h:]+r[:4-h])
    # The first target may be a control in the pair four steps later.
    # Both orientations of that last unordered pair are checked.
    for t in (0,7,8):
        found.append(((7,8,5),(5,6,3),(3,4,1),(1,2,t)))
    for w in found:print(json.dumps(test(w)))
    for m in (45,90):
        for r in range(8):
            arm=[]
            t=1
            for j in range(r):
                i=4+2*(j%4)
                arm.append((i,i+1,t))
                t=i
            w=tuple(arm[::-1])+s*(m//3)+tuple(arm)
            assert all(image(x,w)==x for x in range(4096))
            # Each quadruple has the same forced uniqueness and no larger-width alternatives.
            assert all(count(w[j:j+4])==1 for j in range(len(w)-3))
        print(json.dumps(dict(width=12,length=m,arm_lengths=list(range(8)),assignments=4096)))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
