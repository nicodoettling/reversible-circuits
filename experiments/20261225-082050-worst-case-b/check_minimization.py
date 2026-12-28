"""Relabeling involution, residual bit dependence and affine slices."""
from collections import defaultdict, Counter
from itertools import product, permutations, combinations

from check_endpoint import apply, gate, report, tables


def disjoint(block):
    return len(set(i for g in block for i in g)) == 12


def color(block,n):
    if not disjoint(block):
        return int(block[0][-1] < n//2)
    return sum(a>b for a,b in combinations(block,2)) % 2


def psi(row,n):
    x,y,z = row
    return color(x,n) ^ (sum(c in (a,b) for a,b,c in zip(x,y,z)) % 2)


def relabel(row,n):
    x,_,_ = row
    pi = list(range(n))
    if disjoint(x):
        for a,b in zip(x[0],x[1]):
            pi[a],pi[b] = b,a
    else:
        pi = [(a+n//2)%n for a in range(n)]
    return tuple(tuple(gate(pi[a],pi[b],pi[c]) for a,b,c in w) for w in row)


def swap(row):
    x,y,z = row
    return y,x,z


def check_row(row,n):
    new = relabel(row,n)
    assert relabel(new,n) == row
    assert psi(row,n) != psi(new,n)
    if disjoint(row[0]):
        assert psi(swap(row),n) != psi(swap(new),n)
    return psi(row,n), psi(swap(row),n)


def small():
    n=4
    bits=tables(n)
    gates = [gate(a,b,c) for a,b in combinations(range(n),2)
             for c in range(n) if c not in (a,b)]
    groups=defaultdict(list)
    for x in product(gates,repeat=4):
        groups[apply(x,bits)].append(x)
    examples=0
    # Draw one explicit terminal representative of each fiber and
    # test every ordered pair as the two start words.
    for words in groups.values():
        for x,y in product(words,repeat=2):
            check_row((x,y,words[0]),n)
            examples+=1
    report("small relabeling", wires=n, products=len(groups), rows=examples)


def large():
    n = 12
    block = [gate(i,i+1,i+2) for i in range(0,n,3)]
    words = list(permutations(block))
    counts = Counter(check_row(row,n) for row in product(words,repeat=3))
    assert len(counts) == 4 and len(set(counts.values()))==1
    report("disjoint relabeling", cases=counts.total(),
           conditional_counts=[counts[a,b] for a,b in product(range(2),repeat=2)])


def affine():
    n = 4
    l = 2
    count = 0
    images = set()
    for b,a0,a1 in product(range(1<<n),repeat=3):
        v = (b, b^a0, b^a1, b^a0^a1)
        if len(set(v)) < 4:
            continue
        images.add(tuple(sorted(v)))
        count += 1
        assert all((v[i]^v[0])^(v[j]^v[0]) == v[i^j]^v[0]
                   for i,j in product(range(4),repeat=2))
    assert count <= 2**(n*(l+1))
    report("affine maps", k=n, l=l, injective=count, distinct_images=len(images))


if __name__ == "__main__":
    small()
    large()
    affine()
