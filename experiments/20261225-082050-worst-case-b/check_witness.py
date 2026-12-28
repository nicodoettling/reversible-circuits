"""Exact small checks for witness.tex and support.tex. No hardness inference."""
from fractions import Fraction as F
import itertools as it
import math
from collections import Counter
from check_endpoint import apply, tables, gate, report


def remove_pairs(word, indices):
    marked = set(i+k for i in indices for k in (0, 1))
    assert len(marked) == 2*len(indices)
    return tuple(x for i, x in enumerate(word) if i not in marked)


def selections(word, m, mark):
    return [i for i in range(0,len(word)-1,2)
            if (i+1 < mark or i >= mark+4) and word[i]==word[i+1]][:m]


def derive(word, chosen, V, bits):
    word = list(word)
    start = word[:]
    path = [tuple(word)]

    def edit(i,k,new):
        assert len(new)==k and k<=4 and 0<=i<=len(word)-k
        off = min(i,len(word)-4)
        after = word[:i]+list(new)+word[i+k:]
        assert apply(word[off:off+4],bits)==apply(after[off:off+4],bits)
        word[:] = after
        path.append(tuple(word))

    for j,i in enumerate(sorted(chosen)):
        assert word[i]==word[i+1]==start[i]
        for p in range(i,2*j,-1):
            edit(p-1,3,word[p:p+2]+[word[p-1]])
    for j,g in enumerate(V[::-1]):
        edit(2*j,2,[g,g])

    # The inverse contraction first expands the pairs to the right,
    # then slides the leftmost pair to the middle of the palindrome.
    def expand(i,sub):
        if not sub:
            return
        expand(i+2,sub[:-1])
        for z in range(i,i+len(sub)-1):
            edit(z,3,[word[z+2]]+word[z:z+2])
        assert tuple(word[i:i+2*len(sub)])==sub+sub[::-1]
    expand(0,V)
    assert tuple(word)==V+V[::-1]+remove_pairs(start,chosen)
    assert apply(word,bits)==apply(start,bits)
    return path


def test_rewrite():
    n=6
    g,h,k = gate(0,1,2),gate(3,4,5),gate(1,2,3)
    bits=tables(n)
    cases=proofs=histories=0
    for m in (1,2,3,4):
        V=(g,h,k,k)[:m]
        U=(k,)+V[1:]
        word0=(k,k,h,h,g,h,k,k,g,g,h,h,g,k,k,k,h,h)
        for mark in range(len(word0)-3):
            loc=selections(word0,m,mark)
            if len(loc)!=m:
                continue
            for _redraw in (0,1):
                z=list(word0)
                if _redraw:
                    for p in range(mark,mark+3):
                        if z[p]==z[p+1]:
                            z[p:p+2]=[g,g]
                            break
                assert selections(z,m,mark)==loc
                assert apply(z,bits)==apply(word0,bits)
                path=derive(z,loc,V,bits)
                marked=U+V[::-1]+remove_pairs(z,loc)
                for u,expected in [(word0,V),(marked,U)]:
                    assert apply(u+word0[::-1]+V,bits)==apply(expected,bits)
                    cases+=1<<n
                if m==4:
                    alt=(h,g,k,k)
                    assert alt!=V and apply(alt,bits)==apply(V,bits)
                    circ=alt+V[::-1]+remove_pairs(z,loc)
                    assert apply(circ,bits)==apply(word0,bits)
                    # Explicit second history after a common ordinary suffix.
                    leg=[word0]+path+[circ]
                    rev=list(reversed(leg))
                    for a,b in zip(rev,rev[1:]):
                        changed=[i for i,(l,r) in enumerate(zip(a,b)) if l!=r]
                        assert not changed or max(changed)-min(changed)<4
                        assert apply(a,bits)==apply(b,bits)
                    assert len(leg)-1<=1+4*m*(len(z)+m+1)+1
                    for Y in [word0]+[tuple(path[0])]+[tuple(x) for x in path]:
                        # The path given by the saved trajectory reaches Y.
                        assert apply(Y,bits)==apply(circ,bits)
                        histories+=1
                    proofs+=1
    assert histories>0
    report("delete, slide, expand, decrypt, and concatenate", widths=[n],
           messages_times_states=cases, compact_paths=proofs,
           common_outputs_with_multiplicity=histories)


def centering():
    count=0
    for k in (2,3):
        for test in it.product(range(2),repeat=2*k):
            def f(x,y):
                return test[2*x+y]
            for native in it.product(range(2),repeat=k):
                primary=F(sum(f(i,native[i]) for i in range(k)),k)
                redraw=F(sum(f(i,native[j]) for i in range(k)
                             for j in range(k)),k*k)
                val=F(sum(1+f(i,native[i])-f(j,native[i])
                          for i in range(k) for j in range(k)),2*k*k)
                assert val==F(1,2)+(primary-redraw)/2
                for other in it.product(range(2),repeat=k):
                    pair=F(sum(1+f(i,other[l])-f(j,other[l])
                               for i,j,l in it.product(range(k),repeat=3)),2*k**3)
                    assert pair==F(1,2)
                    count+=1
    report("centering for every test and pair of terminal maps",
           fiber_sizes=[2,3], cases=count)


def unmarked():
    # Toy analogue with 4 free names, 2 ordered first targets, 5 gaps.
    letters=tuple(range(6))
    ranks={ab:i for i,ab in enumerate(it.permutations(letters[2:],2))}
    D=5
    cap=len(ranks)//D*D
    def locate(o):
        ab=tuple(dict.fromkeys(t for t in o if t>=2))[:2]
        r=ranks.get(ab,cap)
        return r%D if r<cap else None
    def deleted(x,i):
        selected=[i]
        for a in range(0,len(x)-1,2):
            if abs(a-i)>1 and x[a]==x[a+1]:
                selected.append(a)
        return remove_pairs(x,selected)
    hist=Counter()
    valid=0
    for o in it.product(letters,repeat=D-1):
        j=locate(o)
        if j is None:
            continue
        valid+=1
        g=o[:j]+(0,0)+o[j:]
        h=o[:j]+(1,1)+o[j:]
        assert locate(g)==j==locate(h)
        assert deleted(g,j)==deleted(h,j)
        for perm in it.permutations(letters[2:]):
            t=(0,1)+perm
            hist[tuple(t[k] for k in o),j]+=1
    assert all(hist[o,j]==hist[o,0] for o,i in hist for j in range(D))
    assert sum(1 for x in it.product(letters,repeat=D+1)
               if (i:=locate(x)) is not None and x[i:i+2]==(0,0))==valid
    report("deterministic gap and relabeling", alphabet=len(letters),
           ranks=len(ranks), valid_ranks=cap, gaps=D, valid_outsides=valid,
           fresh_permutations=math.factorial(4), distinct_observations=len(hist))


def tail():
    bounds=[]
    for T in (4,8,16,24,64,256):
        tail=F(sum(math.comb(T,h) for h in range(T//4)),2**T)
        #  e^{-x} >= 3^{-x}.
        assert tail**16*3**T < 1
        bounds.append(str(tail))
    report("lazy hold slack", durations=[4,8,16,24,64,256], tails=bounds)


if __name__=="__main__":
    test_rewrite()
    centering()
    unmarked()
    tail()
