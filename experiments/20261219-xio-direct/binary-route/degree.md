# A degree gap for translation conjugates above n Toffolis

20 December 2026. **Keep, partial. Author proof.** Under
[December B](../plan.md), N=2^n, rightmost acts first, the
following is an unconditional structural bound on the actual tables.
It is **not** a proof of a canonical compiler at this count.
Affine gates are unlimited in the witness. There is no prescribed
outer basis, no rank condition on the targets, and no security
premise.

## 1. Statement

All degrees are binary multilinear degrees. Put

    beta = 2^(-36),    D = floor((1/2-beta)n),
    l = floor(beta n), zeta = 2^(-25).

Suppose the n-bit endpoint P has a spelling with at most
(1+beta/4)n two-control Toffolis interleaved with arbitrary
invertible affine operations. For all sufficiently large n there
is a subspace B of dimension at least l such that for every
nonzero b in B, C_b=P^(-1) T_b P satisfies the following dichotomy:

1. C_b commutes with translations by a space of dimension at least
   floor(n/100); or
2. There is a set E_b of at most 2^(-zeta n) N points, **common to
   all observables below**, such that for every degree <=l polynomial
   H(x,y) the table H(x,C_b(x)) agrees off E_b with a polynomial
   in x of degree <=D.

In fact either the first conclusion holds throughout B or the
second does. We get a small affine-flat cover for part of the
error, and bound the rest by counting partial computations. No
independence between different b is needed. The conclusion also
holds in the inverse orientation.

For comparison with the earlier interface, (1) is the
directly enumerable commuting case of Q24. In (2) each observable
has an exact whole-product reader of length

    poly(n) (sum_(i<=D) binom(n,i) + 2^(-zeta n) N)
       <= 2^((1-beta^2)n)                                         (1)

eventually: use its low monomials plus equality tests for the
disagreements, all XORed. The entropy bound follows from
1-H_2(1/2-beta)>=2 beta^2/ln(2). This is an existence bound,
**not a table-only choice of those readers**, and not a way
to apply the D2.1 interface to Boolean readers instead of
permutation words. Section 6 explains the distinction.

## 2. A prefix calculation

Remove a final segment of up to floor((n-l)/2) Toffolis, filling
it if possible. Write P=G F. The inverse of G carries a space B
of dimension >=l through as translations, by imposing two zero
control differences per gate as in Q26. The prefix F has

    t <= (1/2+beta)n

Toffolis eventually. Fix any target translation v at the end of
F. We prove the dichotomy for C=F^(-1) T_v F.

Use the input coordinates for propagating the affine linear
parts of F. At gate i, 1<=i<=t, its two control bits on x
are the pair

    (A_i,B_i) = L_i(x + sum_(j<i) d_j u_j) + c_i,
    u_i = A_i B_i.

Here L_i has two binary rows, c_i is a pair of constants,
d_i is its target direction in input coordinates, and
L_i d_i=0. Indeed if the current affine part is M_i x+c'_i,
take d_i=M_i^(-1) e_target; the additive target increment
can now be kept inside the affine part. The final output is
M(x+sum d_i u_i)+c. This proves the formulas even for dependent
directions and repeated controls at different gates.

Let r be the rank of the 2t rows L_i stacked together. If
n-r>=floor(n/100), F carries the common kernel through as
translations. They commute with C for **every** v, giving (1)
of the dichotomy. Otherwise r>.99n, t>.495n, and 2t-r<=.011n
eventually. In particular a uniform x gives an initial list
of control pairs (L_i x+c_i)_i whose probabilities are bounded
by 2^(2t-r) times those of 2t independent fair bits.

For a pair of trajectories x,y=C(x), let alpha_i be the XOR
of the two products at gate i and put v0=M^(-1)v. Then

    y = x + w(alpha),        w(alpha)=v0+sum_j d_j alpha_j,
    Gamma_i(alpha) = L_i(v0+sum_(j>i) d_j alpha_j).                (2)

Gamma_i is the pair of control differences. This follows by
cancelling the earlier differences and using L_i d_i=0.
For fixed x the equations for u_i above, together with

    alpha_i = A_i B_i + (A_i+Gamma_(i,1))(B_i+Gamma_(i,2)),         (3)

have exactly one solution: the u_i are determined forwards,
then the alpha_i backwards. Equivalently substitution gives
the second trajectory and output difference v. Consequently
H(x,C(x)) is the parity sum over u,alpha of H(x,x+w(alpha))
times the indicators of these equations.

**Projection rule.** A summand imposing s affine equalities
in x and h auxiliary binary variables, weighted by a polynomial
of degree <=l, sums over the auxiliaries to degree <=s-h+l
in x (zero if negative). If their coefficient rank is p,
consistency requires at most s-p affine equalities on x.
Substitute an affine solution with h-p free bits. Only terms
using all free bits survive parity, leaving degree <=l-(h-p)
before multiplication by the consistency indicators. If the
weight depends only on x, the unweighted part is zero or the
indicator of an affine flat of codimension <=s-h. These are
identities about known finite tables, without any requirement
to choose a witness at the reader.

## 3. Partition of the auxiliary sum

The following step separates loss from sparse index families
and loss from states with many prescribed control values.
Write a=ceil(2^(-20)n). Call the affine conditions

    Gamma_i(alpha)=0,       alpha_i=1                              (4)

a conflict. A solution cannot meet any conflict. There is a
partition of all potentially contributing indices into:

* individual indices from a set of size <=2^t (7/8)^a;
* at most 2^(9a) affine subspaces, each of codimension <=9a
  and wholly avoiding every conflict.

To prove it, start on the full index space. On a current
affine subspace discard it if a conflict holds throughout;
ignore impossible conflicts. A remaining conflict specifies
between one and three independent bits in intrinsic coordinates.
Choose greedily a maximal collection whose constraint row
spaces are in direct sum, stopping if a conflicts have been
chosen. In that case the a events are independent for the
uniform index here and each has probability >=1/8. Put the
indices avoiding all conflicts here into the first category.
The stopped subspaces are disjoint, proving its total count.

Otherwise fix all values of the basis rows of the chosen
collection, branching on their <=3a bits. Every previously
possible nontrivial conflict either becomes decided or loses
at least one in codimension: its row space met the fixed span
nontrivially by maximality. After at most three such stages
only decided events remain. This gives the second category
and both of its bounds, including the case of no conflicts.

In one subspace of the second category let c be its codimension.
At most c indices i have Gamma_i=0 **possible** there. Indeed
for any such i, (4) being impossible forces alpha_i=0 on the
zero fiber of Gamma_i. In coordinates based at that fiber
alpha_i is a linear combination of the two Gamma_i entries.
By (2) this gives an affine equation expressing alpha_i by
strictly later coordinates. The equations for different i
are independent by their distinct leading positions. Call
these at most c indices exceptional.

## 4. Sparse indices

Fix one alpha from the first category. For Gamma_i nonzero,
the pair of equations for gate i becomes two affine tests on
x,u. Indeed (3) fixes one nonconstant affine form of A_i,B_i.
Their product restricted to that line is affine. For Gamma_i
zero we have alpha_i=0 and the gate indicator is

    (1+u_i) + A_i B_i.

The first summand imposes one affine equality, the second two.
Expand these choices. With j single-equality choices the whole
term imposes 2t-j tests and sums over t variables u, so before
weighting it is zero or a flat indicator of codimension <=t-j.
The weight H(x,x+w(alpha)) now depends only on x and has
degree <=l.

Retain all terms whose flat has codimension <=D-l. Omit the
other flats, putting all their points into the error set. They
require j<=t-D+l<=4 beta n eventually. Thus the fraction of
points charged is at most

    2^t (7/8)^a  2^(H_2(4 beta)n)  2^(-(D-l))
        <= 2^(-2^(-24)n)                                         (5)

eventually. For example H_2(4 beta)<=4 beta log2(e/(4 beta))
<2^(-28), log2(8/7)>1/8, and t-D+l<=3 beta n+1.
The choice and error set do not depend on H.

## 5. Entire affine subspaces

On one second-category subspace parameterize alpha by t-c
independent bits. For each nonexceptional i the affine image
of Gamma_i avoids zero. There is a choice of two new control
bits p_i,q_i, by an invertible affine change of A_i,B_i,
with product unchanged and with first difference identically
one. Indeed one of the two coordinates or their sum is one
on the image. In the first two cases order the controls
accordingly. In the sum case take p_i=A_i+B_i+1, q_i=B_i;
their product is A_i B_i on bits. Write delta_i for the
second difference. Then

    u_i=p_i q_i,       alpha_i=q_i+(1+p_i)delta_i.

Let Z0 be the pair of affine tests u_i=0, alpha_i=q_i+delta_i.
Let Z1 be u_i=q_i, alpha_i=q_i. The exact gate indicator is

    Z0 + p_i Z0 + p_i Z1.                                         (6)

For each exceptional gate use its direct truth table on
(A_i,B_i,Gamma_(i,1),Gamma_(i,2),u_i,alpha_i), a disjoint
sum of at most 64 conjunctions of six affine tests. There
are b<=c such gates.

Expand (6), and write j for the number of unmultiplied Z0
choices at nonexceptional gates. Each resulting term has
<=3t+3b-j tests. Summing over the t variables u and t-c
parameters of alpha, including the weight H, gives degree

    <= t+3b+c+l-j.

Retain terms with this bound <=D. Any omitted term has
j<=t-D+4c+l<=.0001 n eventually. To bound **the union of
their supports**, fix just the subspace and the positions of
those j gates. At all the other nonexceptional gates,

    p_i=1,          u_i in {0,q_i}.                               (7)

This necessary condition for a contribution at x involves
only x and the forward partial variables u. There is no union
charge over the two alternatives of (7), the values of alpha
or the exceptional truth-table choices.

First use independent uniform initial control pairs in place
of (L_i x+c_i)_i. Process u in forward order, branching on
the allowed bit values at each position. For each prefix the
next pair, including its shift by earlier u and its fixed
invertible affine change, is still uniform given the preceding
initial pairs. At a constrained position the expected number
of extensions is (1/2)(1+2)/2=3/4: if q_i=0 the two options
coincide. At the b+j unrestricted positions allow both bits.
By linearity, the probability of any surviving assignment is
at most the expected number

    2^(b+j) (3/4)^(t-b-j).

This comparison event is a function only of the initial pairs.
Return to the actual x by multiplying by at most 2^(2t-r).
Union over the subspaces and choices of unrestricted positions.
The total fraction charged is at most

    2^(9a + H_2(.0001)n + 2t-r + b+j) (3/4)^(t-b-j)
       <= 2^(-.17 n)                                              (8)

eventually, using worst b<=9a, j<=.0001n, H_2(.0001)<.002,
2t-r<=.011n, t>.495n. Thus (5) plus (8) fits 2^(-zeta n).
The parity sum of all retained terms has the asserted degree.
This proves the structural theorem, including on an affine
leaf where the only possible first difference is the sum
of the two old differences. No simultaneous error bound over
all v was needed.

## 6. Scope

The expansion uses one witness to prove **existence**; no
part of its high-term truncation is asserted independent of
the spelling. For a fixed witness it is finite poly(N,s)
table arithmetic: t=O(n), a constant number of choices per
gate, and O(n) summation bits. This is not a selection rule
for comparison B. The cheap branch of the dichotomy needs
no witness for selection: scan the translation and commutation
tables as in Q24. In the degree branch the true functions
H(x,C_b(x)) are known for any b,H, but their polynomial
parts and the common exceptional set are not specified by
that table algorithm. Nor does (8) count the number of
auxiliary assignments over each exceptional x; it cannot be
transferred to mixed input-output parity labels by a change
of variables without further proof. Those issues remain open.
There is **no** full synthesis theorem above n claimed here.
