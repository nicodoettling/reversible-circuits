"""Logical action on every address and parameter rounding at toy widths."""
from compile_active import gate, run
import json


def key_step(h,j):
    t = h
    l,r = 2*h-1,2*h
    pre = [gate(l,r,k) for k in range(h) if not ((j >> k) & 1)]
    a = 0
    for i in range(1,h-1):
        pre.append(gate(a,i,h+i))
        a = h+i
    return pre + [gate(a,h-1,t)] + pre[::-1]


for h in range(2,8):
    pairs = [(3 << (2*h-1)) + i for i in range(1 << h)]
    tests = 0
    for j in range(1 << h):
        g = key_step(h,j)
        assert len(g) <= 4*h-3
        for i,x in enumerate(pairs):
            for x0 in (x,x | (1 << h)):
                assert run(x0, g) == x0 ^ ((i == j) << h)
                tests += 1
    print(json.dumps(dict(h=h,width=2*h+1,tests=tests),sort_keys=True))

for n in (26,64,128,256,1024):
    def size(n):
        d = n*(n-1)*(n-2)//2
        return n**4*((d-1).bit_length()+n)
    N = size(n+2)-1
    h = (2*N-1).bit_length()
    if n >= 128:
        assert 2*h+1 <= n
    print(json.dumps(dict(n=n,max_seed=N,address=h,fits=2*h+1 <= n),sort_keys=True))
