"""Exact finite checks of local word equalities and a Markov-chain certificate.

Standard library only. Tuples (a,b,t) denote positive Toffolis. For direct
all-state checks, each integer is a bit column indexed by the input state.
No statistical sampling or cryptographic testing is used.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial
import json
import sys


def report(**fields):
    print(json.dumps(fields, sort_keys=True, default=str), flush=True)


def alphabet(n):
    return [(u, v, t) for u, v in combinations(range(n), 2)
            for t in range(n) if t != u and t != v]


def variables(n):
    return tuple(sum(1 << x for x in range(1 << n) if (x >> i) & 1)
                 for i in range(n))


def evaluate(state, word):
    buf = list(state)
    for a, b, t in reversed(word):
        buf[t] ^= buf[a] & buf[b]
    return tuple(buf)


def literal(n, word):
    cols = [0]*n
    for row in range(1 << n):
        y = row
        for a,b,t in reversed(word):
            if (y >> a) & (y >> b) & 1:
                y ^= 1 << t
        for i in range(n):
            cols[i] |= ((y >> i) & 1) << row
    return tuple(cols)


BACK = tuple((0, 1+j, 1+(j+1) % 5) for j in range(5))
A, B = (0, 7, 6), (0, 6, 7)
SIGNS = ((A,B,A), (B,A,B))


def interleave(chain, red, indices):
    it = iter(chain)
    jt = iter(red)
    return tuple(next(jt) if i in indices else next(it)
                 for i in range(len(chain)+len(red)))


def one_path_patterns(n):
    v = variables(n)
    desired = defaultdict(set)
    kinds = {}
    for h in range(5):
        for k in range(4):
            path = tuple(BACK[(h+j)%5] for j in range(4-k))
            for signed in SIGNS:
                for pos in combinations(range(4),k):
                    w = interleave(path,signed[:k],pos)
                    target = evaluate(v,w)
                    assert target == literal(n,w)
                    assert kinds.setdefault(target,k) == k
                    desired[target].add(w)
    return desired,kinds


def partitions(m, upper=4):
    if m == 0:
        yield ()
    for k in range(1,min(upper,m)+1):
        for tail in partitions(m-k,k):
            yield (k,)+tail


def shuffles(lists):
    if not any(lists):
        yield ()
    for i,seq in enumerate(lists):
        if seq:
            for suffix in shuffles(lists[:i]+(seq[1:],)+lists[i+1:]):
                yield (seq[0],)+suffix


def disjoint_patterns(n):
    assert n>=9
    v = variables(n)
    desired,kinds = defaultdict(set),{}
    a,b = (0,1,2),(0,2,1)
    for k in range(4):
        for split in partitions(4-k):
            start = 3 if k else 1
            blocks = []
            size = factorial(4)//factorial(k)
            for h in split:
                blocks.append(tuple((0,j,j+1) for j in range(start,start+h)))
                start += h+1
                size //= factorial(h)
            assert start<=n
            for marker in ((a,b,a),(b,a,b)):
                for w in shuffles(tuple(blocks)+(marker[:k],)):
                    target = evaluate(v,w)
                    assert target == literal(n,w)
                    # The same literal product may have two abstract roles
                    # when a single marker is also a one-letter path.
                    kinds[k,target] = k
                    desired[k,target].add(w)
            assert len(desired[k,target]) == size*(1+(k==3))
    return desired,kinds


def local_fibers(n, multiple=False):
    """Enumerate all alternate factorizations over the full n-wire alphabet."""
    g = alphabet(n)
    v = variables(n)
    pairs = defaultdict(list)
    for a,b in product(g,repeat=2):
        pairs[evaluate(v,(a,b))].append((a,b))
    desired,kinds = (disjoint_patterns if multiple else one_path_patterns)(n)
    answer = {}
    counts = Counter()
    for label, predicted in desired.items():
        target = label[1] if multiple else label
        # (a b)(c d) = target iff (c d) = b a target.
        actual = set()
        for a,b in product(g, repeat=2):
            u,vv,t = a
            j,k,l = b
            cols = list(target)
            cols[t] ^= cols[u] & cols[vv]
            cols[l] ^= cols[j] & cols[k]
            for right in pairs.get(tuple(cols), ()):
                word = (a,b)+right
                assert evaluate(v,word) == target
                actual.add(word)
        assert actual == predicted, (n, predicted-actual, actual-predicted)
        k = kinds[label]
        counts[k] += 1
        if not multiple:
            assert len(actual) == (1,4,6,8)[k]
        for word in actual:
            key = (k,word) if multiple else word
            assert key not in answer
            answer[key] = tuple(sorted(actual))
    if multiple:
        assert counts == {0:5,1:6,2:4,3:1} and len(answer)==171
    else:
        assert counts == {0:5,1:10,2:10,3:5} and len(answer)==145
    report(test='full_four_fibers', n=n, d=len(g), states=1<<n,
           all_four_words=len(g)**4, left_pairs=len(g)**2,
           target_counts_by_occupancy=dict(counts), words=len(answer),
           fiber_cardinalities=sorted(set(map(len,desired.values()))),
           patterns='all_path_partitions' if multiple else 'one_periodic_path',
           independently_evaluated=True)
    return answer


def positions(m):
    chain = tuple(BACK[j%5] for j in range(m-3))
    return {interleave(chain,red,p):(p,sgn)
            for p in combinations(range(m),3)
            for red,sgn in zip(SIGNS,(1,-1))}


def neighbors(x,i,lookup):
    return [x[:i]+b+x[i+4:] for b in lookup[x[i:i+4]]]


def energy_control(m,lookup):
    """Enumerate every vertex and marked transition, with rational masses."""
    states = positions(m)
    vertices = len(states)
    assert vertices == 2*comb(m,3)
    w = m-3
    k = [Q()]*m
    for s in range(4,m):
        k[s] = k[s-1]+Q(1,s)
    f = {x:z*k[p[-1]-p[0]] for x,(p,z) in states.items()}
    assert sum(f.values()) == 0
    var = sum(h*h for h in f.values())/vertices
    expected_var = sum((m-s)*(s-1)*k[s]**2 for s in range(2,m))/comb(m,3)
    assert var == expected_var
    # Group energy terms by their numerators before converting to rationals.
    energy = Counter()
    seen = {next(iter(states))}
    pending = deque(seen)
    edges = 0
    sign_changes = 0
    end = evaluate(variables(8), next(iter(states)))
    init = variables(8)
    while pending:
        x = pending.popleft()
        assert evaluate(init,x) == end
        p,z = states[x]
        s = p[-1]-p[0]
        for i in range(w):
            opts = neighbors(x,i,lookup)
            mult = len(opts)
            count = sum(i <= j < i+4 for j in p)
            assert mult == (1,4,6,8)[count] and x in opts
            edges += mult-1
            for y in opts:
                q,v = states[y]
                if y not in seen:
                    seen.add(y)
                    pending.append(y)
                t = q[-1]-q[0]
                assert abs(s-t)<=3
                if v != z:
                    assert count==3 and max(s,t)<=3 and f[x]==f[y]==0
                    sign_changes += 1
                if m <= 10:
                    assert x in neighbors(y,i,lookup)
                    assert len(neighbors(y,i,lookup)) == mult
                if s!=t:
                    energy[s,t,mult] += 1
    assert seen == set(states)
    for (s,t,mult), h in energy.items():
        assert h==energy[t,s,mult]
        assert abs(k[s]-k[t])*s <= 6
    en = sum((k[s]-k[t])**2*h/mult for (s,t,mult),h in energy.items())/(4*w*vertices)
    bound = Q(72,w)*sum(Q((m-s)*(s-1),s*s) for s in range(2,m))/comb(m,3)
    assert en<=bound
    if m>=8:
        assert 2*var >= k[(m+1)//2]**2
    report(test='closed_component', M=m, vertices=vertices,
           directed_marked_edges=edges, sign_changing_edges=sign_changes,
           variance=var, dirichlet=en, verified_energy_ceiling=bound,
           rayleigh=None if var==0 else en/var, all_state_rows=vertices*256)
    return states


def multi_projection(m, h, lookup):
    """Independently count conditional laws on interleavings of two paths."""
    j = m-3-h
    p1 = tuple(BACK[k%5] for k in range(h))
    p2 = tuple((0,8+k%5,8+(k+1)%5) for k in range(j))
    verts = {}
    for z, red in zip((1,-1), SIGNS):
        for x in shuffles((p1,p2,red)):
            pos = tuple(q for q,a in enumerate(x) if a in (A,B))
            verts[x] = pos,z
    single = positions(m)
    labels = {pq:x for x,pq in single.items()}
    mult = comb(m-3,h)
    assert len(verts) == len(single)*mult
    counts = 0
    for x, projected in verts.items():
        ref = labels[projected]
        for i in range(m-3):
            block = x[i:i+4]
            groups = tuple(tuple(a for a in block if a in cls)
                           for cls in (p1,p2,(A,B)))
            if len(groups[2])==3:
                allowed = [y for s in SIGNS for y in shuffles(groups[:2]+(s,))]
            else:
                allowed = list(shuffles(groups))
            projected_rows = Counter(verts[x[:i]+b+x[i+4:]] for b in allowed)
            opts = neighbors(ref,i,lookup)
            assert all(projected_rows[single[t]]*len(opts)==len(allowed) for t in opts)
            assert len(projected_rows)==len(opts)
            counts += 1
    report(test='two_path_projection', M=m, lengths=[h,j], vertices=len(verts),
           multiplicity=mult, projected_rows_checked=counts)


def first_contact(m, steps, lookup):
    """Propagate row measures exactly by integer weights, retaining the branch."""
    states = positions(m)
    w = m-3
    scale = 48*w
    transitions = {}
    for x in states:
        row = [(x,-1,24*w)]
        for j in range(w):
            opts = neighbors(x,j,lookup)
            row.extend((y,j,24//len(opts)) for y in opts)
        assert sum(c for y,j,c in row) == scale
        transitions[x] = row
    examples = 0
    for i in range(w):
        h = sum(abs(i-j)<4 for j in range(w))
        start = next(x for x in states if len(neighbors(x,i,lookup)) == 8)
        pair = start, neighbors(start,i,lookup)[-1]
        if pair[0]==pair[1]:
            pair = start,neighbors(start,i,lookup)[0]
        center = []
        for x in pair:
            row = Counter({(0,x):1})
            uncond = Counter({x:1})
            for _ in range(steps):
                new = Counter()
                alone = Counter()
                for (branch,y),mass in row.items():
                    for z,j,c in transitions[y]:
                        b = branch
                        if not b and j>=0 and abs(j-i)<4:
                            b = 1 if j==i else 2
                        new[b,z]+=mass*c
                for y,mass in uncond.items():
                    for z,j,c in transitions[y]:
                        alone[z]+=mass*c
                row,uncond=new,alone
            probs=[Q(sum(t for (branch,y),t in row.items() if b==branch),
                     scale**steps) for b in (0,1,2)]
            a = (1-Q(h,2*w))**steps
            assert probs == [a,(1-a)/h,(1-a)*(h-1)/h]
            assert all(sum(row[b,y] for b in range(3))==uncond[y] for y in states)
            center.append({y:t for (b,y),t in row.items() if b==1})
            examples+=1
        assert center[0] == center[1]
    report(test='exact_branch_decomposition', M=m, steps=steps, rows=examples,
           window_pairs=w, raw_row_denominator=scale**steps)


def constants():
    # log(M/8) >= log(M)/2 at M>=64. A sufficient rational envelope.
    assert 4*864*Q(64,61)**3 < 4096
    for n in (26,28,64,256,1024,2048):
        d = n*comb(n-1,2)
        m = 2*n**4+5
        w = m-3
        assert (m//2)/Q(d) >= 2*n
        assert m>=64
        lower_log = Q(2,3)*(m.bit_length()-1)
        # For finite checks use the illustrative explicit premise epsilon<=M^-6.
        # Since exp(-2M)<=M^-6, the total additive loss is bounded as follows.
        correction = 8*w*2*comb(m,3)*Q(3,m**6)
        for blocks in (m,n):
            lower = Q(7,6)*(1-Q(4096,blocks)/lower_log-correction)
            report(test='sufficient_constant_example',n=n,M=m,blocks=blocks,
                   illustrative_error='M^-6', lower_ratio=lower,
                   exceeds_13_over_12=lower>Q(13,12))
            if blocks==m:
                assert lower>Q(13,12)
    # Verify the explicit limiting contradiction at M>=2^90000.
    assert Q(7,6)*(1-Q(4096,60000)-Q(1,1000))>Q(13,12)


if __name__ == '__main__':
    report(python=sys.version.split()[0], random=False)
    lookup = local_fibers(8)
    for n in (9,10):
        local_fibers(n)
        local_fibers(n,True)
    for m in (4,5,6,7,8,9,10,12,16,24,32):
        energy_control(m,lookup)
    for m,h in [(6,1),(8,2),(10,3)]:
        multi_projection(m,h,lookup)
    for m,t in [(4,16),(8,64),(9,9)]:
        first_contact(m,t,lookup)
    constants()
