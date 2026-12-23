"""Finite checks for the positive layer reductions."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, prod, lcm
import json
import sys


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def gate(a, b, t):
    assert len({a,b,t}) == 3
    return (min(a,b), max(a,b), t)


def alphabet(n):
    return [gate(a,b,t) for a,b in combinations(range(n),2) for t in range(n)
            if t not in (a,b)]


def apply(state,word):
    for a,b,t in reversed(word):
        if (state >> a) & (state >> b) & 1:
            state ^= 1 << t
    return state


def table(n, word):
    return tuple(apply(x, word) for x in range(1 << n))


def fibers(n):
    cells = defaultdict(list)
    for w in product(alphabet(n), repeat=4):
        cells[table(n, w)].append(w)
    return {w: cell for cell in cells.values() for w in cell}


def layers(M):
    return [list(range(a, M-3, 4)) for a in range(min(M-3, 4))]


def replace(w, i, v):
    return w[:i] + v + w[i+4:]


def layer_options(w, phase, cells):
    out = [w]
    for i in phase:
        out = [replace(x, i, v) for x in out for v in cells[w[i:i+4]]]
    return out


def check_projection():
    # Verify the operator formulas on point masses by exact arithmetic.
    for bases in [(1,), (2,), (1, 3), (2, 3, 2), (1, 3, 4, 2)]:
        space = list(product(*(range(b) for b in bases)))
        k = len(bases)

        def refresh(row, j):
            nxt = Counter()
            for u, weight in row.items():
                for v in range(bases[j]):
                    nxt[u[:j]+(v,)+u[j+1:]] += weight / bases[j]
            return nxt

        def avg(row, ids):
            if not ids:
                return row
            out = Counter()
            for j in ids:
                for v, weight in refresh(row,j).items():
                    out[v] += weight / len(ids)
            return out

        for u in space:
            point = Counter({u: Q(1)})
            full = point
            for j in range(k):
                full = refresh(full,j)
            assert all(full[x] == Q(1,len(space)) for x in space)
            for i in range(k):
                assert refresh(full,i) == full
                a = c = point
                for r in range(6):
                    a1 = refresh(a,i)
                    c1 = refresh(c,i)
                    assert all(a[t]-a1[t] == Q(k-1,k)**r*(c[t]-c1[t]) for t in space)
                    a = avg(a, range(k))
                    c = avg(c, [j for j in range(k) if j != i])
        report(test="projections", bases=bases, identities=len(space)*k*6)


def check_schedules():
    for w in (1, 2, 4, 5, 6):
        # Schedule 0 holds. Each redraw has weight one. Holds have weight w.
        last = Counter()
        tot = 0
        for seq in product(range(w+1), repeat=w):
            mass = w**seq.count(0)
            tot += mass
            for i in range(1,w+1):
                final = next((j for j in reversed(seq) if j and abs(i-j)<=3), None)
                if final == i:
                    last[i] += mass
        assert tot == (2*w)**w
        for i in range(1,w+1):
            h = sum(abs(i-j)<=3 for j in range(1,w+1))
            assert Q(last[i],tot) == (1-(1-Q(h,2*w))**w)/h
        report(test="last_touch", w=w, sequences=(w+1)**w, mass=tot,
               probability=[str(Q(last[i],tot)) for i in range(1,w+1)])


def check_placement():
    # Distinct and nonuniform source weights, including old support inside S.
    trials = 0
    for C in range(1,8):
        for size in range(1,C+1):
            for subset in combinations(range(C),size):
                for b in range(1,size+1):
                    for support in combinations(range(C),b):
                        perm = list(range(C))
                        unused = [u for u in subset if u not in support]
                        for u in support:
                            if u not in subset:
                                v = unused.pop()
                                perm[u], perm[v] = perm[v], perm[u]
                        assert sorted(perm)==list(range(C))
                        mass = Counter()
                        for j in range(size):
                            shift = dict(zip(subset, subset[j:]+subset[:j]))
                            dest = [shift.get(z,z) for z in perm]
                            assert sorted(dest)==list(range(C))
                            for idx, z in enumerate(support):
                                mass[dest[z]] += idx+1
                        assert set(mass)==set(subset) and set(mass.values())=={b*(b+1)//2}
                        trials += 1
    report(test="placement", trials=trials, max_radix=7)


def check_control(cells):
    # All products of two length-four windows on three wires.
    n = 3
    pairs = count = 0
    all_cells = list({cell[0]:cell for cell in cells.values()}.values())
    for c1,c2 in product(all_cells, repeat=2):
        words = [a+b for a,b in product(c1,c2)]
        C = len(words)
        assert all(table(n,w)==table(n,words[0]) for w in words)
        assert words==layer_options(words[0],[0,4],cells)
        # Arbitrary deterministic table. The calculation checks stochasticity,
        # symmetry and the conditional rank representation only.
        values = (0,1,1,7,8,19,87,203)
        step = Counter((s*v)%C for v in values for s in (-1,1))
        assert all(step[z]==step[-z%C] for z in step)
        col = Counter()
        for u in range(C):
            for z,m in step.items():
                col[(u+z)%C] += m
            assert divmod(u,len(c2))==(c1.index(words[u][:4]),c2.index(words[u][4:]))
        assert set(col.values())=={2*len(values)} and len(col)==C
        count += C
        pairs += 1
    report(test="reversible_layer", n=n, labels=pairs, words=count, checked_inputs=8*count)


def entropy(numerators, denom):
    return sum(-(v/denom)*log(v/denom) for v in numerators if v)


def check_entropy(M, cells):
    # T=1. K rows are exact integer multiples of 1/B. Use K^2 for the
    # information decrement; entropy itself uses floating point logarithms.
    n = 3
    W = list(product(alphabet(n), repeat=M))
    pos = {w:i for i,w in enumerate(W)}
    w = M-3
    scale = lcm(*(len(c) for c in cells.values()))
    B = 2*w*scale
    rows = []
    for i,x in enumerate(W):
        row = Counter({i:w*scale})
        for j in range(w):
            cell = cells[x[j:j+4]]
            for v in cell:
                row[pos[replace(x,j,v)]] += scale//len(cell)
        assert sum(row.values())==B
        rows.append(row)
    for i,row in enumerate(rows):
        assert all(m==rows[j][i] for j,m in row.items())
    h1 = sum(entropy(row.values(),B) for row in rows)/len(W)
    h2 = 0
    for row in rows:
        counts = defaultdict(int)
        for j,a in row.items():
            for z,b in rows[j].items():
                counts[z] += a*b
        assert sum(counts.values())==B*B
        h2 += entropy(counts.values(), B*B)
    h2 /= len(W)

    def cost(phase):
        # Conditional entropy H(Y|Z) via cells of X with the same label Z.
        used = set()
        total = 0
        for x in W:
            if x in used:
                continue
            members = layer_options(x,phase,cells)
            counts = Counter()
            for u in members:
                assert u not in used
                used.add(u)
                counts.update(rows[pos[u]])
            mass = B*len(members)
            assert sum(counts.values())==mass
            total += len(members)*entropy(counts.values(),mass)
        assert len(used)==len(W)
        return total/len(W)-h1

    individual = [cost([i]) for i in range(w)]
    block = [cost(L) for L in layers(M)]
    assert all(-1e-10<=v<=sum(individual[j] for j in L)+1e-10
               for v,L in zip(block,layers(M)))
    assert sum(individual)<=2*w*(h2-h1)+1e-9
    assert h2-h1<=M*log(3)/2+1e-10
    report(test="entropy",M=M,rows=len(W),step_denominator=B,T=1,
           drop=h2-h1,layer_information=block,sum_single=sum(individual),
           upper=2*w*(h2-h1))


def check_insertions(cells):
    n = 3
    # A fixed word with four complete blocks and two trailing gates.
    gates = alphabet(n)
    W = (gates[0],gates[1],gates[2],gates[1])*4 + tuple(gates[:2])
    m = len(W)
    blocks = list(range(0,m-3,4))
    total = aligned = tails = cross = 0
    for j in range(m-3):
        choice = next(v for v in cells[W[j:j+4]] if v!=W[j:j+4])
        V = replace(W,j,choice)
        hit = [i for i in blocks if abs(i-j)<=3]
        other = [i for i in blocks if i not in hit]
        if j in blocks:
            assert layer_options(W,hit,cells)==layer_options(V,hit,cells)
            aligned += 1
            continue
        if j+4>blocks[-1]+4:
            tails += 1
        else:
            cross += 1
        options = layer_options(W,other,cells)
        vol = prod(len(cells[W[i:i+4]]) for i in other)
        assert len(set(options))==vol
        assert {replace(x,j,choice) for x in options}==set(layer_options(V,other,cells))
        left = layer_options(W,hit,cells)
        right = layer_options(V,hit,cells)
        for a,b in product(left,right):
            x = a
            moves = []
            for i in hit:
                moves.append((i,W[i:i+4]))
            moves.append((j,choice))
            moves.extend((i,b[i:i+4]) for i in hit)
            assert len(moves)<=5
            for i,v in moves:
                assert v in cells[x[i:i+4]]
                assert all(abs(i-r)>=4 for r in other)
                x = replace(x,i,v)
            assert x==b
            total += 1
    assert aligned and cross and tails
    report(test="block_preprocessing",n=n,m=m,aligned=aligned,cross=cross,
           with_tail=tails,paired_routes=total)


if __name__ == "__main__":
    report(python=sys.version.split()[0], random=False)
    cells = fibers(3)
    check_projection()
    check_schedules()
    check_placement()
    check_control(cells)
    check_insertions(cells)
    for M in (4,5,8):
        check_entropy(M,cells)
