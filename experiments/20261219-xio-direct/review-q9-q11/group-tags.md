# Group tags: joint comparison and a two-row variant

20 December 2026. **Keep, scoped constructive reduction.**
[Checkpoint](group-tags-checkpoint.md). [December B](../plan.md),
N=2^n, complete disclosures, nonuniform poly(N) sizes including all
simulation and composition costs. This checks the proposed group
publisher, not an NCT compiler. No exponent decoding is used.
The comparison is of the full publications, not of their values
alone. No assertion of hardness or new premise.

**Main change (Sections 4-5).** It suffices to generate two
short tag rows b and t b, for one short scalar t. A programmed
change affects just one product entry. All other entries can
be generated from [t] and independent known scalars. This uses
one ordinary DDH term and two single-scalar marginal changes
in each direction, **not** per tag or per observation column.
Publishing [Y] instead of Y removes the sacrificial block as
well, if the only use of Y is in the group-valued arithmetic.
For plaintext Y keep that block. Section 6 gives an alternative
with an ordinary-DDH-only comparison but a different error
guarantee. The original small scalar guarantee with just
ordinary DDH is not established by these arguments.

## 1. Scope and accounting

Use the prime-order group convention of [Q62 Section 1](../grid-translation.md).
For clarity p denotes the group order, g its generator, [x]=g^x,
and all products inside brackets are computed modulo p. Public
parameters have bounded polynomial bit length in n. Assume
I,J,d and all matrix counts are poly(N). Fix A of size J by d
and X of size d by I. Compare X to

    X' = X + delta e_i^T,    a=A delta,    |lift(a_j)| <= B.

One may give both X,X', delta, A, i, the group parameters and
all prior context to the comparison. The compiler is given only
its own input. For group comparisons require these data be
fixed independently of the fresh tag experiment or generable
on its supplied parameters without hidden challenge coins.
In particular the bounds are averaged over the prescribed
group setup when the ordinary term is so averaged. For
parameter-dependent advice this means an efficient generator
from the actual setup or a corresponding fixed-family statement,
not arbitrary selection of a good sampled group. The secret
sampler coins S,V,E and intermediate variables are not disclosed.
**S is sampled privately**, not another public matrix. Any use
of them outside the publication needs its own justification.

For ell tag rows sample S uniform d by ell, E iid integer
H-boxes of shape J by ell, and V independently as specified
below. Write a width-W box as W consecutive centered integers;
W even gives [-W/2,W/2). Publish

    K=A S+E,      [V],       Y=X-S V.                            (G1)

All output fields, including K and Y, have fixed formats. For
cell (j,h), multiply [A[j,:] Y[:,h]] by the product of
[V_(b,h)] raised to K_(j,b) over b. The result is exactly

    [(A X)_(j,h) + (E V)_(j,h)].                                (G2)

If tag magnitudes in row b are bounded by L_b, the added
exponent has an integer representative of magnitude at most
H sum_b L_b. For a useful centered bound require this to be
below p/2 and any actual application tolerance. This is
arithmetic in the exponent, **not** closeness of encodings.

Denote the ordinary decision term of Q62 by eta. To isolate
the user's suggested short-marginal input write eps(L) for
the gap between [b] for b uniform on the chosen short interval
of magnitude <=L and [u] for u uniform in F_p, including the
usual setup. The notation denotes a term in an inequality,
not an assertion it is negligible. In particular use the
*actual* sampling law: an input for unsigned powers of two
permits a known centering translation, not arbitrary intervals
or joint distributions without proof. I do not import a
short-exponent theorem or assume a new joint comparison.
Ordinary DDH below always uses independent full field draws.

## 2. Hiding all tag incidences for plaintext Y

Let Z be the first q rows of V (base plus pivot), F the m
sacrificial rows, independent iid W-box entries. In either
of two preparations of Z let all entries have magnitude
at most Lz. Suppose the comparison for [Z] alone costs b_tag
at the required enlarged size. The following reduction
transfers it to the whole publication for a fixed X.

1. Replace S by [-U R | U] for U uniform d by m and R a
   binary m by q matrix of independent fair bits. The TV
   cost is at most

       e_S = q sqrt(p^d / 2^m) / 2.

   Indeed for two independent binary m-columns, on inequality
   their difference has a unit entry, so the probability over
   U of an image collision is p^(-d). The conditional collision
   probability averaged over U is at most p^(-d)+2^(-m).
   Cauchy-Schwarz for TV to uniform and Jensen give the
   single-column bound. At fixed U the images are independent;
   telescope q products before averaging U. This keeps U.
   It does not keep R as an observed auxiliary value. In
   this first change K,Y can still be computed from S and
   the actual known tags exactly.
2. Replace F by F+R Z in the tag argument with K unchanged
   and Y recomputed. Conditional on R,Z each entry shift is
   at most q Lz. The product box translation costs at most

       e_F = m I q Lz / W

   by summation, also after modular reduction. This is a
   change in *all* uses of those rows, not just [F].
3. At this point Y=X-U F for the original fresh F, with no
   Z term. The supplied [Z] suffices to form [F+R Z] by
   group operations. Generate U,R,F,E,K and the remaining
   context without using Z numerically. Apply b_tag once.
   Reversing steps 2 and 1 on the other tag law costs at
   most e_F+e_S again.

Thus transferring between these two tag laws costs at most

    b_tag + 2(e_S+e_F).                                          (G3)

For m>=d ceil(log2 p)+4n^2 this e_S is negligible for q=poly(N).
Programming just the pivot column of S would leave V_base in
Y and not suffice for a joint base-and-pivot challenge. The
translation cost must cover the **programmed** tag amplitudes,
not only the honest ones. The sign of R Z in step 2 is positive.

In a programmed law suppose there is a known-to-the-proof
column w=(w_0,0_m) with w_0^T Z=e_i^T. First return to the
iid S law and the original F distribution as in step 3.
Then use

    S' = S + delta w^T,       E' = E - a w^T.                    (G4)

Conditional on the tag generation including w, S' is uniform,
K'=K and Y'=Y exactly, and the required error translation
costs at most J B ||w||_1/H with the indicated integer lifts.
There is no change to the published tags. Do not apply (G4)
to a matrix still constrained by R. Reversing the entire
programming at X' costs (G3) once more. In particular a
sufficient comparison bound is

    2 b_tag + 4(e_S+e_F) + J B ||w||_1/H,                         (G5)

using a deterministic upper bound on the norm. This is a
one-column change. A fixed sequence of changes telescopes
with their own bounds on the actual intermediate matrices.

## 3. The submitted pivot via ordinary DDH rank changes

Use q=D+1 and independent centered short base and pivot entries
of magnitude <=L for the honest Z. Different short widths can
be used by charging their separate marginal terms. Program
the last row as t^T Z_base + e_i^T for t independent uniform
binary of length D. Then Lz=D L+1 suffices for D>=1, and
w_0=(-t,1) has norm at most D+1. The pivot need not be
drawn with a larger honest width in this proof.

First change the honest Z entries one at a time from short
to full field in the exponent, at cost q I eps(L). For a
uniform full-field base, a comparison between the programmed
augmented matrix and a uniform q by I matrix costs at most

    (D+q) I eta + sqrt(p / 2^D)/2.                              (G6)

Indeed, change the base to a rank-one outer product alpha b^T
of independent uniform full-field vectors, using ordinary
DDH cell by cell. In an individual change use the supplied
two group elements at that row and column, known remaining
factors for all other incident entries and the supplied
product or random element at that cell. Replaced entries
use fresh independent uniform exponents. The programmed
row can always be made by products of the given entries to
the known t powers and multiplication by g at i. No unused
tags need be output as extra fields.

At rank one t^T alpha is within sqrt(p / 2^D)/2 of a fresh
uniform scalar even jointly with alpha,b, by the binary
collision calculation in Section 2 at dimension one. This
comparison does not give t. Now the q by I array is a
rank-one product with an independent extended left factor,
translated at the pivot cell by one. Use the same cellwise
DDH change back to a full independent array. Its translation
does not change the distribution. This proves (G6) in either
direction. To reach the short programmed law convert the
D I base entries back one by one using eps(L), drawing t
and forming the programmed row in the group. In particular

    b_tag <= (D+q) I (eta+eps(L)) + sqrt(p/2^D)/2.              (G7)

D>=ceil(log2 p)+4n^2 suffices for the statistical term.
No claim of a leftover bound after fixing the base to an
arbitrary short matrix is being used. Nor is the DDH input
an arbitrary number of short challenges with joint openings.
This gives a direct check of the proposed proof after naming
precisely its residual scalar term.

## 4. Simpler alternative: honest rank one, one changed cell

There is no requirement that the honest exponent matrix be
iid for the specified group arithmetic. Keep (G1), but take
q=2 and generate

    b_1,...,b_I, t independent with the same short law,
    Z = [ b^T ; t b^T ],      Z^+ = [ b^T ; t b^T + e_i^T ].

The honest rule needs no index i. The sole difference in the
programmed law is one entry. Use w_0=(-t,1). The deterministic
bounds are Lz=L^2+1 for L>=1 and ||w||_1<=L+1. A direct
comparison is

    b_tag <= 4 eps(L) + 2 eta.                                    (G8)

For either fixed c=0,1, generate the array translated by c
at that entry. First change t from short to uniform using
only [t] and the known b's, then b_i from short to uniform
using only [b_i] and a freshly sampled, known full t. At
the next change use the three ordinary group elements
[t],[b_i],[z] of DDH. Take [z+c] for the target pivot,
and for each h!=i sample b_h short as usual and set

    [Z_(1,h)] = [b_h],       [Z_(2,h)] = [t]^(b_h).

There is no product of two unknown exponents elsewhere.
The independent-uniform third element removes c from this
entire joint law. Reverse these three changes at c=1.
This proves (G8) with constant comparison multiplicity,
even with a polynomial number of columns. In particular
the extra field [t] need not be released, and the proof
does not hardwire a fresh t when the input supplies it in
the exponent only. If starting instead from a separately
admissible joint product comparison with both factors short
and an independent uniform third exponent, twice that gap
would suffice directly; no such extra premise is used here.

For plaintext Y use (G5) with q=2. Independent sacrificial
rows are still used by that proof. The price is
J(m+2)+d I field elements and (m+2) I group encodings,
besides the prescribed public fields. The honest error is
at most H(L+L^2+m W) everywhere. The width H must now
absorb the **short scalar t**, not just a bit. This is
a tradeoff for eliminating D base rows and the repeated
group comparisons.

## 5. Exponent-valued Y removes all sacrificial rows

If the only use of Y is (G2), publish instead

    K=A S+E,     [Z],     [Y]=[X-S Z],       S of size d by 2.

There are **no sacrificial rows**. Given [Z] alone, generate
the rest exactly by group operations with the known X,S.
At a cell take the product of the [Y_(a,h)] raised to
A_(j,a) and of the two [Z_(b,h)] raised to K_(j,b).
This is again (G2). The same coupling (G4) actually keeps Y
equal before its encoding. The two-row comparison and error
bounds are now

    gap <= 8 eps(L) + 4 eta + J B (L+1)/H,
    |lift(error)| <= H (L+L^2)                                    (G9)

when the latter is below p/2. For the iid-base version one
may likewise drop m and replace (G5) by 2 b_tag plus the
translation charge. This variant does not give plaintext Y
or permit downstream uses requiring its numeric entries.

**A quantitative choice.** To display scale separation, let
P bound ceil(log2 p) publicly, m=d P + 4n^2, take a dyadic
short width L>=2 and use magnitudes <=L. With B_*>=max(1,B)
an integer one may choose the next powers of two above

    H >= 2^(2n^2) J B_* (L+1),
    W >= 2^(2n^2) m I 2(L^2+1).

The W inequality is only for the plaintext version. The
translation terms are then negligible in N. To have scalar
accuracy additionally impose the relevant error bound above
at the **same** p. For example L=2^(n^2), B_*<=2^(n^2),
log2 p>=20 n^2 with log2 p=poly(n), and I,J,d=poly(N)
give H<=2^(4n^2+O(n)), W<=2^(4n^2+O(n)); both honest errors
are <=2^(8n^2+O(n)). These numerical inequalities do not
supply any comparison premise at those parameters. There
is no requirement on accuracy during the uniform hybrids.
All powers and magnitudes in these estimates concern integer
representatives, not encodings of orders or group elements.

With [Y] the format has 2 J field entries and (d+2) I group
encodings in addition to A; if A is also printed, charge
J d field entries. All fields are fixed width. Group
operations and comparison simulations take bounded poly(N)
work. Full field draws can use reduction of ceil(log2 p)+2n^2
fair bits modulo p; all finite rounding errors sum to at most
poly(N) 2^(-2n^2). Any repeated use of the **same** setup
is included via its actual visible fields. Independently
rerandomized entire publications use an additive telescope.
This accounting is not a five-state cost bound for general
group operations. A separate sufficiently shallow literal
realization and an appropriate useful sign would be needed
for the scalar compiler.

### Plaintext residual with noiseless extra tags

There are two intermediate designs when Y must be plaintext.
Both change the sacrificial distribution of (G1), explicitly:

* With all tags still short, take E_sac=0 deterministically,
  retaining the wide but short W-boxes on the last m tag rows.
  Their K block is A U. This is valid throughout Section 2:
  U is kept in the leftover estimate, and (G4) never translates
  their errors. Thus (G5) still applies, but the two-row honest
  error bound is now just H(L+L^2), even with plaintext Y.
  The width W only pays the tag reindexing distance.
* If full field tags are permitted on the noiseless block, take
  m=d, U=I_d fixed, F uniform in the whole field entrywise,
  and S=[S0 | I_d] with S0 uniform d by q. The lower K block
  is just A, already public. The output is K0=A S0+E0,
  [Z], [F], and plaintext Y=X-S0 Z-F. **Exactly equivalently**
  choose Y independently uniform, and form

      [F]=[X-Y-S0 Z]

  by group operations on [Z]. In particular the entire
  numerical Y is now present when embedding the tag comparison.
  Both e_S and e_F are zero. Apply (G4) only to S0,E0.
  This gives (G9) unchanged with plaintext Y, 2J+d I field
  elements and (2+d)I group encodings besides A. Evaluation
  uses A Y in plaintext and both A [F] and K0 [Z] in the
  group (matrix notation for products of powers). No large
  sacrificial coefficient multiplies a nonzero error.

The second design is precisely a uniform additive splitting
of the Section 5 residual between a plaintext and a group
share. It is not a claim that one can also expose X-S0 Z in
plaintext. If a downstream operation requires every individual
tag to be small, use the first design or the original proof.

## 6. What the ordinary rank comparison alone supplies

The following alternative has **no short-marginal term**.
It controls algebraic rank of the exponent error instead of
the size of its entries. For arbitrary A,X choose independent
uniform s in F_p^d, b in F_p^I. Publish just

    [Y]=[X-s b^T]                                                 (G10)

and optionally [b]. Group evaluation using the public A gives

    [A Y]=[A X-(A s)b^T].

The exponent error has rank at most one on every tape, globally
across the entire table. This is a different correctness
specification, not a way of obtaining small scalar errors.
It costs d I group elements, plus I if [b] is included.

For **any** two inputs X and X+delta v^T with the indicated
rank-one change given to the comparison, the joint gap is
at most 2 eta plus rounding. This includes v=e_i. To see it
let c be zero or one and embed a DDH triple [t],[z],[q].
Sample s0,b0 independently uniformly, and in the proof write

    s=s0+t delta,        b=b0+z v.

Generate [b] if needed and the group representation of

    X - s0 b0^T - z s0 v^T - t delta b0^T + (c-q) delta v^T.

Each coefficient of z,t,q is known to the reduction. At q=t z
the displayed exponent is X+c delta v^T-s b^T, with s,b
independent uniform even for zero delta or v. At uniform
independent q the law is identical for either c. This is a
forward joint simulation with a single triple per endpoint;
it does not require the test to omit the input matrices or
to use a particular subset of cells. No factor d I appears
in the gap. A known sum of rank-one changes can be handled
by a telescope.

More generally if all input changes have their left direction
in a **specified** subspace U of F_p^d one may take s,s0
uniform in U instead. Their translations remain uniform.
Any prescribed left projection annihilating A U has no error
in its corresponding group outputs. This is an exact
restricted statement only; neither a suitable subspace nor
a projection covering unrestricted readings is inferred.

For contrast, a **known** small-action basis permits small
scalar errors even unconditionally. Suppose delta=P w in the
comparison, with public d by h matrix P and supplied short
w; suppose A P has entry lifts bounded by B0. Sample T as
an h by I array of independent W-box entries and publish
Y=X-P T in plaintext. A change at column i couples by
T'=T+w e_i^T with TV <=||w||_1/W and identical Y on the
common mass. The honest error in A Y has magnitude bounded
by h B0 W. This costs d I field entries besides public data,
with no tag or assumption. The algorithm requires P as extra
structure; it does not produce such a basis for general A.

**Verdict.** For the proposed plaintext syntax the
sacrificial-vector reindexing and subsequent S shift are
valid in the order of Sections 2-3. The two-row alternative
gives (G8) and the shorter (G9) when [Y] suffices. The only
nonordinary group term there is the precise scalar marginal
specified in Section 1. Its use must be authorized at the
actual parameters before inferring a negligible bound; no
implication from the ordinary term is claimed. (G10) does
give an ordinary-only rank guarantee, but no scalar bound.
For any downstream use, a suitable reading guarantee and
the full physical cost remain separate proof obligations.
