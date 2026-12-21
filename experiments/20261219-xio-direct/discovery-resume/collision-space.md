# Remove all ballot translations; one set of rare mask insertions remains

21 December 2026 on 146675c with direct drafts.
[Checkpoint](collision-space-checkpoint.md), [Q234](../linear-deletion.md),
[Q235](../scale-split.md), [prices](../selector-keys.md).
**Unconditional forward reduction on Local and Link.** Exact
whole-publication equality at the intermediate step. The final
mask insertion is open. No experiment, additional assumption,
inference of unavailable data or assertion about a decision input.

Use the [B contract](../plan.md) for positive n-wire NOT, CNOT
and Toffoli with distinct wires, rightmost acts first, every
fixed polynomial source bound. N=2^n, bounded poly(N) generation,
same wires and exact on all tapes, one length Theta(N^(1-eps))
with constant eps>0, complete-word comparison given both equivalent
spellings even of unequal lengths for nonuniform poly(N) tests and
poly(N) fresh calls with negligible-in-N gap. The following is
for one intermediate comparison, not the outer compiler.

## 1. Common layout

Use exactly Q235 Section 1 with l=T^2, k=T^12, p=k+l Rbase,
delta=T^(-6), W>=T^1024, M=m W^2. Use either Local or Link.
Write w_i for the supplied coefficient record, L for its lookup,
and

    Y_i = L w_i + N_i,       N_i=e_i B_i+eta_i+zeta_i.

For a fixed address the noise indicators of different slots are
independent and

    Pr[N_i=1] <= nu=(Rbase+2) delta.

Indeed any one of the Rbase left coins or either additive coin
has to fire. No independence over addresses is used. Work over
the binary field. For bookkeeping at (tile t, column y), let
q=p or p+k and use the panel row D0=P_t[x,:] or
D0=(P_t[x,:],G[t,x,y,:]). Then Lw_i=D0 w_i[t,y], repeating
the same s_i in the final k positions in Link. Use the zero
record at the specified deletion. Private fresh linear masks
below can use independent q-bit vectors at **each** (t,y),
even in Link. A translated mask still has precisely this law.

Choose a fixed r>=1 and 2r+1 directions as in Q232, on the
T by T grid of slot labels. At slope a=0,...,2r use lines
b+a c=constant on integer labels (c,b). Each line has size
at most T, there are O_r(T) lines, and two different slots
meet in at most one direction. For the lines through j write
B_a=B_a(j). The common controls U_B=sum_(k in B) Y_k cost
O_r(T) full group tables. Use Q234's votes

    V_ja = U_(B_a) + L sum_(k in B_a, k!=j) w_k
          = Y_j + sum_(k in B_a, k!=j) N_k                  (C1)

where the second equality is on Real. Moving the whole i-th
record makes **no** change at i, and at most one change at
any other j. The affected j form a set J_i of size at most
(2r+1)(T-1). Write a(j) for the unique change position there.
The increment in that vote is the same table Lw_i throughout.
Off-center sets B_a minus j are disjoint at each j.

For a 2r+1 bit vector V define F(V) to be its majority and
H_a(V) the exact tie indicator on the other 2r bits. Then

    F(V+d e_a) = F(V)+d H_a(V),       H_a(V+d e_a)=H_a(V).    (C2)

This holds for both d, pointwise. It does not use (C1)'s
noise promise. On three votes H_a=V_b+V_c. On five votes
H_a=e_2+e_3 on the other four votes (elementary symmetric
polynomials): at weight 0,1,2,3,4 the values are 0,0,1,0,0.
F=e_3+e_4 on five votes. Thus the cubic improvement for the
tie multiplier uses a **quartic** total lift. In general
F has multilinear degree <=2r and H_a degree <=2r-1.
The full monomial coefficient of F is the XOR of its values
on the cube, zero since exactly 2^(2r) are one; take a
Boolean difference for H_a.

## 2. A whole-view midpoint with no estimates or rank hypotheses

Real draws independent fair masks R_ja[t,y] as above. Write
L0 R_ja for their panel lookups. Its row j reads

    Z_j = F(V_j) + sum_a H_a(V_j) L0 R_ja.                    (C3)

Delete uses the zero replacement to make the votes. At j not
in J_i, use the same rule (including at i). At j in J_i keep
**only** the mask a(j) in (C3). No one prints the votes, mask
coefficients, mask choices, omitted index or an activation bit.
The Delete algorithm may know i as in Q235 Section 2; if not,
use the first zero record and the Q235 negligible exception
for unintended zeros (here <=l 2^(-p) using one column).

Use one fixed publication map. Expand each (C3) completely in
the 2r+1 formal bucket bits of the slot and the q formal panel
bits, with a binary coefficient at every (t,y) for every
monomial through degree 2r in the panel. Keep all the padded
positions. Repeated variables can be reduced as Boolean bits.
There is a useful further normalization: for each (j,t,y)
let A be the public evaluation matrix of these monomials on
the W actual rows x. Project the **supplied expanded record**
along ker A to the first independent columns by subtracting
the fixed column relations. This is just a change of spelling
of an already computed expression. It uses no target fit or
unknown terms. Publish only the resulting coefficients, the
common dictionary and U controls in the fixed layout. Two
equal (C3) tables give identical fields, even if they agree
only at the actual addresses. In particular later common
postprocessing, including genuine answer-based verification
and fixed padding, sees no difference. For (C2) alone one
could also use just the formal expansion.

Now define a **middle** call using all the honest votes but
precisely the mask choices of Delete. This is not a request
to the missing issuer. For every fixed genuine tape couple
this middle to Delete by replacing its independent mask at
(j,a(j)) by

    R'_j,a(j)[t,y] = R_j,a(j)[t,y] + w_i[t,y]               (C4)

there, retaining all other common masks. This is a fixed
translation of the joint coin space given the entire input.
It preserves the product law even when the Link header
repeats and even over every affected j. In (C2), put
d=Lw_i. Equation (C4) cancels the change of F literally
and the multiplier is fixed. Other rows, including the
designated row, are identical. Therefore **the complete
middle and Delete publications have the identical conditional
law**, not just the same signs at individual addresses. In
this proof the issuer with a missing record never uses (C4).
All off-law inputs have bounded computations too.

## 3. Quantitative remaining operation

It suffices to compare on **the very same honest input** (C3)
versus (C3) with the following independent masks absent:

    j in J_i,    a != a(j).                                 (C5)

This changes no record, dictionary, requested answer, vote,
center or other mask. The comparison includes all the original
Q235 test data; the fresh masks are not given to the test.
It is a single comparison on the jointly reduced coefficients.
For example a Boolean gap <=1/(4096 C), C=2^100, for this
operation would suffice with room in Q235. No replacement
by an independent change per address is being made.

On the honest inputs each vote error at fixed j and address
has probability at most (T-1) nu, independently over the
directions by the disjoint sets in (C1). For F to be wrong
or **any** mask at j to be active requires at least r wrong
votes. Set

    b_r = binom(2r+1,r) ((T-1) nu)^r.

For the Real program the chance of more than M/(4T) errors
at j is at most 4T b_r by Markov, eventually below 1/(4096 C).
For the **entire** comparison (C5), the expected number of
addresses where even one suppressed term could be active,
counting an address once across all outputs, is at most

    M (2r+1)(T-1) b_r.                                      (C6)

The union need only be over J_i. Since Rbase=poly(n), for
r=32 the fraction in (C6) is at most poly(n) T^(-159).
The one changed vote can be anywhere, including in an empty
off-center line in a boundary case; (C1)-(C6) use only upper
bounds. At r=1 the elementary quadratic version already fits
Global too, using just its repeated K-vector and a single
mask vector per (j,a), not separate coefficients per (t,y).
For that version normalize on the whole M-address evaluation
matrix. The larger degrees here are claimed for Local and Link.

The offset statement is exact even **at** a collision. In
particular (C6) is about insertion of independent masks, not
an error in coupling the original missing record. It is not
a bound on whole-view gap: M times that fraction need not
be small. If the suppressed multipliers vanish identically
then all three laws do agree; utility alone does not give
that condition.

## 4. Alternative one-direction insertion for the quadratic fan

For r=1 there is a second normalization with only **one
bucket multiplier** added across the whole array. Let C0
be the binary label-row span of the differences of two
incident buckets at an output, over all outputs. For c in
this span the available record produces

    S(c)=sum_k c_k (Y_k+Lw_k).

Its full-table part is a fixed sum of U controls. Use the
quadratic F in (C3), but replace its mask sum by

    sum_(c in basis C0) S(c) L0 R_jc.                         (C7)

At deletion i use C_i={c in C0:c_i=0}. Every S(c) used by
Delete then stays identical. At j in J_i the slope derivative
is exactly S(1_(B_b)+1_(B_c)), with b,c the other two slopes.
Both lines avoid i. Thus all required translations belong to
the **common** mask image. For each j, translate the masks
of those basis elements in this derivative expression by
w_i. This gives the same joint proof as (C4).

Choose a basis of C_i extended by one vector c* with c*_i=1
when necessary. The uniform mask sum has the same law for
every basis, by invertible linear recombination, and the
published layout uses the fixed bucket variables, **not**
the varying basis. Hence the only remaining insertion is

    ( S(c*) L0 R_j : all j ),                                (C8)

over independent fresh masks on the common C_i law. One may
choose c* to be a single generating difference, of weight
<=2(T-1), so (C8) acts on a simultaneous expected fraction
<=2(T-1) nu. The entire (C7) noise vanishes unless some N_k
fires, of probability <=l nu at an address, still enough
for utility. If C_i=C0 the insertion is empty. This version
uses the one quadratic bucket product in F and at most one
bucket variable in each mask term. In particular there is
no table of all O(T^2) bucket pairs in the compiled formula.

## 5. Price

For the full fan expand first by the O_r(1) formal bucket
patterns. For each pattern do the parity of the panel
monomials with the supplied (t,y) coefficient bits **before**
multiplying by the selected bucket product. A fixed monomial
uses at most 2r panel entries. P entries and the coefficients
need at most mW=M/W axis alternatives each with row actions;
G entries are fixed global controls. The number of panel
monomials is <=(q+1)^(2r). The fixed bucket choices use one
scan over each slope's O_r(T) entries, with the membership
bits for the row. The total including copies is

    poly(n) O_r((q+1)^(2r) M/W + M/T) global options,
    poly(n) O_r(T) group occurrences.

For r=32, q+1<=T^13 eventually, hence 13*64=832<1023
and W>=T^1024. The number of bucket patterns and binary
product layers is a constant independent of n. Long parities
use the parent parity construction. The alternative (C7)
needs O(T) additional patterns with a single U, and at most
degree two in the panel. In Global at r=1 the corresponding
global term is O(T(K+1)^2) even with (C7), still below M/T.
No group control has a separate copy for each panel monomial.
The Q235 caps and hence Q228's scalar exponent
2^(h-floor(b/65536)+o(n)) are preserved, including clear
and correction prices. Private evaluation, expansion and
column elimination are bounded poly(N). The older upward
transfers are dependencies, not certified here.

**First gap.** Prove the whole change (C5) or (C8), or give
a different joint normalization. More explicitly for (C8)
the common mask span already includes arbitrary multiples
by panel linears of every unaffected bucket difference. It
has not been shown to absorb the extra random multiple of
one remaining difference. For (C5) the suppressed masks
are confined to a much smaller union, but none of those
positions are assumed publicly marked. No inference of
records or noise from answers is part of the procedure.
