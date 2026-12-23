"""Exact algebraic and finite kernel checks for action.pdf."""
import itertools as it
import json
from collections import defaultdict
from fractions import Fraction


def gates(n):
    return [(x,y,z) for x,y in it.combinations(range(n),2)
            for z in range(n) if z not in (x,y)]


def apply(g,x):
    a,b,c = g
    return x ^ (((x >> a) & (x >> b) & 1) << c)


def evaluate(w,x):
    for g in w[::-1]:
        x = apply(g,x)
    return x


for n in (4,5,6,8,10):
    letters = gates(n)
    count = 0
    for g in letters:
        a,b,c = g
        j = next(i for i in range(n) if i not in g)
        p,q = (a,b,j),(a,j,c)
        for x in range(1 << n):
            assert apply(g,x) == evaluate([p,q,p,q],x)
            assert evaluate([g]*4,x) == x
            count += 1
    print(json.dumps(dict(width=n, gates=len(letters), inputs=count),sort_keys=True))

letters = gates(4)
fibers = defaultdict(list)
gaps = {g:Fraction(0) for g in letters}
for word in it.product(letters,repeat=4):
    fibers[tuple(evaluate(word,x) for x in range(16))].append(word)
d = len(letters)
joint = Fraction(0)
for words in fibers.values():
    for g in letters:
        number = sum(w[0] == g for w in words)
        # One half-lazy update on this single window.
        for own,count in ((1,number),(0,len(words)-number)):
            p = (Fraction(own)+Fraction(number,len(words)))/2
            gaps[g] += count*abs(p*d-1)/(2*d**4)
            joint += count*abs(p-Fraction(1,d))/(2*d**4)
assert sum(gaps.values())/d == joint and max(gaps.values()) <= d*joint
print(json.dumps(dict(width=4,r=4,steps=1,words=d**4,fibers=len(fibers),
                      joint=str(joint),chosen=str(max(gaps.values()))),sort_keys=True))
