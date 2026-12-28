"""Independent exact replay using full permutation tables at four and five wires."""
from collections import Counter
import itertools
import json


def letters(n):
    v = "abcde"[:n]
    return [t+a+b for t in v for a,b in itertools.combinations(v,2) if t not in (a,b)]


def permutation(gate, n):
    t,a,b = [1 << (ord(i)-ord('a')) for i in gate]
    return tuple(x ^ (t if x & a and x & b else 0) for x in range(1 << n))


def compose(a,b):
    return tuple(a[i] for i in b)


def incidence(n):
    G = {g: permutation(g,n) for g in letters(n)}
    P = compose(G["abc"],G["bad"])
    changes = [y ^ x for x,y in enumerate(P)]
    support = [i for i in range(n) if any(
         (changes[x] >> i) & 1 or changes[x] != changes[x ^ (1<<i)]
         for x in range(1<<n))]
    assert support == list(range(4)) and P not in G.values()
    triples = Counter(compose(a,compose(b,c)) for a,b,c in itertools.product(G.values(),repeat=3))
    assert P not in triples
    out = {}
    for c,w in G.items():
        for a,z in G.items():
            m = triples[compose(z,compose(P,w))]
            if m:
                out["L"+c,"R"+a] = m
    return out


def connected(edges, start):
    block = {start}
    while True:
        add = {j for e in edges if block.intersection(e) for j in e} - block
        if not add:
            return block
        block |= add


def main():
    core,full=incidence(4),incidence(5)
    extra={e:m for e,m in full.items() if "e" in "".join(e)}
    assert full == core | extra and len(core)==17 and len(extra)==22
    a,b="Lbad","Rabc"
    x,y=connected(extra,a),connected(extra,b)
    assert not x.intersection(y)
    assert {i for e in extra for i in e}==x|y
    assert {i for i in x|y if 'e' not in i}=={a,b}
    c=connected(full,a)
    assert b in c and c=={i for e in full for i in e}
    print(json.dumps({"product":["abc","bad"],"no_triple":True, "hubs":[a,b],
          "internal_multiplicity":sum(core.values()),
          "external_per_wire":[sum(m for (l,r),m in extra.items() if l in side)
                               for side in (x,y)],
          "internal_edges":[[l,r,m] for (l,r),m in core.items()],
          "external_edges":[[l,r,m] for (l,r),m in extra.items()],
          "first_branch":sorted(x),"second_branch":sorted(y)}))


if __name__=="__main__":
    main()
