# Pool by domain size and select after transport

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](pooled-search-checkpoint.md), [discovery](pooled-search.md),
[Q158](../load-bands.md), [Q144](../local-winners.md),
[Q142](../frequency-transport.md). **Unconditional sufficient
test and compilation, not a proof of universal discovery.**
The pools here are lists of actual signed partial words on
the public endpoint. There are no independent input blocks,
no auxiliary ports, and no comparison assumption.

## 1. Linear data, no rowwise guesses

Use the [December B](../plan.md) contract: N=2^n, any fixed
polynomial source bound s, positive n-wire NOT/CNOT/Toffoli
on distinct wires, rightmost acts first. Take the Q158
parameters with fixed rational 0<eta<=1/32:

    D=2^floor(eta n),           L=2^floor(eta n/4),
    K=2^floor((1-3 eta)n/2).

Use r a power of two polynomial in n, e.g. the first such
power >=n+1. Pad unused pools by empties. Index the active
pools by any <=r public dyadic powers a in [1/N,1]. Each
has a polynomial list of Q158 pieces j with a domain A_j,
sign on A_j and actual permutation Q_j of length <=L.
Charge the prescribed conditional triples of cost
(L+1) 2^o(n) for sign and domain on every fixed prefix.
Use nonnegative polynomial-bit rational weights w_aj.
Write d_j=|A_j|/N, and within a pool set

    h_ax = sum_(j:x in A_j) w_aj,
    b_ay = sum_(j:y in Q_j(A_j)) w_aj,
    F_axy = sum_(j:x in A_j,Q_j(x)=y) w_aj sign_j(x).

The test is

    sum_j w_aj <= B_a=K/a,       sum_j w_aj d_j <= V_a=K a,
    sum_a F_(a,x,P(x)) >= 1                       for each x,
    F_axy <= 1/(64r)             for each a,x,y != P(x).       (P1)

The second budget is average input load, also average
output load by injectivity. There is no upper bound on
individual loads other than the total budget. All tests
are linear. In particular signs can cancel **within**
each pool. The wrong tests on the different pools may
not be replaced by a single signed sum across pools.

**Claim.** With deterministic public table-only discovery of
(P1), the output on passing inputs is exact, with the same
eventual common length 2^floor((1-eta/400)n) and zero full
comparison gap as Q158, even for unequal spellings supplied
to the test and polynomially many fresh calls. On a failed
public search keep exact verified padded source fallback
without a comparison claim. All work is bounded poly(N,s).

The use of a is to permit very different budgets in
different pools. In the nonnegative case one can assign
each piece by d_j and pay essentially w_j sqrt(d_j),
not w_j times a common estimate of the domain sizes.
Section 2 of the discovery note gives the real-score form.

## 2. Two types of draws

Write H_a=min(B_a,D V_a). Skip H_a<1. The total load
on any skipped pool is <N/D. For each such pool mark
all rows with h_ax>=1/r as exceptional; they number
<=r N/D. This is just an accounting set, not a table
needed at evaluation. On retained pools write H=H_a,
B=B_a, V=V_a. H is a dyadic power >=1.

* **Dense, B<=D V.** Draw a single piece with probabilities
  w_aj/B, filling with the empty option. Report exactly
  on its domain. The signed probability is F_axy/H.
  There is no conflict with a second active piece.
* **Sparse, B>D V.** Independently activate each piece
  with odds w_aj/H and report only at a unique hit on x.
  The signed probability is

      F_axy/H times product_(j:x in A_j) (1+w_aj/H)^(-1).

  Mark h_ax>H as exceptional. There are <=N/D such rows,
  since H=D V. On every other row the product is at least
  exp(-1)>1/4. It never exceeds one, including on exceptions.

Consequently outside at most O(r^2 N/D) rows **some**
retained pool has F_(a,x,P(x))>=1/r and signed true
probability >=1/W_a, for W_a=4rH. This follows by
averaging (P1) and the upper bound F_(a,x,P(x))<=h_ax.
In **every** retained pool, on **all** rows, wrong signed
probabilities are <=1/(16W_a). For negative scores
this is immediate. The asymmetry is essential: a pool
can safely return nothing on a row passed by another.

## 3. Fixing, counts and conflicts

Use the deterministic Q142 Sections 2-3 construction
independently in each retained pool, with W=W_a and
K0=4096(n+1) in place of its K. For bin q=1/W,2/W,...,1
let l_q=K0/q and t_q=K0 q W^2. Use frequency through
K0 W, first hit through l_q, and signed average through
t_q as there. An abstention never counts. The required
concentration and presence events use unsigned and signed
pair probabilities p,u, not a promise of large u at every
true entry. In particular:

1. Assign an edge its largest bin <= observed frequency,
   default 1/W. For a represented edge p<=4q by Q142's
   frequency event, also when p<1/W.
2. There is at most one accepted occurrence per edge.
   The signed average differs from u by <=1/(4W). Its
   strict test >1/(2W) excludes **all** wrong edges.
3. If the true signed probability is >=1/W, p>=1/W and
   q<=3p/2, so the first hit is represented and accepted.
   A weaker true edge may or may not pass, harmlessly.

Thus within each pool each input has zero or one
acceptances and any acceptance maps to P(x).

For draw i let J_i count its active pieces, at most
one in the dense case. Use the two-sided charge

    Z=sum_q [ l_q sum_(i<=t_q)(1+J_i)
               + t_q sum_(i<=l_q)(1+J_i) ],
    Z0=2(1+log2 W) K0^2 W^2 (1+B/H).

E Z<=Z0. In a sparse pool count a conflict at the
first true report on x, if any, when another active
piece has P(x) in its image of its domain. Conditional
on the unique reporter at x, other active pieces
through x are excluded, all remaining coins unchanged.
Earlier absences are independent of this draw. Thus
the expected count U is <=sum_x b_(a,P(x))/H<=N/D.
There is no need to test acceptance in this charge.
In the dense case U=0, irrespective of total load.

Fix all draws by conditional expectation of the sum
of Q142 failed requirements, Z/(4Z0) and U D/(4N).
It starts below one by the Q142 tails. In a dense
draw enumerate one discrete choice. In a sparse draw
use Q158 Section 4: for each allowed reporter take
its probability times other misses at x and subtract
the corresponding event with all its destination
competitors also absent. Sum over mutually exclusive
reporters, multiply by earlier true absences. These
are elementary products even with partially fixed
coins. Across draws convolve the three-valued laws for
each concentration event separately. Denominators
divide products of polynomially many rational input
denominators with polynomially bounded powers, giving
polynomial bit work. We obtain no failed requirements,
Z<=4Z0, U<=4N/D in each pool. In particular,

    W^2(1+B/H) = 16 r^2 (H^2+H B)
                  <=32 r^2 D K^2,                              (P2)

since H<=B and H<=D V with B V=K^2. This takes the
minimum by actually changing the draw. Independent
activations even on dense pools at rate 1/B would
not by themselves give the same collision estimate.

## 4. Select once outside each completed pool

For a prefix c of log2 D bits use six distinct helper
prefixes a0,b0,f,g,p0,q0 different from c, common to
all pools at c. Write x=(c,z). For each candidate i
form the permutation V_i from its active pieces as
in Q158 Section 5 with a0,b0 primary. Suppress swaps
touching **any of the six** helpers, and require equality
between the resulting guarded word and Q_j on the
input, in addition to the domain. The guarded word
fixes the helpers; any retained destination is outside
all six. The equality test costs (L+1)2^o(n) by Q134.
The product of inner triples need not realize all
the proposed images at once.

For the given pool form U_a as the product over
candidate positions of

    V_i ((f,z),(a0,z),(g,z))_[accept at this position] V_i^-1.

This acts on the whole suffix context. It fixes p0,q0
everywhere. At an acceptance the inside action on
(a0,z) is correct unless that first true report has
a conflict or the selected original trajectory meets
a helper. Otherwise the unique reporter's primary and
destination points are disjoint from all other inner
triples, including those from unselected inputs.
Deleting each bad triple **after conjugation** costs
at most three changed points. The resulting ideal
U_a^* consists of disjoint ((f,z),P(c,z),(g,z))
on the good accepted subset. Sum the bad counts over
all prefixes and pools, not just the winners. Choosing
the helpers by table scans at each c, the total e is
bounded by

    4 r N/D + 6 r (L+1) N/(D-1).                              (P3)

Indeed acceptances are fixed before helper choice,
at most r per input. The original trajectory is the
one in its reporting piece. Avoidance suffices for
the guarded equality, not conversely.

Compute a flag for pool a having any acceptance at
x and all earlier pools having none. It uses the
**original** acceptances, without helper or conflict
tests. Form the product over pools of

    U_a ((p0,z),(f,z),(q0,z))_[first successful pool] U_a^-1.

The middle flag is computed once per pool. Substituting
ideal U_a^* costs <=6e changed points summed over c by
bi-invariance. In the ideal product, selected triples
have middle point P(c,z) if good and (f,z) otherwise.
They are disjoint across all pools: P is bijective,
good destinations are not helpers, and at most one
pool was selected per x. No pool chosen is also
allowed, costing one missing row. Thus its action on
(p0,z) gives the desired image except on at most
e+O(r^2 N/D) rows over all prefixes. A conjugated
suffix flip on p0 and the Q142 Section 5 pair comparison
now cost at most 12e+4(e+O(r^2 N/D)) changed points
per direction. The residual is even and is repaired
exactly as there.

For each fixed c the literal price of all acceptances
in a pool is (L+1) Z 2^o(n): report bits by masked
XOR, count unique activations, compare candidate and
list side, use Q141 small-modulus tests. Both terms
of Z are needed. The inner V_i cost is covered too.
Existence in a pool and the first-pool flag take only
constantly many further levels of the same count tests
over these predicates. The extra polynomial number
of pool copies costs 2^o(n); copying a whole existence
test per occurrence would not suffice. The price per
direction including repairs is at most

    2^o(n) [ (L+1) D^2 K^2 + (L+1) N/D ]
       <= N^(1-3 eta/4+o(1)).

Use Q142's Q24 assembly with floor(eta n/2) and its
hundredth rounded down, on P inverse, then invert.
Verify all points, pad with lengths two and five with
the same maximum against s(n)+6 for n>=2, canonical
finite startup, empty for zero wires, one-wire parity
exception as there. All choices use fixed public order.
The proof uses those earlier constructive synthesis
lemmas, not the separate conditional scalar route.

**Limit.** This does not learn arbitrary hidden load
bands satisfying (158.1). In particular large wrong
scores allowed on heavily loaded rows in that condition
need not obey (P1). It gives a different linear
certificate, retaining cancellations within each pool
and allowing true scores to add across pools.
