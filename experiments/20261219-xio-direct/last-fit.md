# Q152. Last successful fit along a nested chain

21 December 2026 on 146675c with the experiment delta.
[Contract](plan.md), [masked bank](constructive-resume/omission.md),
[rank price](constructive-resume/projected-masks.md),
[Q151](anchor-issuer.md), [review](constructive-resume/anchor-audit.md).
**Author proof of adaptive selection and utility. Unrestricted
comparison remains open.** No new assumption.

Here the publisher can take the **last setting that actually works**,
with no prespecified distribution on the price. It need not know which
settings would yield agreement. It suffices that *some* setting works
and has a common optimizer, even if it is different for each pair of
coupled histories. This uses a common hyperplane, not a union bound
over all anchor changes or a general stability assertion about
optimization. The reward differs from the rank price note's (11).

## 1. Generated equations

Use the four-stream leaf, notation, public fields, ordinary terms
and Section 1 parameters from the masked bank. Real includes a
genuine helper from the outset; use [projected masks, Section 3](
constructive-resume/projected-masks.md) with no extra C masks.
Real forms U=F(s_0)+sum_{j>0}Y_j and samples genuine projections
at all slots. Sim does the same using the supplied Y_t and all
other keys but makes the t masks with independent fair responses.
As always Y_0=U+sum_{j>0}Y_j. The per-projection row P_jl acting
on H_l(m) gives F(s_j+e_jl)_m for genuine j. No omitted coins are
used in Sim. The comparison below first couples genuine projections
everywhere, then changes t to fair responses by the ordinary switch.

At every m take a fixed list of binary vectors a of length T,
including all unit vectors. Use just those units by default;
additional vectors may have either parity. Take at most poly(N)
with a public polynomial bound. For each pair m,a create the
formal equation vector, over F2,

    x = (a[1] H_1(m),...,a[T] H_T(m), |a|_2 Y(:,m)),             (152.1)

where |a|_2 is parity, and Y(:,m) contains the r actual answers.
A retained x asks that the first Td bits map to the final r bits.
Keep x in Real iff

    sum_l a[l] (P_jl H_l(m)+Y_j(m)) = 0 for every j=0,...,r.

Sim requires these equalities only at j!=t. Write A for Real's
multiset of kept equations, B for Sim's at the genuine intermediate
step. Repetitions are counted. The sets are not printed.
All equations on either side are consistent. Real's original
rows work on A. The companion rows and the parity fill-in at t
work on B, including even a, since U is an H coordinate.

The key extra structure is a *single* functional on this entire
ambient space, not one impairment per address. Let

    D_l = b_U + sum_{j=0}^r P_jl,
    d0(x) = sum_l D_l x_l,

where x_l are the first T blocks; ignore the labels. To avoid a
notation collision, d0 here is a functional, not the arity in the
leaf threshold. Evaluating d0 on (152.1) gives the sum of all
r+1 left sides above. On B this is exactly the missing test. Hence

    A = B restricted to ker d0.                                 (152.2)

This is equality of indexed multisets, not the stronger assertion
that span A = span B intersect ker d0. For example two independent
vectors each of defect one have sum in that kernel even when A
is empty. No computation in Sim needs d0.

## 2. A finite chain with an exact agreement threshold

For a multiset C=A or B, and nonnegative rational s, put

    K_C(s) = least maximizing subspace of
             #{x in C : x in K} - s dim K.                      (152.3)

The least convention includes all ties. At s=0 take span C.
This is the rank-price optimization on **individual equations**.
Section 5 of projected masks implements it by submodular
minimization on explicit indices, with binary ranks by elimination.
For completeness, one minimizes s rank(Q)-|Q|, clears denominators,
multiplies by (#C+1) and adds |Q| to select minimum cardinality.
All magnitudes are polynomial for the price list below. For an
integer submodular function g so obtained with g(empty)=0 start
at the zero vector on the unit cube. In decreasing coordinate
order let v be the increments of g on the ordered prefixes. Then
v.1_Q <= g(Q) by diminishing returns, and v.x is a convex
combination of prefix values. Until a minimizing prefix occurs,
v.(x-1_opt) >= 1. Project x-v/H back to the cube coordinatewise,
where H>=1 is a polynomial integer upper bound on v.v. Squared
distance to 1_opt drops by at least 1/H. Record the best prefix
over H (#C+1)+1 rounds. All iterates are on a grid of denominator
H. The minimizing set spans the required least space since a
maximizer need only contain the span of its retained indices,
and an optimal index set includes all indices in its span.

Three facts about this chain:

* Containment of a vector is supermodular on subspaces. Dimension
  is modular. Least optima exist by closure under intersection.
  They are spanned by the retained equations, including at zero.
* K_A(s) is contained in K_B(s). Indeed the added reward for
  B minus A is increasing under inclusion. Apply supermodularity
  to the A score on the two optima, using that the extra reward
  can only increase from the B optimum to the sum. The intersection
  is then A-optimal and leastness gives the claim. The same argument
  with added reward (s'-s)dim K gives K_C(s') subset K_C(s)
  when s'>=s.
* At every price,

      K_A(s)=K_B(s)  iff  K_B(s) subset ker d0.                 (152.4)

  Necessity follows from (152.2). For sufficiency, both scores
  coincide on K_B(s), hence their maxima are equal. K_A(s) is
  then also B-optimal and leastness in both directions applies.

Thus once equality occurs it persists through **all larger
prices**, even with ties. It is not necessary to know or guess
the additional row in order to use this fact.

Let H0 be the total number of proposed equations before filtering,
n0=Td+r. Take the common sorted set of 0, H0+1 and all fractions
j/k with 0<=j<=H0 and 1<=k<=n0, deduplicated. This is polynomial
in N. It contains every breakpoint of either integer-count score.
At each breakpoint the least optimum continues immediately to
the right: it has minimum dimension among maximizers, and any
other maximizer of that dimension must be equal to it. This
list visits all possible least optima without testing real prices.
At H0+1 both spaces are zero.

## 3. Last success, not the first good comparison

For each price from largest to smallest solve for a common-tie
linear map from Td bits to r bits realizing the current K.
Only the span is used. It is consistent since its retained
equations are. From these new rows recompute at every address
the first odd projection combination reading Y(:,m) correctly
in every row, by binary elimination as in projected masks (12).
Allow all combinations here, not only the proposed list.
If none exists restore the column from Y using the ordinary
padded list. Accept if at most Rcap=floor(M^(7/8)) restorations
are required. Use the first accepted result in this descending
search, equivalently the largest successful price. The test
includes actual repairs, not the number of equations discarded.
No monotonicity of the test is needed. A fixed schedule may try
all prices, retaining only this output. No candidates, raw
equations, decision trace or exceptional private data are emitted.

At zero every retained unit is honored. For q=(r+1)Dp an
address lacks a jointly clean unit with probability <=q^T,
by independent noises across projections and a union bound
at one projection. Thus Real needs its clear all-tape fallback
with probability <=M q^T. Sim uses a bounded dummy on failure.
There is no conditioning of either procedure on success.

**Adaptive coupling lemma.** In the genuine comparison let s_A
be Real's largest accepted price if any. If at *any* accepted
Real price the spaces agree, then at s_A and every larger
price the spaces agree by (152.4). Sim sees identical decisions
and identical output there. In particular it cannot select a
different, larger price. Conversely a common optimizer at the
chosen successful price itself witnesses the sufficient event.
This does not assert that unequal spaces force different words.

There is an exact simultaneous calculation of the remaining
charge. Generate every genuine slot once. For each possible
t use B_t with just that private test erased. On Real success put

    Bad = {t in [r] : K_(B_t)(s_A) not subset ker d0}.

This same d0 works for every t. Put Bad empty on failure. The
ordinary change at t is still legal: after passing to B_t the
entire optimization and publication can run with only the
challenge fields there and the supplied Y_t. The joint Boolean
gap given keys and a uniform target, including the clear fallback,
is at most

    T eps_L + M q^T + E[ |Bad|/r ].                              (152.5)

The last expectation uses all genuine slots. This is valid for
the averaged test with index and keys supplied, not a claim that
they are hidden. The set Bad is a proof calculation in Real's
probability space; the actual price selection never queries it.
For unit lists another sufficient pointwise test for t not in
Bad is that for every W strictly containing K_A(s_A),

    #{x in B_t : x in W but not K_A(s_A)}
       <= s_A (dim W - dim K_A(s_A)),

provided K_A(s_A) is contained in ker d0, as it always is. In
fact this is equivalent by monotonicity and leastness, and holds
also for nonunit lists. It is decidable by computing the two
optima, not by enumerating W.

## 4. Price and first missing estimate

Only at issuance do the extra polynomially many fits occur.
Print exactly the projected-masks Section 8 object at one
selected price, including fresh columns, live flags, ordinary
fields if retained and full corrections. Thus the same bounds
poly_D(n)[T d(u+1)+M^(7/8)] global and poly_D(n)(T+1) batch
apply. No factor for the price list occurs in the word. The
odd system and the parity conversion on five states are unchanged.
All operations have bounded polynomial time and use only the
ordinary mask input from the one-sided comparison. The stated
conditional outer interfaces including their own assumptions,
same-wire synthesis, small-n exceptions and fresh-call bounds
are still necessary. (152.5) alone is a constant-scale leaf test.

**First gap:** prove, for example, E[|Bad|/r] <= 1/(32 C0)
eventually for the specified iid inputs and masks, or improve the
issuer. A single fixed price giving both utility and agreement
would suffice, but is no longer needed. Nor must the price chosen
be a useful one for *every* designation. Rank one of the missing
test does not bound its persistence down this chain: identical
defective equations repeated b times can already pay a price
just below b to add a dimension. We have no general estimate
meeting the threshold. No new cryptographic comparison is a premise.

## 5. Small checks

At 146675c plus these drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_last_fit.py

[Script](check_last_fit.py), [counts](last-fit-results.json).
Over F2^3 enumerate every multiset of at most five vectors, every
binary linear functional, and all 16 subspaces. The 10,296 pairs
of lists give 144,144 price comparisons, plus midpoint checks
between breakpoints. In 3,087 pairs the span of the filtered
list was strictly smaller than the intersection of the span and
the kernel. The last-success check covers every binary decision
function on the union of the two chains: 63,167 of 107,644 cases
had a common successful price, including 6,020 with at least two
changes of the acceptance bit along the Real chain. These are
abstract checks of selection only. No estimate of Bad is inferred.
