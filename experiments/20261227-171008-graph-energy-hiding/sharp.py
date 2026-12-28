"""Separate reduced and nonreduced states at the one-gate product above height two."""
from itertools import product, permutations, combinations
import json
from six import reducible, outer, g, alphabet, relay
from reduce import action, same, essential, names
from collections import defaultdict, Counter

base=(0,1,2)
def canonical(word):
    # Include the single gate whose product is to be preserved.
    cols={}
    for i,gate in enumerate((base,)+word):
        for j,x in enumerate(gate):
            cols[x]=cols.get(x,0) | (1+(j==0))<<(2*i)
    return tuple(sorted(cols.values()))

def reduced():
    for line in open("fast-6-3-1.jsonl"):
        row=json.loads(line)
        if 'g' not in row:
            return
        w=tuple(map(tuple,row['g']))
        E=essential(w)
        if len(E)!=3:continue
        for t in E:
            a=(t,*sorted(E-{t}))
            if not same(w,(a,)):continue
            y=list(a)+sorted(names(w)-E)
            v=tuple(g(y.index(b),y.index(x),y.index(z)) for b,x,z in w)
            assert not reducible(v)
            yield v
            yield v[::-1]

def cores():
    # A nonidentity at length four has at most three extras by the repeated-role count.
    # Here we need an exact list, so check the 6-wire universe directly.
    letters=alphabet(set(range(6)))
    table=defaultdict(list)
    for a,b in product(letters,repeat=2):
        table[action((a,b),6)].append((a,b))
    for a,b in product(letters,repeat=2):
        for c,d in table[action((b,a,base),6)]:
            v=(a,b,c,d)
            assert same(v,(base,))
            yield v

def nonreduced(cores6):
    # Cores use exactly one extra. Port it to each of four names.
    pool=set(range(7))
    for v in cores6:
        if names(v)!=set(range(4)):continue
        for j in range(3,7):
            x=tuple(g(*(j if i==3 else i for i in a)) for a in v)
            for a in alphabet(pool):
                if len(names(x)|set(a))<6:continue
                for l,r in combinations(range(6),2):
                    w=list(x)
                    w.insert(l,a);w.insert(r,a)
                    w=tuple(w)
                    if not reducible(w) or not same(w,(base,)):continue
                    yield w

def main():
    c=list(cores())
    sizes=Counter(len(names(v)) for v in c)
    assert set(sizes)=={4}
    d={canonical(v):v for v in reduced()}
    buckets=defaultdict(set)
    for k,w in d.items():
        for i,u in outer(w):
            buckets[i,canonical(u)].add(k)
    non=set()
    for w in nonreduced(c):
        assert len(names(w))>=6
        for i,u in outer(w):
            non.add((i,canonical(u)))
    start=relay(3,4,5,6)+(base,)
    goal=relay(1,2,0,3)[:4]+((4,5,6),)*2
    assert same(start,goal) and len(names(start))==len(names(goal))==7
    seen={canonical(start)}
    assert seen<=d.keys()
    frontier=list(seen)
    bridge=False
    while frontier:
        key=frontier.pop()
        for i,u in outer(d[key]):
            item=(i,canonical(u))
            if item in non:bridge=True
            new=buckets[item]-seen
            frontier.extend(new);seen.update(new)
    print(json.dumps(dict(start=start,goal=goal,cores=sizes,reduced=len(d),
        reduced_reachable=len(seen),nonreduced_exteriors=len(non),
        reduced_exteriors=len(buckets),adjacent_nonreduced=bridge),sort_keys=True))
if __name__=="__main__":main()
