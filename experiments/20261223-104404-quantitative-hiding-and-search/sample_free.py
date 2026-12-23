"""Exact sampling in a free product of d involutions, indexed 0,...,d-1.

Words are in written order. When indexing Toffolis the physical
action is rightmost first. There is no commutation in free reduction.
"""
from random import SystemRandom
import argparse
import json


def reduce_word(word):
    stack=[]
    for a in word:
        if stack and stack[-1]==a:
            stack.pop()
        else:
            stack.append(a)
    return tuple(stack)


class FreeSampler:
    """Uniform length-m words reducing to the supplied reduced list."""

    def __init__(self,d,m,target):
        target=tuple(target)
        if d<2 or m<0 or any(not 0<=z<d for z in target):
            raise ValueError("use d>=2, m>=0 and symbols in [0,d)")
        if target!=reduce_word(target):
            raise ValueError("target must already be reduced")
        self.target=target
        self.d=d
        self.m=m
        self.counts=[[1]]
        for _ in range(m):
            prev=self.counts[-1]+[0,0]
            self.counts.append([d*prev[1]]+
                [prev[j-1]+(d-1)*prev[j+1] for j in range(1,len(prev)-1)])
        self.total=self.counts[m][len(target)] if len(target)<=m else 0

    def decode(self,index):
        if not 0<=index<self.total:
            raise IndexError(index)
        ans=[]
        stack=[]
        for t in range(self.m,0,-1):
            common=0
            while (common<min(len(stack),len(self.target))
                   and stack[common]==self.target[common]):
                common+=1
            h=len(stack)+len(self.target)-2*common
            toward=None
            if h:
                toward=(stack[-1] if common<len(stack) else self.target[common])
            near=self.counts[t-1][h-1] if h else 0
            if index<near:
                a=toward
            else:
                far=self.counts[t-1][h+1]
                a,index=divmod(index-near,far)
                if toward is not None and a>=toward:
                    a+=1
            ans.append(a)
            if stack and stack[-1]==a:
                stack.pop()
            else:
                stack.append(a)
        assert tuple(stack)==self.target and index==0
        return tuple(ans)

    def sample(self,rng=None):
        if not self.total:
            raise ValueError("empty fiber")
        rng=rng if rng is not None else SystemRandom()
        return self.decode(rng.randrange(self.total))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("alphabet",type=int)
    p.add_argument("length",type=int)
    p.add_argument("target",type=int,nargs="*")
    args=p.parse_args()
    s=FreeSampler(args.alphabet,args.length,args.target)
    print(json.dumps({"count":s.total,"word":s.sample()}))
