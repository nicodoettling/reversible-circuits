"""Finite algebra and probability checks for the additive transport note."""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, log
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


def table(n,word):
    return tuple(apply(x,word) for x in range(1<<n))


def falling(n,k):
    res = 1
    for j in range(k):
        res *= n-j
    return res


def clean(seq):
    histogram = Counter(seq)
    repeated = [a for a,c in histogram.items() if c==2]
    return (len(histogram)==len(seq)-1 and len(repeated)==1
            and all(a==repeated[0] or set(a).isdisjoint(repeated[0]) for a in seq))


def check_reserve():
    for n,b in [(5,3),(6,3),(7,3)]:
        gates = alphabet(n)
        d = len(gates)
        p0 = len(alphabet(n-3))
        count = sum(clean(s) for s in product(gates,repeat=b))
        assert count == comb(b,2)*d*falling(p0,b-2)
        report(test="reserve_box", n=n, length=b, words=d**b, successes=count,
               probability=Q(count,d**b))
    # For larger b, count the remaining distinct letters after fixing the repeat.
    for n in (48,60,120,240,480,1200):
        b = n//12
        d, dp = n*(n-1)*(n-2)//2, (n-3)*(n-4)*(n-5)//2
        p = Q(comb(b,2)*falling(dp,b-2),d**(b-1))
        N = n**3//b
        mu = N*p
        assert p >= Q(1,6144*n) and p <= Q(1,50*n)
        assert mu >= Q(n,600)
        report(test="reserve_estimates", n=n, b=b, boxes=N,
               mean_over_n_display=round(float(mu/n),6),
               exact_rational_bounds=True)
    for N,k,p in [(5,1,Q(1,3)),(7,2,Q(2,7)),(10,3,Q(1,5)),(12,4,Q(1,2))]:
        planted = Counter()
        for chosen in combinations(range(N),k):
            unplanted=[i for i in range(N) if i not in chosen]
            for v in product((0,1), repeat=N-k):
                row=[1]*N
                for i,xi in zip(unplanted,v):
                    row[i]=xi
                planted[tuple(row)] += p**sum(v)*(1-p)**(len(v)-sum(v))/comb(N,k)
        for row in product((0,1),repeat=N):
            s=sum(row)
            expected=Q(comb(s,k),comb(N,k))/p**k
            assert planted[row] == expected*p**s*(1-p)**(N-s)
        assert sum(planted.values())==1
        report(test="planting", boxes=N, k=k, success_probability=p, exact_rows=2**N)
    assert Q(21,20)*(1+Q(1,64))/(1-Q(1,64)) == Q(13,12)


def check_slides():
    # Display convention, even at the ends. One tested step extends a length-2/3 edit.
    n=5
    gates = alphabet(n)
    count=0
    for a,g in product(gates,repeat=2):
        assert table(n,(a,g,g))==table(n,(g,g,a))
        assert table(n,(a,a))==table(n,(g,g))
        count+=2
    # Shortest distance in the bipartite graph of five-letter identity endpoints.
    links=defaultdict(set)
    words=set()
    for z,i,j,k in permutations(range(n),4):
        a,b,c=gate(z,i,j),gate(z,j,k),gate(z,i,k)
        w=(a,b,a,b,c)
        assert table(n,w)==tuple(range(1<<n))
        for t in range(5):
            v=w[t:]+w[:t]
            words.add(v)
            links[(0,v[0])].add((1,v[-1]))
            links[(1,v[-1])].add((0,v[0]))
    assert len(links)==2*len(gates)
    diameter=0
    for u in links:
        seen={u:0}
        queue=deque([u])
        while queue:
            v=queue.popleft()
            for dest in links[v]:
                if dest not in seen:
                    seen[dest]=seen[v]+1
                    queue.append(dest)
        assert set(seen)==set(links)
        diameter=max(diameter,max(seen.values()))
    report(test="padding_rules", n=n, square_changes=count, rotated_identities=len(words),
           incidence_vertices=len(links), incidence_diameter=diameter)


# Boolean polynomials are sets of nonempty base-variable monomials. Each
# monomial is a bit mask. OR multiplies squarefree monomials over F_2.
def var(a):
    return frozenset({1<<a})


def times(*factors):
    out = {0}
    for terms in factors:
        nxt=set()
        for u in out:
            for v in terms:
                nxt.symmetric_difference_update([u|v])
        out=nxt
    return frozenset(out)


def clause_atom(c):
    s=var(0)
    return s ^ times(*(s ^ var(i) if sign else var(i) for i,sign in c))


def test_atom(f,a):
    return sum(int(a&z==z) for z in f)%2


def bracket(x,y):
    return x+y+x[::-1]+y[::-1]


def encode(factors,bits,cut=None):
    """The two data endpoints are bits,bits+1. Internal registers are fresh."""
    aux=bits+2

    def inner(items, i, j, leaf, first=None):
        nonlocal aux
        if not items:
            return ()
        if len(items)==1:
            return leaf(items[0],i,j)
        h=aux
        aux+=1
        div=first if first is not None else len(items)//2
        return bracket(inner(items[:div],i,h,leaf),inner(items[div:],h,j,leaf))

    def literal(a,i,j):
        return (gate(a,i,j),)

    def atom(f,i,j):
        word=()
        for mon in sorted(f):
            assert mon
            support=[u for u in range(bits) if mon>>u & 1]
            word+=inner(support,i,j,literal)
        return word
    out=inner(factors,bits,bits+1,atom,cut)
    return out,aux


def verify_action(factors, bits, cut=None):
    word,q = encode(factors,bits,cut)
    for assignment in range(1<<bits):
        # Linear action on every assignment of the remaining wires.
        rows = [1<<i for i in range(q)]
        for a,b,t in reversed(word):
            assert a<bits and b>=bits and t>=bits
            if (assignment >> a) & 1:
                rows[t]^=rows[b]
        needed = [1<<i for i in range(q)]
        if all(test_atom(c,assignment) for c in factors):
            needed[bits+1]^=1<<bits
        assert rows==needed
    return len(word),q


def formula_checks():
    s=var(0)
    verify_action([s],1)
    for k in (1,2,3):
        bits=k+1
        opts=list(product(range(1,k+1),(False,True)))
        count=evals=dead=0
        longest=maxwidth=0
        for c in product(opts,repeat=3):
            clause=clause_atom(c)
            base=[s]+[s]*k+[clause]
            for div in range(1,len(base)):
                h,q=verify_action(base,bits,div)
                maxwidth=max(maxwidth,q)
                longest=max(longest,h)
                evals+=1<<bits
            for z in range(1<<k):
                want=any(bool((z>>(i-1))&1)==v for i,v in c)
                assert test_atom(clause,(z<<1)|1)==want
                tests=[var(i) if (z>>(i-1))&1 else s^var(i) for i in range(1,k+1)]
                leaf=[s]+tests+[clause]
                verify_action(leaf,bits)
                evals+=1<<bits
                if not want:
                    indices=sorted({i for i,v in c})
                    assert not times(s,clause,*(tests[i-1] for i in indices))
                    dead+=1
            count+=1
        report(test="one_clause",variables=k,ordered_signed_clauses=count,
               falsified_assignments=dead,linear_map_checks=evals,
               maximum_root_size=longest,maximum_root_width=maxwidth)
    for k in (1,2,3):
        # Forbid every assignment, then drop the first constraint.
        clauses=[]
        for z in range(1<<k):
            c=[(i,not bool((z>>(i-1))&1)) for i in range(1,k+1)]
            c=(c+[c[-1]]*(3-k))
            clauses.append(clause_atom(c))
        for drop in (0,1):
            factors=[s]+[s]*k+clauses[drop:]
            nleaves=max(8,1<<(len(factors)-1).bit_length())
            factors.extend([s]*(nleaves-len(factors)))
            length,width=verify_action(factors,k+1)
            assert bool(times(*factors))==bool(drop)
            for depth in range(k):
                for z in range(1<<depth):
                    parent=list(factors)
                    for i in range(depth):
                        parent[1+i]=var(i+1) if z>>i & 1 else s^var(i+1)
                    left=parent[:]
                    right=parent[:]
                    left[depth+1]=s^var(depth+1)
                    right[depth+1]=var(depth+1)
                    assert times(*parent)==times(*left)^times(*right)
            report(test="whole_formula",variables=k,omitted_clause=drop,
                   leaves=nleaves,length=length,width=width,identity=(drop==0))


def rotation_checks():
    triples=0
    n=7
    for a,b,c in product(range(3),repeat=3):
        x,y,z = (gate(a,3,4),),(gate(b,4,5),),(gate(c,5,6),)
        d,e=bracket(x,y),bracket(y,z)
        assert table(n,bracket(d,z))==table(n,bracket(x,e)[::-1])
        assert table(n,d+e)==table(n,e+d)
        triples+=1
    report(test="rotation",cases=triples,all_state_rows=triples*(1<<n))


def noise_step(weights,w):
    # On a binary group alphabet, iid prefix bits are resampled in threes.
    # An additive random mask realizes each of these uniform resamplings.
    nxt=[0]*len(weights)
    for i,v in enumerate(weights):
        nxt[i]+=8*w*v
        for j in range(w):
            for delta in range(8):
                nxt[i^(delta<<j)] += v
    return nxt


def entropy(row):
    denom=sum(row)
    return sum(-(v/denom)*log(v/denom) for v in row if v)


def entropy_control(M,t):
    w=M-3
    L=1<<(M-1)
    init=[1]+[0]*(L-1)
    T=init
    for _ in range(t):
        T=noise_step(T,w)
    step=noise_step(T,w)
    assert sum(T)==(16*w)**t
    def tv_num(delta):
        return sum(abs(T[z]-T[z^delta]) for z in range(L))//2
    avg=Q(sum(tv_num(d<<j) for j in range(w) for d in range(8)),8*w*sum(T))
    drift=entropy(step)-entropy(T)
    assert float(avg**2)<=2*drift+1e-12
    assert drift<=(M-1)*log(2)/(t+1)+1e-12
    for i in range(w):
        weights=[init,[0]*L,[0]*L]
        h=sum(abs(i-j)<4 for j in range(w))
        for _ in range(t):
            rows=[[0]*L for _ in range(3)]
            for b in range(3):
                for v,mass in enumerate(weights[b]):
                    if mass==0:
                        continue
                    rows[b][v]+=8*w*mass
                    for j in range(w):
                        c=b or (1 if i==j else 2 if abs(i-j)<4 else 0)
                        for d in range(8):
                            rows[c][v^(d<<j)]+=mass
            weights=rows
        a=(1-Q(h,2*w))**t
        assert [Q(sum(r),sum(T)) for r in weights]==[a,(1-a)/h,(1-a)*(h-1)/h]
        assert [sum(z) for z in zip(*weights)]==T
        for d in range(8):
            jump=d<<i
            assert all(weights[1][x]==weights[1][x^jump] for x in range(L))
            # The central branch cancels. Adding the reversed no-contact
            # pairing gives the prescribed net neighboring-branch imbalance.
            for x in range(L):
                assert (T[x]-T[x^jump]+weights[0][x^jump]-weights[0][x]
                        ==weights[2][x]-weights[2][x^jump])
    report(test='binary_prefix_control',M=M,t=t,rows=L,nonhold_edge_tv=avg,
           entropy_drop_display=drift,exact_branch_cells=w*8*L)

def priority_checks():
    # Integrate the density of the kth priority against the conditional
    # probability of each residual pattern. The (1-pt) denominators cancel.
    for N,k,p in [(1,1,Q(1,2)),(4,4,Q(1,4)),(5,1,Q(3,5)),(7,3,Q(2,7)),
                  (10,5,Q(1,3)),(12,4,Q(1,2))]:
        pre = k*comb(N,k)*p**k
        normalizer = pre*sum(comb(N-k,j)*(-p)**j/(j+k) for j in range(N-k+1))
        tail = sum(comb(N,s)*p**s*(1-p)**(N-s) for s in range(k,N+1))
        assert normalizer == tail
        law=Counter()
        for row in product((0,1), repeat=N):
            s=sum(row)
            exact=Q(0)
            if s>=k:
                weight=Q(comb(s,k),comb(N,k))
                integral=sum(Q((-1)**j*comb(s-k,j),j+k) for j in range(s-k+1))
                exact=weight*pre*p**(s-k)*(1-p)**(N-s)*integral/normalizer
            assert exact == (p**s*(1-p)**(N-s)/tail if s>=k else 0)
            law[s]+=exact
        assert sum(law.values())==1
        report(test="priority", boxes=N, k=k, success_probability=p,
               exact_rows=2**N,normalizer=normalizer)


def field_product(a,b):
    # F_4 with the relation x^2=x+1.
    z=((a&1)*b)^((a>>1)*(b<<1))
    return z^7 if z&4 else z


def field_values(coeffs):
    values=[]
    for z in range(4):
        t=0
        for c in coeffs:
            t=field_product(t,z)^c
        values.append(t)
    return tuple(values)


def encoding_checks():
    # All pairs of degree < 4 polynomials on F_4, with unequal halves as well.
    polys=[field_values(c) for c in product(range(4),repeat=4)]
    assert len(set(polys))==4**4
    for p in (1,2):
        width=1<<p
        cases=0
        for A,C in product(polys,repeat=2):
            outputs=set()
            for x,y in product(range(width),range(4)):
                a=x^(A[y]&(width-1))
                b=y^C[a]
                outputs.add((a,b))
                v=b^C[a]
                assert (a^(A[v]&(width-1)),v)==(x,y)
            assert len(outputs)==4*width
            cases+=1
        report(test="tape_bijection",p=p,q=2,map_pairs=cases,rows=cases*4*width)
    # Degree < 2 gives pairwise independence. Check the variance formula
    # on four unequal weights without assuming full independence.
    for deg in (2,4):
        vals=[field_values(c) for c in product(range(4),repeat=deg)]
        for idx in combinations(range(4),deg):
            assert len({tuple(v[i] for i in idx) for v in vals})==4**deg
        def moment(rows):
            return sum(Q(sum((i+1)*(2*x-3) for i,x in enumerate(v)),60)**deg
                       for v in rows)/len(rows)
        got=moment(vals)
        assert got==moment(polys) and got<=2*Q(deg*4,40)**(deg//2)
        report(test="weighted_moment",order=deg,central_moment=got,polynomials=len(vals))



# The following witness uses only four-slot moves at fixed length.
# Internal proof steps are triples (position, old letters, new letters).
def splice(w,step):
    i,u,v=step
    assert 0<=i<=len(w)-len(u) and w[i:i+len(u)]==u
    return w[:i]+v+w[i+len(u):]


def reverse_steps(ops):
    return [(i,v,u) for i,u,v in reversed(ops)]


def offset_steps(ops,off):
    return [(i+off,u,v) for i,u,v in ops]


def free_fold(w,swap=None):
    steps=[]
    while True:
        for i in range(len(w)-1):
            z=w[i:i+2]
            if z[0]==z[1]:
                step=(i,z,())
            elif z==swap:
                step=(i,z,z[::-1])
            else:
                continue
            steps.append(step)
            w=splice(w,step)
            break
        else:
            return steps,w


def free_path(u,v,swap=None):
    first,a=free_fold(u,swap)
    second,b=free_fold(v,swap)
    assert a==b
    return first+reverse_steps(second)


def exchange(u,v):
    # Move the next letter of v past u by adjacent swaps.
    w=u+v
    steps=[]
    for j in range(len(v)):
        for i in range(len(u)+j-1,j-1,-1):
            step=(i,w[i:i+2],w[i:i+2][::-1])
            steps.append(step)
            w=splice(w,step)
    assert w==v+u
    return steps


def rotate_three(a,c):
    # Change [A,[B,C]] to [[A,B],C]^{-1} with a repeated base a.
    t=lambda x,i,j:(gate(x,i,j),)
    A,B,C=t(a,2,3),t(a,3,4),t(c,4,5)
    D,E=bracket(A,B),bracket(B,C)
    F=bracket(t(a,2,6),t(a,6,4))
    H=bracket(t(a,3,7),t(c,7,5))
    # Work in the inverse presentation [E,A].
    start=bracket(E,A)
    steps=[(0,E,E[::-1]),(5,E[::-1],E)]
    suffix=C+D+C+C+B+A
    steps+=offset_steps(free_path((),suffix+suffix[::-1]),len(start))
    steps+=offset_steps(free_path(A+E+A+suffix,D+E+C+B+A,(C+A)),len(E))
    # The central DE is replaced, swapped on disjoint registers, restored.
    commute=[(0,D,F),(4,E,H)]+exchange(F,H)+[(0,H,E),(4,F,D)]
    steps+=offset_steps(commute,len(E))
    steps+=free_path(E[::-1]+E+D+C+B+A+suffix[::-1],bracket(D,C))
    w=start
    flipped=[]
    for i,u,v in steps:
        flipped.append((len(w)-i-len(u),u[::-1],v[::-1]))
        w=splice(w,(i,u,v))
    assert w==bracket(D,C)
    # [D,C]^{-1} is C D C D^{-1}. Use two relays.
    g=t(a,2,4)
    flipped+=[(1,D,g),(3,D[::-1],D),(3,D,g)]
    return flipped,bracket(C,g)


def small_derivation():
    # The clause atoms of (x OR x OR x) and (not x OR not x OR not x)
    # are x and s+x. The product s x (s+x) vanishes identically.
    t=lambda x,i,j:(gate(x,i,j),)
    A,B=t(0,2,3),t(1,2,3)
    D=bracket(t(0,3,4),t(1,4,5))
    E=bracket(t(1,3,4),t(0,4,5))
    common=bracket(t(0,2,6),t(1,6,5))
    start=bracket(A+B,D)
    expanded=A+bracket(B,D)+A+bracket(A,D)
    steps=free_path(start,expanded)
    left,L=rotate_three(1,0)
    right,R=rotate_three(0,1)
    steps+=[(2,D,E),(7,D[::-1],E[::-1])]
    steps+=offset_steps(left,1)+[(1,L,common)]
    steps+=offset_steps(right,6)+[(6,R,common[::-1])]
    steps+=exchange(A,common)+free_path(common+A+A+common[::-1],())
    w=start
    peak=len(w)
    for step in steps:
        w=splice(w,step)
        peak=max(peak,len(w))
    assert not w
    return start,steps,peak

def identity_links(n):
    links=defaultdict(dict)
    relay={}
    for x,i,j,h in permutations(range(n),4):
        a,b,g=gate(x,i,j),gate(x,j,h),gate(x,i,h)
        relay.setdefault(g,(a,b,a,b))
        w=(a,b,a,b,g)
        for t in range(5):
            v=w[t:]+w[:t]
            u,z=(0,v[0]),(1,v[-1])
            links[u][z]=links[z][u]=v
    return links,relay


def identity_route(links,u,v):
    if u==v:
        return []
    x,y=(0,u[0]),(0,v[0])
    visited={x:[]}
    queue=deque([x])
    while queue and y not in visited:
        z=queue.popleft()
        for dst,w in links[z].items():
            if dst not in visited:
                visited[dst]=visited[z]+[w]
                queue.append(dst)
    return visited[y]+[v]


def check_end_to_end():
    n=8
    start,steps,peak=small_derivation()
    m=peak+12
    assert table(n,start)==tuple(range(1<<n))
    links,relays=identity_links(n)
    g=alphabet(n)[0]
    pair=(g,g)
    fixed=relays[g]+(g,)

    def padded(w):
        s=m-len(w)
        assert s>=12
        return w+pair*((s-5*(s%2))//2)+fixed*(s%2)

    def forward(w,step):
        i,u,v=step
        physical=[]
        here=padded(w)

        def move(j,a,b):
            nonlocal here
            if a==b:
                return
            assert len(a)==len(b)<=4
            z=splice(here,(j,a,b))
            left=min(j,m-4)
            physical.append((left,here[left:left+4],z[left:left+4]))
            here=z

        def buffer(j,want):
            for nxt in identity_route(links,here[j:j+5],want):
                old=here[j:j+5]
                if old[0]==nxt[0]:
                    move(j+1,old[1:],nxt[1:])
                else:
                    assert old[4]==nxt[4]
                    move(j,old[:4],nxt[:4])

        def slide(j,k):
            # Slide the square starting at j until it starts at k.
            assert here[j]==here[j+1]
            while j<k:
                x=here[j:j+3]
                move(j,x,x[2:]+x[:2])
                j+=1
            while j>k:
                x=here[j-1:j+2]
                move(j-1,x,x[1:]+x[:1])
                j-=1

        if len(u)==len(v):
            move(i,u,v)
        elif len(u)==2:
            assert u[0]==u[1] and not v
            slide(i,len(w)-2)
            move(len(w)-2,u,pair)
        else:
            assert len(u)==4 and len(v)==1
            assert table(n,u)==table(n,v)
            move(len(w),pair,v+v)
            slide(len(w),i)
            odd=(m-len(w))%2
            end=m-10 if odd else m-5
            for j in range(i+1,end):
                a=here[j+5]
                buffer(j,(a,)+relays[a])
            buffer(end,fixed)
            if odd:
                buffer(end+5,fixed[::-1])
                for k in range(5):
                    left=end+2*k
                    slide(left+4-k,left)
                    move(left,here[left:left+2],pair)
        assert here==padded(splice(w,step))
        return physical

    w=start
    history=[]
    # In this witness, the only changes of length by three are contractions.
    # An odd suffix can already contain one five-letter identity. When the
    # new one reaches it, both must turn into five squares.
    for step in steps:
        i,u,v=step
        nxt=splice(w,step)
        if len(u)<len(v):
            history+=reverse_steps(forward(nxt,(i,v,u)))
        else:
            history+=forward(w,step)
        w=nxt
    assert not w
    seen={}
    x=padded(start)
    for i,u,v in history:
        assert len(u)==len(v)==4 and 0<=i<=m-4
        for z in (u,v):
            if z not in seen:
                seen[z]=table(n,z)
        assert seen[u]==seen[v]
        x=splice(x,(i,u,v))
    assert x==padded(()) and table(n,x)==tuple(range(1<<n))
    report(test="fixed_length_path",n=n,initial_active=len(start),peak=peak,
           temporary_edits=len(steps),padded_length=m,legal_four_slot_edits=len(history),
           distinct_windows=len(seen),checked_window_inputs=len(seen)*(1<<n))



def native_control():
    # M=8 and a boundary mark have one disjoint redraw. Using the same
    # exterior draw twice has the same effect as doing so once.
    gates=alphabet(3)
    words=list(product(gates,repeat=4))
    cells=defaultdict(list)
    for i,w in enumerate(words):
        cells[table(3,w)].append(i)
    cell={i:c for c in cells.values() for i in c}
    assert sorted(map(len,cells.values()))==[3,3,4,4,4,8,8,8,8,8,8,15]
    size=len(words)
    for mark in [0,4]:
        def cost(i,j,k):
            # Cost of (i,k) to (j,k) or (k,i) to (k,j), scaled by 100.
            x,y=(size*i+k,size*j+k) if mark==0 else (size*k+i,size*k+j)
            return (17*x+37*y+x*y)%101

        original=after=edges=asymmetric=0
        # All local cell sizes divide 120. Keep integer numerators.
        for i in range(size):
            for j in cell[i]:
                if i==j:
                    continue
                wi=120//len(cell[i])
                for k in range(size):
                    edges+=1
                    original+=120*wi*cost(i,j,k)
                    asymmetric+=cost(i,j,k)!=cost(j,i,k)
                    after+=wi*(120//len(cell[k]))*sum(cost(j,i,v) for v in cell[k])
        assert original==after and asymmetric
        report(test="native_directed_control",n=3,M=8,mark_zero_based=mark,
               edges=edges,asymmetric=asymmetric,cells=len(cells),
               before_and_after=Q(original,size**2*120**2*100))

if __name__ == '__main__':
    report(python=sys.version.split()[0], random=False)
    check_reserve()
    check_slides()
    formula_checks()
    rotation_checks()
    check_end_to_end()
    for m,t in [(4,2),(5,3),(8,4),(9,9),(10,8)]:
        entropy_control(m,t)
    priority_checks()
    encoding_checks()
    native_control()
