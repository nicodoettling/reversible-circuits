# Q174. Fold a certified zero through all the occupied channels

21 December 2026 on 146675c with the direct drafts.
[Q170](biased-tangent.md), [Q171](mixed-tangent.md),
[Q172](log-projection.md), [Q173](radial-merge.md),
[slot paths](discovery-resume/path-slots.md), [contract](plan.md).
**New unconditional fixed-width motion and exact cost test.**
There is no reserve requirement. The auxiliary direction may
be *wider* than the whole permanent storage. The price of
all switches must still be paid; there is no all-input
bound on that price in this note.

## 1. The setting and the actual trial

Use the positive-price round of Q170 Section 2 for the
December B problem, N=2^n and any fixed polynomial bound on
the positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost gate first). Use blank slots and the chronological
order or any Q171 admissible grouping, with T sites in the
chosen layout and each local alphabet polynomial in N,s.
Obtain all plans from the public endpoint P, never from a
spelling. A is the stored amplitude on letters, M=||A||^2
in counting measure. First try the direct exit on |z(w)|,
where z(w) is the signed price divided by its positive mass
as in Q170. We use **one** genuine history w* with Q_w*=P
only in the proof. The plan must work at every such word.

Write A as a product of matrices A_t(w_t), of permanent
width D at each interior bond after padding by zeros.
Take a second product E=product_t E_t(w_t) on the same
sites, of any polynomial temporary widths m_t>=1, subject
only to

    E(w)=0 whenever Q_w=P.                                     (174.1)

A certificate from history rewrite is sufficient. Examples
available on **every** failed exit are

    E(w) = -r A(w) [Q_w(x)!=P(x)]
    E(w) = -r A(w) (1-z(w))

for any r>0 and fixed record x. The price of the first
uncompressed change at r=1 improves by at least 3 mu/4
in relative mass for a suitable x as in Q169. The second
uncompressed mass is below theta^2 M on an exit miss.
Arbitrary other certified products are allowed, including
a sum represented by parallel blocks. No condition on
the separate paths or individual matrix entries at w*
is needed.

For each interior t independently choose a complex D by m_t
matrix S_t, with law invariant under multiplication on the
right by any fixed unitary, and E[S_t* S_t]=I. Here * denotes
conjugate transpose and E[.] expectation, distinct from the
auxiliary product E. Use the specified bounded choices in
Section 3. Put S_0=S_T=[1]. Return the product

    Y_t = A_t + S_(t-1) E_t S_t*,          Y=product_t Y_t.    (174.2)

Each Y_t has the same dimensions as A_t. In particular
there is no direct sum in the permanent search space, even
if A already has rank D at every proper cut. The same
S_t is used at its two incident sites. Each E_t may carry
its own deterministic scaling, provided the resulting
product has the required normalization. This freedom matters
for the price.

## 2. Unbiasedness and protection of a genuine word

For every word and every f>0 we have

    E[Y(w)] = A(w)+E(w),
    E log max(f,|Y(w*)|) >= log max(f,|A(w*)|).                (174.3)

The first identity is *not* asserted for the two-phase
tail merge. Here it follows by expanding the choices of
sites. At any boundary between head and auxiliary sites
there is just one S or S* at that bond, so the term has
zero mean by circular symmetry. The all-auxiliary term
integrates to the original E by the Gram expectation,
and the all-head term is A.

**Proof of the log identity.** Fix the genuine word. At
each auxiliary cut t use an orthogonal splitting into the
row span of the prefix E_1 ... E_t (dimension zero or one)
and its orthogonal complement. Call the former reachable.
In row-vector convention a reachable vector times E_(t+1)
is reachable at the following cut. Also E_1 lands in the
first reachable space, and the final reachable space is
annihilated by E_T by (174.1). These statements hold even
if an earlier prefix is exactly zero. The splitting is
only used for a fixed entry in the proof. Neither the
true word nor its state trajectories are computed by
the algorithm.

At cut t define the two integer weights

    reachable: t,             complement: t-T.

Let U_t(z) multiply the two spaces by the corresponding
powers of z, |z|=1, and put U_0=U_T=1. Choose coordinates
adapted to the splitting. Replace S_t by S_t U_t(z)*.
The law is unchanged for each z. In a single auxiliary
term of (174.2), the middle matrix is now

    U_(t-1)(z)* E_t U_t(z).

Every nonzero entry has **strictly positive** exponent.
At the first site only a reachable arrival is possible;
at the last site only departure from the complement
can contribute. At interior sites the two same-kind
transitions have exponent 1, complement to reachable
has exponent T+1, and the sole backwards transition
is zero. Hence the new scalar Y(w*) is a polynomial
in z with constant coefficient precisely A(w*).
For T=1 use E_1(w*)=0 directly.

Average its clipped log first over z, using the ordinary
unbiased circle mean of Q170, and then over the S_t.
Invariance proves (174.3). No pointwise estimate on
the loss at a selected phase is required. The argument
still works with the contribution of any one proper
prefix as small as desired. In particular, uniqueness of
a nonzero suffix coordinate in a compressed slot is
unnecessary. The correlated rotation at all bonds is
the reason this conclusion holds; folding the first
bond and then assuming the remaining auxiliary product
is still zero would not be justified.

## 3. A bounded ensemble and a full price calculation

One simple choice for any m=m_t is D independent rows,
each of length sqrt(m/D), uniformly directed on the
complex m-sphere. For m<=D an alternative is a uniform
frame with m orthonormal columns in D dimensions. In
both cases the law is left invariant at least under
independent row phases and row permutations, and right
invariant under all unitaries. For implementation of the
frame, consecutive uniform unit vectors in successive
orthogonal complements give a left-invariant frame.
Equivalently take a full uniform unitary and keep the
first m columns. Right invariance follows since a
left-invariant probability on the unitary group is
also right-invariant: for independent left-invariant
U,V, integrate any continuous function of U^* V in
either order to see that V has the law of U^*, and
take identically distributed copies. The sphere and
successive-complement constructions are given explicitly
in Q172 Section 5. All these choices have bounded norms.

For each bond consider briefly the two separate banks
of respective sizes D,m. The junction of the two
adjacent sites of (174.2) is

    J = [ I_D   S  ]
        [ S*   S*S ].

Use the block diagonal site matrices of A,E between
junctions and the concatenated boundary row and column.
For T=1 simply use A_1+E_1. This is only a way to compute
the price. Let v_d=vec(I_d) denote the sum of the
matching basis pairs. Double each site on a common letter,
one copy conjugated, summing over that letter. Between
sites use E[J tensor conjugate(J)] as follows:

* On the mixed sectors HD,DH (one copy on each bank,
  in either order) use the identity. Here H designates
  the head and the other bank the auxiliary product.
* On the equal-bank sectors, in the order head-head,
  auxiliary-auxiliary, insert

      [ I                     v_D v_m* / D      ]
      [ v_m v_D* / D          a I + b v_m v_m*  ].             (174.4)

  For the frame take a=1,b=0. For the independent rows take

      a=1-1/(D(m+1)),         b=m/(D(m+1)).

There are no other transitions. Indeed the scalar
phase of S kills the unmatched terms, including
S tensor conjugate(S*). For a single S against its
conjugate the paired entries give 1/D on equal row
and equal column indices, zero otherwise. The mixed
identity uses E[S*S]=I. For the last block of independent
rows the distinct-row terms give (D-1)/D times the
identity. A single uniform unit ray u in dimension m
has fourth moment

    E[(u u*) tensor conjugate(u u*)]
        = (I+v_m v_m*)/(m(m+1)),

by the simplex calculation of Q172 and independent
phases (also valid at m=1). Multiply by D(m/D)^2 and
add. This proves (174.4), with no separate randomness
for the two sites at a bond.

The contraction gives the exact expected mass Hprice.
The mixed sectors in particular retain the cross term
2 Re <A,E> in ||A+E||^2. The excess over this square
is nonnegative by unbiasedness. The price and all
entries of the doubled map are rational for rational
complex sites. At one interior bond with m<=D, for
A=L R and E=U V the frame formula is exactly

    E ||Y||^2 = ||A+E||^2
       + (||L||^2 ||V||^2 + ||U||^2 ||R||^2)/D.               (174.5)

All matrix norms in this display are Frobenius norms.
No extra tail normalization or log multiplier occurs.
In particular, at one bond the rule allows D=m=1
when (174.1) holds. Unlike Q173 it may not be applied
on the strength of small tail norm alone.

## 4. A sufficient bound from actual auxiliary widths

Suppose m_t<=D throughout, take the frame choice and use
nonzero A,E. Use the prefix gauge of Q172 Section 7 for
each product separately, then further scale the auxiliary
prefixes at cut t by a positive rational c_t. The compensating
inverse acts on the adjacent factor, so E is unchanged.
Use orthogonal prefix columns of norms in [1,1+eps]
before the extra scaling, eps>0 rational. Zero redundant
channels can be dropped, using the resulting actual widths
m_t; pad only the head to D. With w_t=(1+eps)^2 put

    b_t=w_t max( m_t c_t^2 /D, 1/c_t^2 ),
    K0=product_t(1+b_t).

Then a bound for the full, simultaneous price of this choice
of factors is

    Hprice <= ||A+E||^2 + (K0-1)(||A||^2+||E||^2).            (174.6)

Indeed the mixed sector propagates the unchanged cross
term. In the equal sectors, start with both scalar diagonal
Grams equal to one. Compare to the original prefix Grams
separately. Just before a compression suppose both Grams
are bounded above by the respective original ones times
a factor K. At the junction the head receives the trace
of the auxiliary Gram times I_D/D, at most
K w_t m_t c_t^2 I_D/D. The auxiliary receives the trace
of the head Gram times I_m/D, at most K w_t I_m. Its
original Gram dominates c_t^2 I_m. The original head
Gram dominates identity on its active coordinates; in
a padded space restrict to those coordinates **before**
the next site, whose padded rows vanish. Thus the
induction continues with K(1+b_t), since applying any
unchanged site to its Gram is a positive linear map.
The terminal two scalar bounds give (174.6).

For instance take eps<=1/8 and choose c_t^2 between
sqrt(D/m_t)/2 and 2 sqrt(D/m_t), by dyadic fourth-power
comparison. This gives b_t<=3 sqrt(m_t/D).
If the uncompressed change costs <=(1-gamma)M with
0<gamma<=1/4, and ||E||^2<=C M, then

    sum_t 3 sqrt(m_t/D) <= gamma/(4(1+C))                     (174.7)

suffices for a half-gain step by exp(x)-1<=2x at
0<=x<=1. Use (174.4) itself if the coarse width
estimate is unfavorable. In particular (174.7)
can admit repeated steps of smaller auxiliary width
with no reserve in the current head. This sufficient
condition is not asserted to improve the general
small-excess allowance of tail merge Section 1. The
purpose of (174.4) is to cover motions without an
excess-dimension hypothesis at all.

## 5. Scope, finite precision and the remaining task

Precompute (174.4) by rational arithmetic **before** drawing
the S_t. A priced trial with Hprice<=(1-gamma)M satisfies
the Q170 log and mass requirements. The factors in (174.2)
are polynomially many bounded elementary factors of Q172
Section 5; scalar square roots can use dyadic bisection,
and a polynomial-bit gauge is charged to the same cap.
One can bound the norm of the selected matrix at a site
by ||A_t||+sqrt(max(1,m_(t-1)) max(1,m_t)) ||E_t||
using the operator norms and taking the end dimensions
one. Site errors are bounded by expanding the two incident
matrix perturbations. Equivalently realize (174.2) with
two direct-sum projections at its ends and a single
block diagonal site in the temporary computation.
Use the factor-list tolerance, reset and overflow
calculation in Q172 Section 5 with these larger temporary
sizes. Store the D by D output of each rounded interior
site, not the two banks. The ideal proof suffices up to
the stated uniform coupling error; the rounded frames
need not retain exact rotational invariance.

There is no need to observe which words have a zero
prefix in order to draw a matrix. The unconditional
procedure always runs in bounded polynomial time up
to the explicit search stops. The open part remains
the required **price**, not the existence of the
matrices. In particular applying the full missed-record
automaton directly to A can give m_t=N D; applying
the price circuit can cost even more. The exact
contraction includes switches to and from all those
coordinates. No sufficiently small cost at every
positive round has yet been established. The original
same-wire output, fixed power saving and complete-word
contract remain unchanged.

## 6. Checks

Python 3.14.4, standard library, deterministic inputs
from the repository root at 146675c with the drafts:

    python3 -B experiments/20261219-xio-direct/check_zero_fold.py

[Record](zero-fold-results.json): 78,400 pairs of finite
row choices for two adjacent interior bonds, 73,462 with
nonreal output. For D=1 the auxiliary widths are 1 or 4.
The two equal-sector coefficients in (174.4) are then
both m/(m+1). The enumerated choices use the finite
fourth-moment formula of Q172 with uniform common phases
of order four and lengths sqrt(m). These are **not**
substitutes for the rotation-invariant sampler for the
log proof. An additional 203 local transition exponents
cover lengths 2 through 7 including prefixes that
become zero before the end. Neither check estimates
the chance of finding a cheap enough plan.
