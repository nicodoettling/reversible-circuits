"""Exact parity and calibration identities. The alphabet and length here are tiny."""
from collections import defaultdict
from fractions import Fraction as Q
import itertools
import json
from sharp import permutation, compose, letters


def emit(**data):
    print(json.dumps(data, default=str, sort_keys=True))


def experiment(length, b):
    gates = {key: permutation(key,3) for key in letters(3)}
    words = list(itertools.product(gates,repeat=length))
    cells = []
    for i in range(length-3):
        part = defaultdict(list)
        for word in words:
            a,d,e,f = map(gates.get,word[i:i+4])
            tag = word[:i], compose(compose(a,d),compose(e,f)), word[i+4:]
            part[tag].append(word)
        cells.append({x: group for group in part.values() for x in group})
    def refill(row, part):
        groups = {}
        for x,mass in row.items():
            state = part[x][0]
            groups[state] = groups.get(state,0)+mass
        return {x:v/len(part[state]) for state,v in groups.items() for x in part[state]}
    def advance(row):
        new = defaultdict(Q)
        for x,c in row.items():
            new[x] += c/2
        for part in cells:
            for x,c in refill(row,part).items():
                new[x] += c/(2*len(cells))
        assert sum(new.values()) == 1
        return new
    def parity(values):
        seq = [x-y for x,y in values]
        changes = [x-y for x,y in zip(seq,seq[1:])]
        signs = [int(a>0) for a in changes]
        win = Q()
        for j,flip in enumerate(signs):
            for a,c in itertools.product(range(2),repeat=2):
                response = values[j+c][a]
                win += (response if a^c^flip else 1-response)/(4*b)
        assert win == Q(1,2)+sum(map(abs,changes))/(4*b)
        assert sum(changes)==seq[0]-seq[-1]
        return seq,win
    diag = [[Q(),Q()] for _ in range(b+1)]
    count = 0
    chosen = None
    for x,part in itertools.product(words,cells):
        row = {x: Q(1)}
        updated = refill(row,part)
        tables = []
        for j in range(b+1):
            tables.append((row,updated))
            for a,values in enumerate(tables[-1]):
                diag[j][a] += values[x]/(len(words)*len(cells))
            if j<b:
                row,updated = advance(row),advance(updated)
        for y in row:
            values = [(a.get(y,Q()),c.get(y,Q())) for a,c in tables]
            seq,win = parity(values)
            count += 1
            if seq[0]==0 and win>Q(1,2)+abs(seq[-1])/(4*b) and chosen is None:
                chosen = x,cells.index(part),y,seq,win
    cal,success = parity(diag)
    emit(length=length, b=b, test="all reachable endpoint pairs", roots=len(words),
         marks=len(cells), triples=count, equality_calibration=cal, success=success)
    if length==4:
        assert chosen is None
        return
    x,i,y,seq,win = chosen
    scale = len(words)*len(cells)
    f = [z/scale for z in seq]
    rf,rg = f[0]-f[-1],cal[0]-cal[-1]
    assert rg>0
    num = [rg*u-rf*v for u,v in zip(f,cal)]
    assert num[0]==num[-1]
    assert sum(abs(a-c) for a,c in zip(num,num[1:]))>0
    emit(length=length,b=b,test="variation and calibration", root=x,
         mark=i+1,target=y, indicator_response=f, mixed_response=[z/(rg+abs(rf)) for z in num],
         sign_gain=(win-Q(1,2))/scale, hidden_gain=abs(f[0]-f[-1])/(4*b))


if __name__=="__main__":
    experiment(4,8)
    experiment(5,8)

