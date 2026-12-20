# Paired columns with shared private address factors

20 December 2026. [Checkpoint](paired-columns-checkpoint.md),
[previous (7)](group-tags.md), [December B](../plan.md).
**Keep: proved restricted exact publisher, conditional whole-record
programming proof, also an unconditional alternative.** This does
not give the unrestricted Q9 publisher.

The useful correlation is to move the cross term out of individual
slots altogether. Many slots use one masked horizontal matrix. Each
vertical change then moves **both** masks on the base table. For a
horizontal change a whole direction of that table's second mask
can be resampled before the DDH comparison. No table of pairwise
group products from the checkpoint is needed.

## 1. Exact domain

Use N=2^n, rightmost first, and the prime field of
[Q62 Section 1](../grid-translation.md). For the group version use
exactly its ordinary DDH term eta at enlarged nonuniform poly(N)
sizes, [x]=g^x, p>=2^(n^2), poly(n)-bit metadata and unique group
strings. All sizes below are poly(N). One bucket has m vertical
and l horizontal positions and J addresses. The following are public:

* H of size r by J, full row rank, with a fixed right inverse.
  Dependent rows can first be absorbed into the base coefficients.
* Nonempty address sets S_g, g=1,...,G, possibly overlapping, and
  widths k_g>=1. Let E_g be the space of r-rows lambda for which
  lambda H vanishes off S_g. Use a fixed public basis per space.

The given data are m by l matrices M_a for a=1,...,r, and for
each g a k_g by l matrix Q_g and m by k_g matrices P_gj for
j in S_g, extended by zero elsewhere. The exact target is

    B_j = sum_a H_aj M_a + sum_g P_gj Q_g.                      (1)

For arrays indexed by j write (L H)_j=sum_a H_aj L_a, including
matrix coefficients. Write L in E_g when each scalar coefficient
sequence belongs to E_g. No searches for private descriptions are
required: both inputs to a comparison are supplied.

**Comparison class.** Require identical B and, for each g,

    (P'_gj Q'_g - P_gj Q_g)_j = L_g H,     L_g in E_g.          (2)

In particular equality alone suffices for one unrestricted set
S_1=[J]. It also suffices for disjoint sets when the public row
space of H is closed under restriction to each such set: restrict
the global equality and use disjointness. For general overlapping
sets, (2) is extra. It allows unrelated factorizations, any ranks
up to the cap, private horizontal indices, and insertion, removal
or reuse across **all** the addresses of one set. Neither the
address sets nor their widths may disclose a private choice.

## 2. Issuer and exact reader

First, within a set, take a projector F onto the column space of
the given Q in its k-dimensional factor coordinates. Thus FQ=Q,
including F=0 for Q=0. Draw an independent uniform invertible k by k
matrix R and use P_j F R, R^(-1) Q in place of P_j,Q. This keeps
all products. The remainder is also a valid issuer on arbitrary
raw factors, without that preliminary step; Section 4 explains
why it is useful for arbitrary refactorizations.

Draw independent uniform A of size m by 2, T_a of size 2 by l,
and per set, with e_g=k_g+1,

    W_g : e_g by l,          y_g : k_g by e_g,
    U_ga : m by e_g,         x_gj : 2 by k_g (j in S_g).

For U the draw is uniform in E_g independently for each scalar
position across a. Put x_gj=0 outside S_g. Publish [A], [W_g],
and exactly the following fields (brackets mean group strings,
everything else plaintext):

    [Y_a] = [M_a + A T_a + sum_g U_ga W_g],
    [r_gj] = [A x_gj + P_gj],        h_g = Q_g + y_g W_g,
    Z_j = -(T H)_j - sum_g x_gj h_g,
    D_gj = -(U_g H)_j - P_gj y_g.                              (3)

No separate U, x, y, T or R. Omit r,D off S_g, where both
exponents or values vanish. At (s,t,j) form the group element
specified by entry (s,t) of

    sum_a H_aj Y_a + A Z_j + sum_g (D_gj W_g + r_gj h_g).       (4)

Every product used online has a plaintext factor. Substitution
cancels both base masks, every A x h and every P y W, giving
exactly [B_j]. For field targets in {0,1} the identity test
therefore gives the bit on **every** tape. There is no step
extracting field entries from group elements.

## 3. Two whole-record changes

All changes here concern the raw issuer (3). Conventions about
finite draws are given below.

**Vertical.** In all sets at once let

    P'_gj = P_gj + b_s (lambda_g H)_j,
    M'_a  = M_a - b_s sum_g lambda_ga Q_g,

where b_s is a vertical unit column and lambda_ga is a row of
length k_g, each coefficient sequence in E_g. Program A v=b_s
with v a hidden uniform nonzero 2-column, using the transpose
of [group-tags Section 2](group-tags.md). Cost m eta+O(1/p):
given [A] alone everything dependent on A in (3) is a known
linear combination in group form. At fixed programmed A,v set

    x'_gj = x_gj - v (lambda_g H)_j,
    T'_a  = T_a + v sum_g lambda_ga h_g,
    U'_ga = U_ga - b_s lambda_ga y_g.

These are translations preserving the joint law conditional on
the y,W and the programmed data. The U translation is in the
prescribed space. The change to Y_a is b_s times
sum_g lambda_ga(-Q_g+h_g-y_g W_g)=0. Both terms in Z change by
opposites, as do the terms of each D and r. This is literal
equality of all fields. Unprogram at the same cost.

**Horizontal.** In one set suppress g and let c be a nonzero
k-column, q an l-row. Allow

    P_j c = (L H)_j,       Q'=Q+c q,       M'_a=M_a-L_a q,       (5)

with L_a vertical columns in E_g. Complete c to a basis [c | C].
Generate the uniform y as c z+C V with z one uniform e-row and
V an independent (k-1) by e uniform matrix. Generate U_a as
Ubar_a-L_a z with Ubar an independent uniform E_g mask. This
is the original joint law by translation, even if L=0. Now
all dependence on z is via the single **plaintext** row d=z W:

    h = Q + C V W + c d,
    D_j = -(Ubar H)_j - P_j C V,
    Y_a contains M_a + Ubar_a W - L_a d.                       (6)

In particular the terms in D involving z cancel before issuance.
The rest of the record, including Z and the other sets, uses
only [W], V W, d and independently available scalars.

Replace d by a uniform independent row for l eta+O(1/p).
Here the plaintext claim needs care. Except for z=0 (probability
p^(-e)), the joint sampling of z,W,d can instead start with d
uniform, z uniform nonzero, W uniform subject to z W=d. For
fixed d,V this is exactly [group-tags Section 2](group-tags.md)
with at most k-1=e-2 plaintext projection rows. In a row basis
starting with their span, the last two rows b,u of the transformed
W have u equal to a known multiple of d plus a known combination
of the earlier rows and a common uniform scalar times b, except
with probability <=1/p for the last coefficient of the transformed
constraint to vanish. The free earlier rows give V W in plaintext.
Generate [b] and the common products by the usual l ordinary DDH
hybrids, one entry at a time; all other b entries use fresh known
scalars. Replacing the products by independent group elements
gives independent uniform [W] with the same free plaintext rows.
Thus no DDH product has to be provided as a field element.

In this independent experiment translate d'=d-q. The two changes
in h and in M_a-L_a d cancel exactly; D does not involve d.
Reverse the replacement. This proves the second comparison even
when P is nonzero and the **same h** is used at many addresses.
The k=1 case has no V rows. Neither comparison exposes issuer
tapes; arbitrary supplied descriptions and honestly generated
other records can accompany the comparison.

## 4. Arbitrary refactorization and cost

Stack P vertically on (s,j). Let pi take the quotient of each
vertical row's address vector by E_g H, equivalently subtract
its component along a fixed public complement decomposition.
Use only addresses in S_g. Extend pi columnwise. Condition (2)
says pi(P Q) is identical on the two sides. Since im F=im Q,

    im pi(P F) = im pi(P Q).

Two linear maps out of the same k-space with identical image
differ by invertible precomposition: lift a common image basis
on each side and complete by kernel bases. Couple the two
uniform R's by this fixed invertible change, so the resulting
pi(P)'s agree. This reasoning uses only supplied field arrays.
The transformed factors themselves need not agree.

First change the transformed P's, keeping the first Q's, by at
most m vertical changes. The coefficient rows required exist
because pi of each difference is zero. Then in each set the
columns of the remaining Q difference lie in the kernel of the
new pi(P): equality of pi(P Q) and the aligned pi(P)'s give
this directly. Expand the difference as sum c q using a basis
of that column span. Each term satisfies (5), so at most k_g
horizontal changes suffice. Every step preserves (1); after
the factors agree the base coefficients agree by full row rank
of H. Intermediate raw issuers need not repeat the projector.

For one issuance the resulting gap is bounded by

    2 (m^2 + l sum_g k_g) eta
       + O((m + sum_g k_g + G)/p) + poly(N) 2^(-2n^2).         (7)

Use a uniform square draw for R, replacing singular matrices by
identity (loss <=sum_{i>=1} p^(-i) per draw by column exposure).
Use ceil(log2 p)+2n^2 fair bits reduced modulo p for field draws,
including bounded simulations; draws over nonzero sets can use
the same extra precision with their own cardinalities. Every
fallback preserves the algebra. All steps are bounded poly(N)
on explicit input arrays. The gap telescopes over independent
fresh issuances and buckets with the enlarged cost of the full
nonuniform test, uniformly for the supplied comparisons. The
auxiliary changes can depend on the sampled public parameters
and supplied data; they are generated in the reductions, not
advice conditioned on a particular favorable group.

**Price.** Including H and public incidence routing, the storage
in field/group words and indices is

    O(r m l + r J + m + J l
          + sum_g (k_g+1)(l + m |S_g|)).                      (8)

The bases of E_g and the right inverse are issuer workspace,
not needed online. Put w=max_j sum_{g:j in S_g}(k_g+1). The
reader uses O(r+w+1) selected powers. For r,w=poly(n), m,l
comparable to sqrt(I), I=m l comparable with J, (8) costs
I^(3/2+o(1)), since the nonempty sets have total weighted
incidence <=J w. There is one Y bank, not G of them.
For literal bit programs, pack the incident records by j in
w padded positions and select h,W by their public set indices
(or duplicate them per incidence at O(J w l) total). Precompute
powers of two of stored group entries, select by exponent bits,
and use the [group-tags Section 3](group-tags.md) reader condition
of bounded fan-in o(n) depth for poly(n) products and identity
testing. This condition is separate from DDH. Address scans and
the whole-product conversion of [Q9 Section 6](../common-affine.md)
cost I^(3/2+o(1)) five-state letters for the bit case, including
both options and inverse copies. The bounded schedule uses only
public widths. Group operation time alone is not a depth proof.

## 5. Scope and a deterministic version

**Unconditional on this domain.** For (2) there is also a direct
normal form. Project each stacked P_g Q_g by the same pi, take
the lexicographically first independent columns in index order
as a basis and store their coefficients for every column, padding
to k_g. The rank does not increase under left projection. The
discarded part is uniquely L_g H; add its coefficients to M.
The new base is common by equality of (1) and full row rank.
Store just this base and the projected factors. This proves
identical publication on (2), within (8), using ordinary field
arithmetic instead of group operations. For poly(n)-bit p,
parallel partial products, carry-save sums, parallel final
addition and reduction by a fixed precomputed reciprocal
(one correction on a bounded product) suffice in O(log^2 n)
depth for poly(n) terms. The same program price follows. This
version works over F2 as well. DDH is not necessary for the
restricted table theorem; Sections 2-4 instead give the direct
randomized implementation and joint programming of the factors.

**Boundary and first open step.** With E_g=0 no base change
can be assigned to that set, but all its equal-product
refactorizations still compare. With one set and k=1 a single
private horizontal point can be used at arbitrarily many j,
including deletion to zero. Conversely making one set per j
permits arbitrary private points at the right price but does
not imply (2): a base change spanning several addresses need
not separate into singleton-supported row-space vectors.
Putting all addresses in one set removes (2) beyond equality
but may require k=l even for a single point per address.
For example, with r=0 and J>=l the first l addresses can use
the l distinct horizontal unit rows at one fixed vertical row.
The stacked matrix then has rank l. These are boundaries of
this proof, not claims about other issuers.

**Unresolved:** retain a subtable total incidence price while
allowing a change of sparse points that is H-linear only in
aggregate across the sets. Neither (7) nor the deterministic
normal form supplies that step. There is no general December B
conclusion and no additional security premise here.
