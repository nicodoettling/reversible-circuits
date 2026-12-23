"""Exhaustive truth-table checks with packed columns. No random choices."""
from compile_active import correction,cycle,edge,flip,mc
import json


def verify(n, word, want):
    size = 1 << n
    cols = [((1 << size)-1)//((1 << (1 << k))+1) << (1 << k) for k in range(n)]
    for a,b,t in word:
        assert 0 <= a < b < n and t not in (a,b) and 0 <= t < n
        cols[t] ^= cols[a] & cols[b]
    assert len(set(want)) == len(want) == size
    for k in range(n):
        plane = bytearray(size//8)
        for i,v in enumerate(want):
            plane[i//8] |= ((v >> k) & 1) << (i%8)
        assert int.from_bytes(plane, "little") == cols[k], (k, len(word))


for n in (10, 13, 14, 15, 16):
    size = 1 << n
    full = size - 1
    strings = range(size)
    for m in range(2,n-1):
        controls = list(range(m))
        zeros = controls[2::2]
        pattern = (1 << m) - 1 - sum(1 << x for x in zeros)
        word = mc(n, set(controls)-set(zeros), zeros, n-1)
        verify(n, word, [x ^ (int((x & ((1 << m)-1)) == pattern) << (n-1))
                         for x in strings])
    ls = []
    for p,q,r in [(3, 5, 6), (3, 12, 48), (full, full-1, full-2), (7,15,full)]:
        word = cycle(n,p,q,r)
        verify(n,word,[{p:q,q:r,r:p}.get(x,x) for x in strings])
        ls.append(len(word))
    lens, actual = [], []
    z = [0] + [1 << i for i in range(n)]
    z = [(17*x+91) % size for x in z]
    for b in range(4):
        literals = {1:b&1,2:b//2}
        def g(x):
            return x ^ int((x >> 1) & 3 == b)
        word = flip(n,0,literals,3)
        lens.append(len(word))
        verify(n,word,[g(x) if (x >> 4).bit_count() >= 2 else x for x in strings])
        word,w = edge(n,0,literals,3,z)
        assert w == list(map(g,z))
        start = {v:k for k,v in correction(n,z).items()}
        end = correction(n,w)
        want = [g(start.get(x,x)) for x in strings]
        want = [end.get(x,x) for x in want]
        assert all(want[x] == x for x in strings if x.bit_count() < 2)
        verify(n,word,want)
        actual.append(len(word))
        z = w
    print(json.dumps(dict(n=n, words=n-3+len(ls)+len(lens)+len(actual), states=size,
                          cycle=ls, raw=lens, corrected=actual),sort_keys=True))
