"""Exact probability and operator checks for the two-block note."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, prod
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


def rows_native(M, cells):
    words = list(product(alphabet(3), repeat=M))
    pos = {w: i for i,w in enumerate(words)}
    w = M-3
    d = lcm(*(len(cell) for cell in cells.values()))
    rows = []
    for i, x in enumerate(words):
        row = Counter({i: w*d})
        for j in range(w):
            choices = cells[x[j:j+4]]
            for a in choices:
                y = x[:j]+a+x[j+4:]
                row[pos[y]] += d // len(choices)
        assert sum(row.values()) == 2*w*d
        rows.append(row)
    for i,row in enumerate(rows):
        for j,m in row.items():
            assert rows[j][i] == m
    tables = [table(3, x) for x in words]
    assert all(tables[i] == tables[j] for i,row in enumerate(rows) for j in row)
    return 2*w*d, rows


def power(rows, a, r):
    # Integer powers before dividing by the common row scale to the power r.
    for _ in range(r):
        a = [sum(w*a[j] for j,w in row.items()) for row in rows]
    return a


def square(a):
    return [v*v for v in a]


def minus(a,b):
    return [x-y for x,y in zip(a,b)]


def mult(c,a):
    return [c*x for x in a]


def variance(rows,B,a,r):
    return minus(mult(B**r,power(rows,square(a),r)),square(power(rows,a,r)))


def operator_checks(M,cells):
    B,rows = rows_native(M,cells)
    n = len(rows)
    b,r = 2,3
    T = b*r
    checked = 0
    # Fixed integer vectors test quadratic identities. There is no search.
    for f in [[1]*n, list(range(n)), [v%7 for v in range(n)]]:
        seq = [f]
        for j in range(T+1):
            seq.append(power(rows,seq[-1],1))
        # All second moments have common denominator B**(2*(T+1)).
        moments = []
        for j in range(T+1):
            moments.append(mult(B**j,power(rows,square(seq[T+1-j]),j)))
        for j in range(1,T+1):
            diff = minus(moments[j], moments[j-1])
            v = variance(rows,B,seq[T+1-j],1)
            assert diff == mult(B**(j-1),power(rows,v,j-1))
            assert min(diff)>=0
            checked += n
        for j in range(r-1):
            v = seq[T+1-(j+2)*b]
            A = variance(rows,B,power(rows,v,b),b)
            C = mult(B**b,power(rows,variance(rows,B,v,b),b))
            assert [x+y for x,y in zip(A,C)] == variance(rows,B,v,2*b)
            for u,inc in enumerate((A,C)):
                h = (j+u)*b
                diff = minus(moments[h+b],moments[h])
                exact = mult(B**(j*b),power(rows,inc,j*b))
                assert diff==exact and min(exact)>=0
                # Check the weighted forward and reverse root averages.
                weights = [x%11 for x in range(n)]
                rev = power(rows,weights,j*b)
                assert sum(x*y for x,y in zip(diff,weights)) == (
                    B**(j*b)*sum(x*y for x,y in zip(inc,rev)))
                checked += n
        x = power(rows,f,b)
        A = variance(rows,B,x,b)
        C = mult(B**b,power(rows,variance(rows,B,f,b),b))
        assert sum(C)-sum(A)==sum(square(minus(mult(B**(2*b),f),power(rows,x,b))))
    report(test="operator_identities",n=3,M=M,words=n,scale=B,b=b,r=r,
           T=T,transition_entries=sum(map(len,rows)),moment_cells=checked)


def schedule_checks():
    # 0 denotes a hold of multiplicity w. The mark and starts here are 1-based.
    for w,J,T in [(1,(1,),4),(4,(1,),4),(8,(1,8),5),(11,(2,9),4),
                  (15,(1,8,15),4)]:
        H = [set(j for j in range(1,w+1) if abs(i-j)<=3) for i in J]
        assert all(not a&b for a,b in combinations(H,2))
        seen = Counter()
        for seq in product(range(w+1),repeat=T):
            first = tuple(next((j for j in seq if j in a),0) for a in H)
            seen[first] += w**seq.count(0)
        total = (2*w)**T
        assert sum(seen.values()) == total
        all_hit = [mass for row,mass in seen.items() if 0 not in row]
        assert all_hit and len(set(all_hit)) == 1
        assert len(all_hit) == prod(map(len,H))
        for j, a in enumerate(H):
            missed = sum(m for u,m in seen.items() if u[j]==0)
            assert Q(missed,total)==(1-Q(len(a),2*w))**T
        fail = Q(sum(m for u,m in seen.items() if all(a!=b for a,b in zip(u,J))),total)
        upper = prod(1-Q(1,len(a)) for a in H)+sum((1-Q(len(a),2*w))**T for a in H)
        assert fail <= upper
        report(test="first_contacts",w=w,J=J,T=T,schedules=(w+1)**T,
               complete_first_choices=len(all_hit),exact_masses=True)


def physical_checks(cells):
    digits = list(cells)
    middle = tuple(alphabet(3))
    # Two separated starts, followed by overlapping updates.
    patterns = [
        ((0,7,3,4), (0,7)),
        ((7,0,2,6), (0,7)),
        ((1,7,3,4), (7,)),
        ((5,0,2,3), (0,)),
    ]
    for starts, success in patterns:
        answers = {}
        for a,b in product(digits,repeat=2):
            x = a+middle+b
            key = tuple(cells[u][0] if j in success else u for j,u in [(0,a),(7,b)])
            y = x
            for j,h in zip(starts,[5,9,13,22]):
                cell = cells[y[j:j+4]]
                y = y[:j] + cell[h%len(cell)] + y[j+4:]
            assert table(3,x) == table(3,y)
            assert answers.setdefault(key,y) == y
        report(test="native_coalescence",M=11,n=3,starts_zero_based=starts,
               successful=success,word_pairs=len(digits)**2,fixed_contexts=len(answers))


def hash_checks():
    # Verify the collision identity for actual rectangular rank sets.
    for bases, free, ell in [((1,),(),0), ((2,2),(0,),1),
                              ((2,3),(0,1),2), ((3,2,2),(1,2),2)]:
        C = prod(bases)
        D = (C-1).bit_length()
        values = [i for i,row in enumerate(product(*(range(v) for v in bases)))
                  if all(x==0 for j,x in enumerate(row) if j not in free)]
        N = len(values)
        total = count = 0
        for H in product(range(2**D),repeat=ell):
            masses = Counter(tuple((v&h).bit_count()%2 for h in H) for v in values)
            total += sum(w*w for w in masses.values())
            count += 1
        exact = Q(total,count*N*N)
        assert exact == Q(1,N)+(1-Q(1,N))/2**ell
        report(test="public_matrix",radices=bases,free=free,output_bits=ell,
               matrices=count,conditional_support=N,mean_collision=exact)


def cover_checks():
    # In a whole group alphabet, covering all interior prefix coordinates
    # supplies a common component of each row. Count schedules by bit masks.
    for M in [4,5,8,11]:
        w = M-3
        b = M*M
        prob = Counter({0:1})
        for _ in range(b):
            updated = Counter()
            for u,m in prob.items():
                updated[u] += w*m
                for j in range(w):
                    updated[u|(7<<j)] += m
            prob = updated
        denom = (2*w)**b
        assert sum(prob.values())==denom
        missed = 1-Q(prob[(1<<(M-1))-1],denom)
        assert missed<=(M-1)*(1-Q(1,2*w))**b
        assert missed<Q(1,2)
        report(test="whole_group_cover",M=M,block=b,masks=len(prob),
               upper_ratio_display=float(missed/(1-missed)),exact_bound=True)


if __name__ == "__main__":
    report(python=sys.version.split()[0], random=False)
    cells = fibers(3)
    for M in (4,5,6):
        operator_checks(M,cells)
    schedule_checks()
    physical_checks(cells)
    hash_checks()
    cover_checks()
