"""The full fixed finite-coset compiler. Absolute constants are impractical."""
from collections import deque
from functools import lru_cache
from pathlib import Path
from secrets import randbits
import sys

import currents_v1 as literal

ROOT = Path(__file__).resolve().parents[3]
POS = ROOT / "research-campaigns/k144-hardness-linear-20261129/intake/positive"
sys.path.insert(0, str(POS / "campaign/intake/previous/experiment/r1-model"))
sys.path.insert(0, str(POS / "experiment/coordinator"))
import column_decision_v1 as short
import k144_v1 as native

CONSTANT = tuple(a for a,g in enumerate(literal.SYMBOLS) if g[3] != "G")
NO_SHIFT = tuple(a for a,g in enumerate(literal.SYMBOLS) if g[3] != "B")


def apply_point(s, word, point):
    gates = tuple(literal.SYMBOLS[a] for a in word)
    return native.eval_word(s, gates, tuple(point))


def singer_relation(h=0, i=0, j=1):
    g = literal.shear(h,i,j,(("A","G"),"A"))
    sing = tuple(literal.ID[t,x,y,"I"] for t in range(6) if t != h
                 for x,y in ((0,1),(1,2),(2,0)))
    return (g + sing)*7 + (literal.ID[h,i,j,"A"],)


def crossing_prefix(rank):
    # u on h's block 2 never changes; t's block 2 supplies nonzero padding.
    drive_h = (literal.ID[0,0,1,"B"], literal.ID[0,1,0,"I"])
    drive_t = (literal.ID[1,1,0,"B"], literal.ID[1,0,1,"I"])
    inject = literal.controlled(0,0,2,1,1)
    return (drive_h + drive_t + inject)*rank


def crossing_probes(s, rank):
    if not 1 <= rank < s:
        raise ValueError("rank outside nonwrapping range")
    # The t control first block in its chosen ordering is original block 1.
    base = (1 << (2*s), 1 << (2*s), 1, 1, 1, 1)
    return [base]+[(base[0], base[1] ^ (1 << (s+i)), *base[2:]) for i in range(rank)]


def difference_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            pivot = v.bit_length()-1
            if pivot not in basis:
                basis[pivot] = v
                break
            v ^= basis[pivot]
    return len(basis)


def point_signature(s, word):
    # A signature is a matrix only after coordinate independence/additivity.
    return tuple(tuple(apply_point(s,word,tuple(1<<i if t==h else 1 for t in range(6)))[h]
                       for i in range(3*s)) for h in range(6))


def apply_matrix(cols, v):
    result = 0
    while v:
        low = v & -v
        result ^= cols[low.bit_length()-1]
        v ^= low
    return result


def compose(left, right):
    return tuple(tuple(apply_matrix(l, v) for v in r) for l,r in zip(left,right))


def copy_trajectory(f, s, word):
    start = [[f.var(i%s) for i in range(3*s)] for h in range(6)]
    for field in start:
        f.require(short.any_bits(f,s,field))
    fields = start
    for a in reversed(word):
        h,i,j,c = literal.SYMBOLS[a]
        change = short.coefficient_bits(f,s,c,fields[h][j*s:(j+1)*s],fields,h)
        new = fields[h].copy()
        for col,delta in enumerate(change):
            n = i*s+col
            new[n] = f.xor(col,new[n],delta)
        fields = fields.copy()
        fields[h] = new
    return start, fields


def nonlinear_witness(s, word, h, additive):
    """Existence of an invalid separated/additive output, using same-column gates."""
    f = short.Formula()
    x, fx = copy_trajectory(f,s,word)
    y, fy = copy_trajectory(f,s,word)
    if additive:
        z, fz = copy_trajectory(f,s,word)
        for i in range(3*s):
            f.equal(f.xor(i%s,x[h][i],y[h][i]),z[h][i])
        diff = [f.xor(i%s,f.xor(i%s,fx[h][i],fy[h][i]),fz[h][i]) for i in range(3*s)]
    else:
        for a,b in zip(x[h],y[h]):
            f.equal(a,b)
        diff = [f.xor(i%s,a,b) for i,(a,b) in enumerate(zip(fx[h],fy[h]))]
    f.require(short.any_bits(f,s,diff))
    return short.satisfiable(f)


def short_linear(s, word):
    word = short.cancel(tuple(word))
    if all(a in CONSTANT for a in word):
        return point_signature(s,word)
    for h in range(6):
        if nonlinear_witness(s,word,h,False) or nonlinear_witness(s,word,h,True):
            return None
    return point_signature(s,word)


def subgroup_words(s, symbols=NO_SHIFT):
    reps = [()]
    todo = deque([()])
    while todo:
        old = todo.popleft()
        for a in symbols:
            candidate = old+(a,)
            if all(not short.identity(s,candidate+w[::-1]) for w in reps):
                reps.append(candidate)
                todo.append(candidate)
    return tuple(reps)


def induced_domain(s, centers, reps, alphabet=range(144)):
    """Compact actual vertices (center index, subgroup rep) before deduplicating."""
    centers = tuple(dict.fromkeys(centers))
    lookup = {mat:i for i,mat in enumerate(centers)}
    @lru_cache(maxsize=None)
    def delta(x):
        return short_linear(s,x)

    def equivalent_centers(i,j,letters):
        for k,other in enumerate(reps):
            bridge = delta(reps[j] + letters + other[::-1])
            if bridge is not None:
                t = lookup.get(compose(centers[i],bridge))
                if t is not None:
                    yield (t,k)

    names = {}
    for i in range(len(centers)):
        for j in range(len(reps)):
            if (i,j) not in names:
                for pair in equivalent_centers(i,j,()):
                    names[pair] = (i,j)
    adjacency = {}
    for i,j in dict.fromkeys(names.values()):
        row = {}
        for a in alphabet:
            targets = {names[pair] for pair in equivalent_centers(i,j,(a,))}
            if len(targets) > 1:
                raise RuntimeError("failed vertex identification")
            if targets:
                row[a] = targets.pop()
        adjacency[i,j] = row
    identity = point_signature(s, ())
    if identity not in lookup:
        raise ValueError("center list must contain identity")
    return names[lookup[identity], 0], adjacency


def sample_domain(root, adjacency, length, security, bits):
    layers = [{u: int(u==root) for u in adjacency}]
    for _ in range(length):
        previous = layers[-1]
        layers.append({u:sum(previous[v] for v in row.values()) for u,row in adjacency.items()})
    rank = literal.choice(layers[-1][root], security, bits)
    word = []
    current = root
    for rem in reversed(range(length)):
        for a,v in sorted(adjacency[current].items()):
            count = layers[rem][v]
            if rank < count:
                word.append(a)
                current = v
                break
            rank -= count
        else:
            raise RuntimeError("unranking exhausted a nonempty interval")
    return tuple(word)


def sample(s, bits=randbits):
    if type(s) is not int or s<15:
        raise ValueError("s must be at least 15")
    m = 36*s
    safety = 18*s + (m+1).bit_length() + 8
    reps = subgroup_words(s)
    centers = [point_signature(s,())]
    for _ in range(m):
        a = CONSTANT[literal.choice(len(CONSTANT),safety,bits)]
        centers.append(compose(centers[-1],point_signature(s,(a,))))
    root, adjacency = induced_domain(s,centers,reps)
    return sample_domain(root,adjacency,m,18*s,bits)
