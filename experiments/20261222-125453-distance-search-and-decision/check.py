"""Exact finite controls for the proofs. No cryptographic hardness tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json
from math import comb, log2, sqrt


def emit(kind, **fields):
    print(json.dumps({"check": kind, **fields}, sort_keys=True))


def gate(a, b, j):
    assert len({a, b, j}) == 3
    return (min(a, b), max(a, b), j)


def apply(word, state):
    for a, b, j in reversed(word):
        state ^= ((state >> a) & (state >> b) & 1) << j
    return state


def comm(x, y):
    return x + y + x[::-1] + y[::-1]


def monomials(values):
    """ANF of a Boolean truth table. The index is the input bitmask."""
    table = list(values)
    for k in range((len(table)-1).bit_length()):
        for i in range(len(table)):
            if (i >> k) & 1:
                table[i] ^= table[i ^ (1 << k)]
    assert not table[0]
    return [tuple(i for i in range(m.bit_length()) if (m >> i) & 1)
            for m, v in enumerate(table) if v]


def encode(factors, width):
    regs = width+2

    def rec(leaves, i, j, at):
        nonlocal regs
        if len(leaves) == 1:
            return at(leaves[0], i, j)
        h = regs
        regs += 1
        k = len(leaves)//2
        return comm(rec(leaves[:k], i, h, at), rec(leaves[k:], h, j, at))

    def leaf(bit, i, j):
        return [gate(bit, i, j)]

    def atom(table, i, j):
        return [g for term in monomials(table) for g in rec(term, i, j, leaf)]

    word = rec(factors, width, width+1, atom)
    return word, regs


def evaluate(word, n, x, width):
    # For fixed base input the action on all dirty registers is linear.
    basis = [1 << i for i in range(n)]
    for a, b, c in reversed(word):
        assert a < width <= b and c >= width
        if (x >> a) & 1:
            basis[c] ^= basis[b]
    return basis


def extensions():
    width = 5
    count = 0
    mx = 0
    for truth in range(16):
        # s,t, two arguments, fresh extension.
        coeffs = list(truth >> i & 1 for i in range(4))
        for i in (0, 1):
            for j in range(4):
                if (j >> i) & 1:
                    coeffs[j] ^= coeffs[j ^ (1 << i)]
        A = [gate(a, b, 4) for c, (a, b) in
             zip(coeffs, ((0, 1), (0, 2), (0, 3), (2, 3))) if c]
        f = lambda x: (truth >> ((x >> 2) & 3)) & 1
        S = [x & 1 for x in range(32)]
        T = [(x >> 1) & 1 for x in range(32)]
        zero = [(x & 1) & (1 ^ (x >> 4)) for x in range(32)]
        eq = [(x & 1) & (1 ^ (x >> 4) ^ f(x)) for x in range(32)]
        # An input condition on the data, including some unsatisfiable examples.
        for mode in range(3):
            cond = [(x & 1) & (1, f(x), 1 ^ f(x))[mode] for x in range(32)]
            before, u = encode([S, T, cond, zero], width)
            after, v = encode([S, T, cond, eq], width)
            n = max(u, v)
            mx = max(mx, len(before), len(after))
            for x in range(32):
                y = apply(A, x)
                assert apply(A[::-1], y) == x
                lhs, rhs = evaluate(before, n, x, width), evaluate(after, n, y, width)
                expected = [1 << i for i in range(n)]
                if S[x] & T[x] & cond[x] & zero[x]:
                    expected[width+1] ^= 1 << width
                assert lhs == rhs == expected
                count += 1
    emit("guarded extensions", gates=16, base_cases=count, longest_word=mx,
         dirty_registers="all via basis")
    changed = 0
    for p, q, z, i, j, h in permutations(range(6)):
        G, B = gate(p,q,z), gate(z,i,j)
        replacement = comm([gate(p,i,h)], [gate(q,h,j)])
        assert all(apply([G,B,G,B], x) == apply(replacement, x) for x in range(64))
        changed += 1
    emit("four-gate conjugation", labelings=changed, truth_rows=64*changed)
    # The bounded consequence rule for all pairs of constraints and consequences.
    checked = 0
    for a, b, c in product(range(16), repeat=3):
        if (a & b & ~c) == 0:
            s = [x & 1 for x in range(8)]
            def label(mask):
                return [(x & 1) & (mask >> (x >> 1)) for x in range(8)]
            old, u = encode([label(a), label(b), s, s], 3)
            new, v = encode([label(a), label(b), label(c), s], 3)
            for x in range(8):
                assert evaluate(old,max(u,v),x,3) == evaluate(new,max(u,v),x,3)
            checked += 1
    emit("bounded insertion", implications=checked, truth_rows=8*checked)


def threshold(bits, r):
    p = [1] + [0]*(r+1)
    for x in bits:
        p = [1] + [a | (b & x) for a,b in zip(p[1:],p)]
    return p


def counter_checks():
    for k in range(1, 10):
        count = 0
        for bits in product(range(2),repeat=k):
            p = threshold(bits, k)
            assert p == [int(sum(bits)>=j) for j in range(k+2)]
            for i in range(k-1):
                swapped = bits[:i]+bits[i:i+2][::-1]+bits[i+2:]
                assert threshold(swapped, k) == p
                count += 1
        emit("threshold recurrence", length=k, swaps=count)
    for r in range(1, 4):
        blocks = [u for u in product((0,1), repeat=r+1) if sum(u)%2]
        count = 0
        for groups in product(blocks, repeat=r+1):
            flat = sum(groups, ())
            assert threshold(flat, r)[-1]
            count += 1
        emit("disjoint contradictions", r=r, error_patterns=count)


def row_laws():
    # Dimension-reduced instance. All matrix rows are two-bit integers.
    # m=4,d0=1,r=1. The last hybrid embeds a single untagged row.
    # This tests the planted identities with no asymptotic interpretation.
    ordered = list(permutations(range(4)))
    for k in (0,1,2):
        law = Counter()
        for order in ordered:
            for choices in product(range(4), repeat=4-k):
                rows = [0]*4
                for idx, val in zip(order[k:], choices):
                    rows[idx] = val
                for j in range(k):
                    rows[order[j]] = rows[order[j+k]] ^ 2
                if k == 2:
                    for x in (0,1):
                        assert sum(((a&1)*x) ^ (a>>1) for a in rows) >= 2
                law[tuple(rows)] += 1
        if k:
            # Sequentially place the preceding groups, then one tag on a
            # uniform unused row, and embed a uniform column in a free slot.
            seq = Counter()
            for order in ordered:
                for choices in product(range(4),repeat=4-k):
                    rows = [0]*4
                    for j in range(k):
                        rows[order[2*j+1]] = choices[j]
                        rows[order[2*j]] = choices[j] ^ 2
                    for j, i in enumerate(order[2*k:]):
                        rows[i] = choices[k+j]
                    seq[tuple(rows)] += 1
            assert law == seq
        else:
            assert len(set(law.values())) == 1
        emit("row hybrid", groups=k, distinct=len(law), draws=law.total())
    # Sample image spaces in the first comparison by exhaustive enumeration.
    # A full rank 2 x 3 binary matrix has a one-dimensional null space.
    counts = Counter()
    uniform = Counter()
    for B in permutations(range(1,8),2):
        syn = lambda v: tuple((b&v).bit_count()%2 for b in B)
        A, = [a for a in range(1,8) if syn(a)==(0,0)]
        for noise in (1,2,4):
            solutions = [v for v in range(8) if syn(v)==syn(noise)]
            assert set(solutions) == {noise, A ^ noise}
            counts.update((A,v) for v in solutions)
        for target in product((0,1),repeat=2):
            uniform.update((A,v) for v in range(8) if syn(v)==target)
    direct = Counter((a, noise ^ (a*k)) for a in range(1,8)
                     for noise in (1,2,4) for k in (0,1))
    assert counts == Counter({key:6*val for key,val in direct.items()})
    assert len(uniform)==56 and set(uniform.values()) == {6}
    emit("uniform basis and coset laws", matrices=42, planted_draws=counts.total(),
         uniform_draws=uniform.total())
    for r in (2,3,7,30,100):
        m, q = 8*r*r, 6*r*r
        available = m - r*(r+1) - 1
        assert available >= q
        # A uniformly embedded support remains uniform among all free positions.
        assert Q(comb(available-r,q-r),comb(available,q)*comb(q,r)) == Q(1,comb(available,r))
        emit("support placement", r=r, free_rows=available, selected_rows=q)


def inversion(word):
    return sum(a>b for i,a in enumerate(word) for b in word[i+1:])%2


def signs():
    # Restricted alphabet with a pair of disjoint Toffolis. This test
    # concerns the involution within a selected window, no sampling claim.
    a,b,c = gate(0,1,2), gate(3,4,5), gate(2,1,4)
    for m in (4,5,8,9):
        n = 0
        count = Counter()
        for w in product((a,b,c), repeat=m):
            phase = (apply(w,63)>>4) & 3
            i = next((i for i in range(phase,m-3,4)
                      if not (set(w[i]) & set(w[i+1]))), None)
            if i is None:
                continue
            z = w[:i] + w[i:i+2][::-1] + w[i+2:]
            assert all(apply(w,x) == apply(z,x) for x in range(64))
            assert inversion(w) ^ inversion(z)
            assert all(w[j] == z[j] for j in range(len(w)) if j not in (i,i+1))
            count[inversion(w)] += 1
            n += 1
        assert count[0] == count[1] and n > 0
        emit("phase involution", length=m, paired=n, each_parity=count[0])
    for n in (2,3,4):
        total = 0
        for seq in product(range(8),repeat=n):
            arrivals=sum(any(abs(x-y)<4 for y in seq[:j]) for j,x in enumerate(seq))
            isolated=sum(all(k==j or abs(x-y)>=4 for k,y in enumerate(seq))
                         for j,x in enumerate(seq))
            assert n-isolated <= 3*arrivals
            total+=1
        emit("isolated-window charge", draws=n, schedules=total)
    # Each successful orbit has independent uniform sign vectors.
    # Couple them by adjusting only the terminal vector. Include unequal
    # orbit weights and a failure history that must remain unchanged.
    for width in (1, 2, 4):
        prior,post = Counter(),Counter()
        size = 1 << width
        for orbit,weight in enumerate((Q(1,7),Q(2,7),Q(3,7))):
            for left,right in product(range(size), repeat=2):
                v = weight/(size*size)
                prior[orbit,left,right] += v
                post[orbit,left,left] += v
        prior[-1,0,1] = post[-1,0,1] = Q(1,7)

        def marginal(seq, axis):
            val = Counter()
            for xy,p in seq.items():
                val[xy[0],xy[axis]] += p
            return val

        assert marginal(prior,1)==marginal(post,1)
        assert marginal(prior,2)==marginal(post,2)
        assert sum(prior.values())==sum(post.values())==1
        assert all(x==y for o,x,y in post if o!=-1)
        assert sum(p for (o,x,y),p in prior.items() if x==y)==Q(6,7*size)
        emit("joint control", width=width, histories=len(prior), failure_mass="1/7",
             marginals_preserved=True, prior_agreement_on_success=str(Q(1,size)))


def entropy():
    for k in (3,6,9):
        cases = 0
        for i,j in product(range(1,k),repeat=2):
            u,v = Q(i,k),Q(j,k)
            row = (u,1-u)
            ref = (v,1-v)
            hell = 1-sum(sqrt(a*b) for a,b in zip(row,ref))
            assert float((u-v)**2) <= 2*hell + 1e-14
            kl = sum(float(a)*log2(a/b) for a,b in zip(row,ref))
            assert float(u)*log2(1/v) <= kl + 1 + 1e-14
            for scale in (1,2,4,8):
                bad = sum(a for a,b in zip(row,ref) if a > scale*b)
                assert u <= bad + scale*v
                cases += 1
        emit("one-sided comparison", denominator=k, cases=cases,
             sqrt_log_tolerance="1e-14")


if __name__ == "__main__":
    extensions()
    counter_checks()
    row_laws()
    signs()
    entropy()
