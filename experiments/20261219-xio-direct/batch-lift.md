# Q207. Fitting whole batches of fresh tests by their actual decrease

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q206](corrected-tests.md), [quadrature](word-quadrature.md),
[opposite pencil](discovery-resume/opposite-pencil.md).
**Constructive search and sufficient second-moment bound.**
No assumption. The moment bound is not established in general.

## 1. A direct target

Use Q206's opposite pairs, parameters, source alphabet and counting
inner product. Thus N=2^n, h>=1 is the public fixed polynomial source
bound; we use h chronological distinct-wire n-wire NOT/CNOT/Toffoli
letters including an internal blank, reversing for rightmost-first
printing. Use each possible heading wire. Write S for (206.1),
tau=2^(-ceil(15n/32)), and k>=1 for a fixed integer. Fix a round,
with B the current raw tests, I=I_(2k)(B), R=Id-P_I, Y=R1 nonzero.
Let D be multiplication by S^k, lambda=tau^k. Use the actual map

    T g = R (1-D) g.                                            (207.1)

For every raw g, (1-D)g is available among the new zero functions
when we store g. For every b in span B, T b=0. When adding a list C
the relative drop of the old energy is at least

    <Y,v>^2 / (||Y||^2 ||v||^2)                                  (207.2)

for **any** nonzero v in the span of T C. This uses orthogonality
to the whole I, not an estimate on how far g lies from I. In
particular, no claim that D preserves I is needed. It is also
valid to give each channel its own T_j=R M_j where M_j is any
multiplication available in (206.3) or their linear combination.

Try the literal exit (206.6) on Y itself at every round. Otherwise

    <Y,TY> > (1-lambda) ||Y||^2,     ||TY|| < (1+lambda) ||Y||.   (207.3)

Indeed ||D Y|| < lambda ||Y|| and RY=Y. The problem is not finding
a useful *temporary* direction. It is turning this or a different
direction into a decrease by storing only a bounded number of
fixed-cap tests, without storing Y or its products.

## 2. A batch calculation

Let z be a string of h letters with a nonnegative rational weight
law p of polynomial-width matrix product form. Allow blocks and
different alphabets at different sites, of size poly(N); the letters
of z need not be gates. Use channels g_j(z,w) computed by simultaneous
matrix products reading (z_i,w_i), where w is a path of gates. For
**every fixed z** require that g_j(z,.) has a known representation
under the fresh caps on width and precision. The joint representation
may be larger. Use polynomially many channels and polynomially many
temporary rational functions f_aj(z), also matrix products. Set

    X_a(z) = sum_j f_aj(z) T_j g_j(z,.),
    X(z) = sum_a u_a X_a(z),    mu = E X(z),
    d = E ||X(z)||^2.

All expectations are over z; these vectors are still functions of
the **same** path w. Fix a polynomial batch limit L>=1. For rational
0<delta<1, solve for u with strictly positive quadratic surplus

    <Y,mu>^2 - delta ||Y||^2 ( ||mu||^2 + (d-||mu||^2)/L )
              + Var(<Y,X>)/L  > 0.                              (207.4)

This is one rational signed Gram test. On a hit, one can
deterministically add at most L times the number of channels
in raw tests, dropping the energy by a fraction **greater than
delta**. In particular very inaccurate representatives are
allowed when their errors cancel in the mean.

Proof. Draw L independent auxiliary strings and put V equal to
the average of their X vectors. The left side of (207.4) is

    E [ <Y,V>^2 - delta ||Y||^2 ||V||^2 ].                        (207.5)

A positive direction of the quadratic form can be found by
symmetric elimination, as in Q206, using strict positivity.
Fix the strings, one letter at a time, keeping the conditional
expectation positive. Skip zero-probability children. The final
V is nonzero and passes (207.2), because all its coefficients
are just scalars once the strings are fixed. Store **all** the
selected raw channels, not V, f, u, T, or the correcting terms.
Recompute the actual enlarged projection for the next round.

The Gram entries require contractions of the following two types:

* for one string, E <X_a(z),X_b(z)> and the analogous product
  of scalar responses to Y;
* for independent z,z', E <X_a(z),X_b(z')> and the analogous
  response product.

For example, writing m_j=M_j g_j, simultaneous projection costs

    <R m_i, R m_j> = <m_i,m_j> - c_i^t K^(-1) c_j,

where c_i lists inner products with an independent basis of I and
K is its Gram matrix. This is a fixed sum of contractions, not
an inverse that depends on the selected z. The same formula
works with the two strings equal or different. In the first
term share the gate letters; in the correction term take separate
gate sums, sharing auxiliary letters exactly as requested. The
prefix-conditioned versions only pin some auxiliary letters and
divide by the corresponding prefix probabilities. Sum over the
L^2 pairs in (207.5), not over L joint tapes. Independent draws
are used in the proof, not required as actual coins.

This also allows correlated batches whenever these pairwise
prefix sums are available. For example take a single common
string z and use polynomially many channels at prescribed
symbol-by-symbol relabelings of it, with their own coefficients.
Apply the L=1 calculation to that vector-valued list. This can
remove the entire variance term if the chosen companions cancel
it. A joint distribution is required; unrelated proposed pair
marginals do not justify the prefix rule.

Bit costs are polynomial: the depth of nested contractions,
powers and old Gram solves in any one round is bounded at
fixed k. Clear bounded-bit denominators layer by layer and
use minors for rational solves. A conditional expectation is
formed from the prefix and original matrices, not by repeated
operations on the previous answer. The polynomial number of
raw tests per round has caps set before starting the search.
Auxiliary coefficients depending on old solves are temporary.
Even an exponentially small positive surplus suffices only
because it is tested exactly, with polynomial bit length.

## 3. An explicit proposal at every round

Take any matrix product for the **actual** Y; this can be the
direct sum from Q206, with the old Gram coefficients absorbed
at a boundary. For each transition (including its two bond
indices and site), let a be its vector of values over the gate
alphabet of size g. A chain b of bond indices selects a vector
a_i(b) at each site. Thus

    Y(w) = sum_b product_i a_i(b)[w_i],
    A = sum_b product_i ||a_i(b)||_2.                             (207.6)

A is representation dependent. No bounded-cancellation property
is assumed. The construction below needs no path list, can use
arbitrarily large polynomial temporary widths, and produces only
**width-one fresh tests**.

For each nonzero transition choose rational s with

    ||a||_2 <= s <= (1+1/h) ||a||_2.

Use a dyadic upper approximation from the squared rational norm
by bisection; zero transitions are omitted. Put Z=sum_b product_i s_i,
computed by matrix products. Select a chain with probabilities
(product_i s_i)/Z. At each site, independently conditional on this
chain, replace a/s by a random vector v on the grid 1/q where
q is a power of two >=h g and <2 h g (allow q=1). Round each
coordinate down or up with its unbiased probabilities using
**one common uniform number at that site**. Sorting the fractional
parts gives at most g+1 alternatives with rational masses, even
for negative entries. Then

    E v = a/s,     ||v||_2 <= 1+1/h,     -1 <= v_j <= 1.

A string z records the transitions and rounding choices. Its
local weights, bond consistency and boundary normalization give
a nonnegative polynomial-width matrix product. The atom
g_z(w)=product_i v_i[w_i] uses fixed small dyadic entries, even
when the entries of Y had large denominators. In particular
this prescription can be used again *after* storing its outputs.

Take X(z)=Z T g_z. Then exactly

    E X = T Y,    d = Z^2 E ||T g_z||^2 <= 4 exp(2) Z^2,
    ||Y|| <= A <= Z <= exp(1) A.                                (207.7)

The factor 4 uses ||T||<=2. The **actual d** accounts also for
the old projection and is computable without the norm estimate.
The same construction works for a product on polynomial alphabets
of consecutive blocks: allow a fixed polynomial width for
unpacking one block in the stored tests and use the largest
block alphabet in choosing q. In particular a public change of
blocking does not require independent new letters within a block.

For lambda<=1/4, after missing the literal exit on Y, (207.3)
and (207.4) imply that **delta=1/8** works if

    d <= 2 L ||Y||^2.                                           (207.8)

Indeed the positive term is >9/16 in units of ||Y||^4, and the
subtracted term is at most ((5/4)^2+2)/8. More generally a
miss at 0<delta<=1/8 entails

    d - ||TY||^2 >= L ( <Y,TY>^2 / (delta ||Y||^2)
                            - ||TY||^2 ) + Var(<Y,X>)/(
                                  delta ||Y||^2).               (207.9)

In particular this is a lower bound on variation **after**
paying the exact old correction. A large value of Z alone
does not certify such a miss.

A useful variant is to leave out a known null part of the mean.
One can expand any Y' with T Y'=T Y. In the direct-sum expression
Y=1-P_I 1, all of 1 and every summand of P_I 1 already in
I_k(B) are killed by T. More generally remove any linear
combination in the kernel of T, found by the Gram of transformed
summands. One must still use the full Y in the score and energy
tests. Try several representations, and give the summands
separate coefficient channels in (207.4) if helpful. In particular
the conclusion does not require the direct sum to have small A.

## 4. Consequence and first gap

For example use k=1, delta=1/8, L=N^C at a fixed positive
integer C and try Section 3 on each residual, always including
the score check on Y. A promised heading cannot consume
8(h ceil(log2 |G|)+1) strict decreases by this fraction:
the energy starts at most |G|^h and remains at least one.
Thus a uniform bound (207.8) at all necessary missed-score
rounds on enough actual opposite-panel draws would suffice
for Q206 Section 1. This would give the full same-wire
comparison there (including the negligible failure coupling
and every-tape verification), not uniformity on descriptions.
No increase in k with the number of rounds is needed.
One can also keep the smaller Q206 decrease and its longer
iteration cap when using additional searches.

**Missing:** show that some batch passes (207.4), or another
actual exit occurs, throughout the necessary search. Although
(207.6) is always an exact decomposition, its cost can multiply
at every site. A polynomial bound on the width of Y gives no
such bound on A/||Y||. Nor can one pick C at the end from a
variance bound that itself grew too fast with L. This is a
search on the original length promise with an explicit
per-round alternative, not a proof of unrestricted B.

## 5. Exact finite checks

[Reference](check_batch_lift.py), [output](batch-lift-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_batch_lift.py

The two four-wire panels use the Q206 six-letter alphabet,
two slots and seven pairs. Compare using just 1-S and S(1-S)
to also using all pair equations at both levels. The first
letter indexes the bond in (207.6). Check grid means, the
push-forward by T, and the independent two-draw quadratic
identity against full enumeration. In the two full systems
Y already is the indicator of exact paths and all proposed
terms transform to zero. In the two reduced systems the
moments are nonzero. The two displayed ratios in each small
path case are converted to floats only for reporting.

A separate score-law example tests cancellation, not coverage
on a gate family. Take Q206's ordinary scores -1/4,0,1/4
with 256^2 records each and one score-one record. Use only
1-S and S(1-S) as old equations. Split each ordinary class
into equal halves. Use normalized class indicators and
normalized differences between the halves, orthonormal in
counting measure. In these coordinates the two raw tests
are Y plus or minus 64 times the sum of the three normalized
differences. Even with both levels available either raw
test alone lowers the energy by under 2%, below 1/8.
With independent draws the first power of two satisfying
(207.8) is 64; the exact (207.4) first passes at 16 among
powers of two. Conditional choice gives eight of each,
hence just two distinct tests. The paired cancellation
needs only two tests by construction. The joint decrease
is 65536/65897. The distinct choices are not claimed to
be necessary among arbitrary raw tests. The example uses
explicit Y to exercise the identities, not as a generally
storable generator.
