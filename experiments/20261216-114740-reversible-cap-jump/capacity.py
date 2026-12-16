"""Finite conditional jump probabilities for two destination choices."""
from jump import Caps, destinations
from math import comb
import json


def initial_padding(n,r):
    # Initial code before tabulating the 24 connected words on three
    # labels. The padded triple used 6*9*3=162 codes. K=2 here.
    layers = [[1]*(n+1)]
    for h in range(1,r//2+1):
        layer=[]
        for u in range(n+1):
            b = (2*h-1)*comb(u,2)*layers[-1][u-2] if u>=2 else 0
            if h>=2:
                if u>=2:
                    b+=comb(2*h-1,3)*comb(u,2)*layers[-2][u-2]
                if u>=3:
                    b+=comb(2*h-1,3)*comb(u,3)*162*layers[-2][u-3]
            layer.append(b)
        layers.append(layer)
    return layers[-1][-1]


for n,m,cap,cutoff in [(n,m,k,3*(n+m).bit_length()) for n,m,k in [(4,4,1),(6,6,1),(8,8,1),(12,12,1),(8,8,2),(20,20,2),
                (40,40,2),(60,60,2),(80,80,2),(100,100,2),(100,40,2),]]+[(100,100,2,29)]:
    M = Caps(n,m//2,cap).size
    base = initial_padding(n,m) if cap==2 else M
    D0,_,_ = destinations(n,m,cap,0)
    D,s,tables = destinations(n,m,cap,cutoff)
    print(json.dumps(dict(n=n,m=m,budget=m,cutoff=cutoff,cap=cap,s=s,full_support=tables is not None,
                          M=M,D=D,certified=(D>=M),conditional_jump=D/max(D,M),pooled_probability=D/(D+M),
                          initial_M=base,tree_D=D0,initial_probability=D0/(D0+base))),flush=True)
    destinations.cache_clear()
