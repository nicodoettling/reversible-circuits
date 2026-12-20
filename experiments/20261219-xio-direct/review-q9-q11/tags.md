# Q28 check and selecting tags from invariant differences

20 December 2026. **Keep, restricted; author argument.** Reviewed
[Q28](../packet-tags.md) at SHA-256
3f8ddbdcbd0d009e4a8c1b9ddd97e8817d746f2937ff6e8fbf308a4b045ba883.
Same conventions, parameters and earlier deterministic inputs as Q28
and [my Q27 review](packets.md). No new premise.

**No blocking error found.** Section 2's feasibility is on the full
edge space even though the dictionary is supported on just one tag.
Full uniqueness ensures retention for every covered row. In Section 3
the identity g(z)=g(x) uses transport for the *same i* at Cx, before
asking whether Cx chooses that i. Only on the intended difference is
the latter needed. Thus wrong charts do not exchange good sources.
On a self-partner list an increasing bijection fixes every member.
Across charts each used destination is counted at most once, even
though nonselected lists can be numerous. The chart price fits because
floor(a/256)>=4s; H^2 R^(-78) and H R^(-9) are both O(1/H).
Parity is needed only for the final correction, not the ideal factors.
The floor losses in the Q24 interface leave the stated length slack.

## 1. A relaxation not needing a listed h

Write an edge as (x,z) with shift v=x+z. Use Q27's degree-4a invariant
labels. Mark edges unique in their entire row and column. Optionally
shrink this set: solve again for invariant degree-4a functions of x
at each shift, required zero outside the marked set. Let G be the
union of their supports (take the union for a basis). All these tests
are table linear algebra. Every commuting permutation with the Q28
displacement bounds has its entire graph in G by its indicator.

Compute a basis of the binary polynomials p of degree <=4a satisfying

    p(x)+p(z) = p(Cx)+p(Cz)                 for (x,z) in G.         (T)

Compress the joint vector of vertex values, without identifying any
unequal pair, to <=3n bits by Q27 Section 2's halving. Call it L(x).
One may separately try just linear p throughout.

**Sufficient condition.** Allow any distribution on commuting
permutations S with the Q28 displacement bounds, independent of x.
Neither it nor a single sample from it is needed for generation. Put

    p_x(u) = Pr_S[L(Sx)=u].

It suffices that

    (1/N) sum_x sum_u p_x(u)^2 <= H^(-6).                          (1)

There are no prescribed tag shifts. With the linear variant the output
of selection below can be a surjective linear h, but the proof still
uses partial transports rather than (28.1). With all polynomials the
tags need not be linear at all.

**Selection.** Try every biased binary Toeplitz hash of L down to s
bits as h; poly(N) choices. For fixed x and target t the mass of S
with h(Sx)=t has mean 1/H and variance <=sum_u p_x(u)^2/H by pairwise
independence. Thus the expected number of x for which **any** target
has mass below 1/(2H) is <=4N/H^4 by Chebyshev and union. This works
even for the target h(x)+i; do not assume independence after cancelling
the bias. Expected size of h^(-1)(0) is N/H. Consequently one trial
has <=16N/H^4 bad x and <=4N/H zeros. Only the latter bound is tested
directly. The former implies surjectivity eventually. For the linear
variant one can drop the bias of this successful trial: every target
mass is just permuted and all fibers have size N/H.

## 2. Why the proof still works

For tag i multiply **each** Q27 score atom at shift v by

    [h(x)+h(x+v)=i].

Keep all shifts. The graph indicator of any witness S multiplied by
this mask is invariant everywhere: (T) applies on its graph, and off
its graph both images have indicator zero. Its absolute coefficient
bound in the masked dictionary is still W=R^6, using the old expansion
*before masking*. There is no Fourier expansion or degree charge for
the mask in this step. Labels for uniqueness use the original unmasked
permutation indicator.

For each i continue while |A|>32N/H^4. On at least half the remaining
sources a fraction >=1/(2H) of the witness distribution hits the
desired tag. Thus some S hits >=|A|/(4H) and some shift of that S
hits >=|A|/(4H R^2)>=|A|/(2R^3) eventually. This is precisely the
strengthened Q27 score objective, using D_v with the tag test and
full uniqueness. The bounded score algorithm and thresholding carry
over verbatim: atoms still have magnitude <=W and a single shift,
and eligibility implies the tag test. For a fixed shift the mask
is common to all atoms on it and can be evaluated once. Its vertex
polynomials cost <=1000a+O(log n) depth as in the Q27 review, within
Q28's 400000a chart allowance.

Mark q_i undefined if no edge is retained; this happens at <=32N/H^4
sources per i. Off Q28's small C-stable B, definedness itself transports
for each i by the same star argument. In each chart put any undefined
assignment at x itself with a special last key, **outside** the ordinary
part of its destination list. Count it for bin placement but never swap
it. Allow shift zero as well; the list bound H R^21+1<=R^22 still fits.
On ordinary entries Q28 (28.4) holds by the tag identity alone, not
linearity. On the intended difference outside B, either both assignments
are undefined or both ordinary, since the same i is selected. Hence
the ordinary prefixes still match after discarding contaminated pairs.
Undefined points add at most H times H times 32N/H^4=32N/H^2 errors
over all charts, even by charging all charts. The used center bound
becomes 8N/H since h has <=4N/H zeros. All other errors and prices
remain as in Q28, proving the same conclusion under (1). Try candidates
with the usual caps and verify; no unknown distribution is consulted.

## 3. Concrete consequences and limit

For the Q27 split take S uniform over S_u, u in K. The images of x
are distinct. In the linear variant compute

    D = span { x+z+Cx+Cz : (x,z) in G }.

The test vectors for (T) span its annihilator. A signature fiber
contains <=2^dim D points. Thus dim D<=dim K-6s suffices for (1);
in particular dim D<=2a+floor(a/4) works eventually. This does **not**
require E contained in D, nor constant tags for each S_u.

For a nonlinear example, it suffices that on G the differences
F1(x)+F1(z) are unchanged on applying C to both arguments, in the
normalized coordinates of Q27. This holds automatically on the
S_u graphs. Then every coordinate of F1 occurs in (T), L separates
all vertices, and (1) holds. More generally one needs only 6s
independent projections on K among the linear forms of F1 satisfying
(T). These conditions are proof witnesses, not data used by the
compiler. **Open:** additional viable edges in G may impose further
equations. Neither the collision bound nor the restriction on those
additional equations is established from the Toffoli count alone.
