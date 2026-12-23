"""Independent integer check of the ten boundary comparisons and the helpers."""
from collections import Counter
from itertools import product, combinations

from check_pairs import act
from check_prefix import emit


# Ordered sign, original prefix, new prefix, signed terms retaining letter b.
SLIDES = [
    (-1, 'bddccbaa', 'bcddcbaa', '-A+B-C+Z'),
    (-1, 'aabbcddc', 'baabcddc', '+D+Z'),
    (+1, 'bbccdddd', 'cbbcdddd', '+E+F-G'),
    (-1, 'bbcbbcdd', 'cbbbbcdd', '-D-F+G'),
    (+1, 'aabbdddd', 'baabdddd', '-E-H'),
    (+1, 'aabbddaa', 'baabddaa', '-I-J'),
    (-1, 'aabbccaa', 'baabccaa', '+L+J'),
    (-1, 'ddbbddaa', 'bddbddaa', '+I+A'),
    (+1, 'ccbbccaa', 'bccbccaa', '-L-B'),
    (-1, 'aabbaadd', 'baabaadd', '+C+H')
]
# Outside squares, left context, Q subscript, right context.
NAMES = {
    'A': ('a','bd','db',''),
    'B': ('a','bc','cb',''),
    'C': ('d','b','ba','a'),
    'D': ('d','b','bc','c'),
    'E': ('d','b','bd','d'),
    'F': ('bd','','',''),
    'G': ('d','cb','bc',''),
    'H': ('d','ba','ab',''),
    'I': ('a','b','bd','d'),
    'J': ('a','ba','ab',''),
    'L': ('a','b','bc','c'),
    'Z': ('abcd','','unique','')
}


def cancel(w):
    # Rightmost equal pair first. Its name is retained.
    pairs = []
    while True:
        j = next((p for p in range(len(w)-2,-1,-1) if w[p]==w[p+1]),None)
        if j is None:
            return w,"".join(sorted(pairs))
        pairs.append(w[j])
        w = w[:j]+w[j+2:]


def term(w, j, name):
    mid = w[j:j+4]
    if mid in ('a'+name+'cd','dc'+name+'a'):
        r,pairs = cancel(w)
        assert not r
        return (pairs,'','unique','')
    l,s = cancel(w[:j])
    r,t = cancel(w[j+4:])
    return (''.join(sorted(s+t)),l,cancel(mid)[0],r)


def integer_check():
    combined = Counter()
    for name in ('b','e'):
        for sign,w,z,expression in SLIDES:
            w = w.replace('b',name)
            z = z.replace('b',name)
            assert any(w[i]==w[i+1] and z==w[:i]+w[i+2]+w[i:i+2]+w[i+3:]
                       for i in [0,1])
            row = Counter()
            for i in range(5):
                row[term(w,i,name)] += sign
                row[term(z,i,name)] -= sign
            if name=='b':
                expected = Counter()
                for j in range(0,len(expression),2):
                    expected[NAMES[expression[j+1]]] += 1 if expression[j]=='+' else -1
                assert {k:v for k,v in row.items() if v and 'b' in ''.join(k)}==expected
                combined.update(row)
            else:
                combined.subtract(row)
    result = {k:v for k,v in combined.items() if v}
    assert result=={NAMES['Z']:2, ('acde','','unique',''):-2}
    emit("integer certificate", rows=10, window_terms=200,
         surviving={k[0]:v for k,v in result.items()})


def unique():
    for n, word in (
            (8, ((0,1,2), (3,4,1), (0,1,5), (5,6,7))),
            (9, ((0,1,2), (2,3,4), (4,5,6), (6,7,8)))):
        gates = [(i,j,k) for i,j in combinations(range(n),2)
                 for k in range(n) if k not in (i,j)]
        full = tuple(sum(((x>>i)&1)<<x for x in range(1<<n)) for i in range(n))
        table = {}
        for pair in product(gates,repeat=2):
            table.setdefault(act(full,pair),[]).append(pair)
        for manual in (word,word[::-1]):
            want = act(full,manual)
            found = [(u,v)+p for u,v in product(gates,repeat=2)
                     for p in table.get(act(want,(v,u)),[])]
            assert found==[manual]
        emit("both orientations", support=n, gates=len(gates),
             four_letter_words_per_direction=len(gates)**4,
             inputs=1<<n, survivors_per_direction=1)
def kind(word):
    # Rename wires and exchange either control order at each gate.
    signatures = set()
    for flips in product([0,1],repeat=4):
        seen = {}
        order = []
        for (i,j,k),flag in zip(word,flips):
            for x in ((i,j,k) if flag==0 else (j,i,k)):
                order.append(seen.setdefault(x,len(seen)))
        signatures.add(tuple(order))
    return min(signatures)


def prepare():
    chain = kind(((0,1,2), (2,3,4), (4,5,6), (6,7,8)))
    fork = kind(((0,1,2), (3,4,1), (0,1,5), (5,6,7)))
    g,h = (0,1,2),(3,4,5)
    helpers = [(2,5,6),(2,5,7),(7,8,9)]
    certs = []
    for pos,f in enumerate(helpers):
        y = 10+15*pos
        b = (y+1,y+2,y)
        a = (y,y+3,y+4)
        aa = (y,f[2],y+4)
        a1,a2 = (y+4,y+5,y+6),(y+6,y+7,y+8)
        c = (y,y+9,y+10)
        cc = (y,f[2],y+10)
        c1,c2 = (y+10,y+11,y+12),(y+12,y+13,y+14)
        certs.extend([((b,a,a1,a2),(b,aa,a1,a2),chain),
                      ((b,c,c1,c2),(b,cc,c1,c2),chain),
                      ((aa,b,cc,c1),(aa,f,cc,c1),fork)])
    a,c,d = helpers
    certs += [((a,g,c,d),(a,h,c,d),fork)]
    for lhs,rhs,k in certs:
        assert lhs[0]==rhs[0] and lhs[2:]==rhs[2:]
        assert kind(lhs)==kind(rhs)==k
    emit("three independent arms and final comparison", patterns=3,
         comparisons_including_reversals=19, word_shapes=2*len(certs))


def balanced():
    count = labels = 0
    for m in range(2,54,2):
        r = (m//2-1).bit_length()
        for t in (0,1):
            rows = []
            for a in range(1<<r):
                x = [0]*m
                for i,b in product(range(m//2),range(2)):
                    x[(2*i+t+b)%m] = (-1)**(b+(a&i).bit_count())
                assert sum(x)==0
                labels += 1
                rows.append(x)
            for i,j in product(range(m//2),range(m)):
                val = sum(row[j]*(-1)**(a&i).bit_count() for a,row in enumerate(rows))
                assert val==(1<<r)*(int(j==(2*i+t)%m)-int(j==(2*i+t+1)%m))
                count += 1
    emit("balanced hidden labels and isolation of adjacent differences",
         gap_counts=26, labels=labels, coefficients=count)


if __name__=="__main__":
    integer_check()
    unique()
    prepare()
    balanced()
