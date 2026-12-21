# Admitting hidden row noise before changing coordinates

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Checkpoint](admission-checkpoint.md), [programmed-cross](programmed-cross.md)
Sections 3-5, [Q166](../cross-masks.md), [Q167](../direct-cross.md),
[plan](../plan.md). **Partial.** The new step eliminates the
*public* row multipliers from the remaining comparison in
programmed-cross (12). There is no auxiliary comparison with
one of the new masks already supplied. The remaining estimate
is an obligation to prove, not a premise.

B is for every fixed polynomial source bound, N=2^n, positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), bounded poly(N) generation, same permutation
on every tape, same n wires and common public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
the whole word given both equivalent inputs even at unequal
lengths, for nonuniform poly(N) tests and poly(N) fresh calls
with negligible-in-N gap. The constant budget of Q166's indirect
application alone is not used.

## 1. Parameters and actual law

Keep the bit-column version of Q167 in programmed-cross.
Set n/4<=h<=n-3, T=2^floor(h/7), M=2^h/T, d=n^c for
fixed integer c>=3, l0=2 ceil(n^4/2), Z=2^l0, ell the
largest odd integer <=floor(l0/6), q=2^ell and S=Z/q.
Use the following minor precision change:

    lambda=n ceil(log2(log2(n+4))),   L=2^lambda,
    P=L^8,   b=L,   B=L^2,   J=L^4,   JN=Z/L,
    a=(d+1)l0,   k=(d+1)log2 S,    b'=1+k.

P is a comparison modulus only. Eventually P divides both
S and q. An X-box means uniform integer in [-X/2,X/2).
All boxes below are coordinatewise independent unless their
reuse is explicitly stated.

For the actual publication use uniform binary V of shape
T by a and R=[r+q h0;Rtail], with r,h0 rows of M independent
J and B boxes respectively and Rtail independent binary k by M.
With A uniform a by b' mod Z, F[:,1] of width B and the rest
of F and all of N0 of width JN, the matrix comparison is

    C_j=V A+F-j delta e_1^tr,   D0=A R-N0,   delta=S e_i,

retaining V,R and these two fields. The genuine algorithm
uses j=0 and the release of (166.3), *not* this comparison
transcript as extra public data. P does not enter that algorithm.

Program V as in programmed-cross Section 3 on both sides.
Namely take W uniform T by d mod Z, s uniform d-column and
eta iid b-box. Use

    V=[Bits(W) | Bits(W s+eta+delta)],     l=(-G_Z s;g_Z),
    V l=delta+eta mod Z.

Here binary expansion uses powers 1,2,...,Z/2 on each block.
This costs Ebox(T,b) on each side on the stated enlarged
Boolean test sizes. The ordinary input is exactly tracks (1):
d by R0 uniform matrix mod Z, uniform secret, independent
integer errors of weights exp(-pi z^2/d^2), versus independent
uniform responses, R0=(d+1)l0+4 n^2. The charge is

    Ebox(m,X) = eta0 + m 2^(-2 n^2) + 10 R0 exp(-pi n^4/2)
                         + m R0 d n^2 / X.

Use eta0 at the enlarged nonuniform poly(N) sizes, needing it
negligible in N. The binary combinations, independent fresh boxes
and translations are [tracks Section 1](tracks.md). The first
ordinary call needs only the public challenge: draw A,R,F,N0
oneself. All opening-dependent operations below are in later
experiments with fresh known coins, not requests on that call.

## 2. Hidden multipliers suffice

For the common programmed law put

    u=floor(P [l]_Z/Z),         v=floor(P [l]_S/S)

coordinatewise with nonnegative representatives. In centered
lifts ||V u||,||V v||<=a+1 eventually: subtract the at most
a unit truncation errors from P V l/Z or P V l/S, respectively.
The delta contribution is <1 in the first case and zero modulo
P in the second. More explicitly P(S+b)/Z and P b/S are
both <1. These bounds hold on every tape.

Consider the following smaller actual experiment. Independently
sample uniform U of shape a by k modulo P, f,n0 of respective
shapes T by k and a by M from (P/L)-boxes. Use fresh rows g,t
of M entries of widths L^5,L^3, independent of all else.
Only return

    V, Rtail, V U+f, U Rtail-n0 + j' (u g+v t)   mod P.          (H)

V,Rtail are the full binary arrays. Neither g,t nor r,h0
is supplied; the latter two need not even be sampled. Write
theta for the actual Boolean gap at the required enlarged size.
For this variant the following bound holds:

    beta <= 2 Ebox(T,b) + 2 theta + 2 a M (L^5+L^3)L/P
                              + T b/B + M(J/L^5 + B/L^3).       (A)

In particular this does *not* ask for hiding a shift given
its two scalar rows. The comparison (H) is not presumed true.

**Proof.** While still in the programmed full law, before
the designated reindexing, insert in D0 the fresh matrix

    l (g + q t)     mod Z.                                      (B)

For j=0 or j=1 the insertion costs at most

    theta + a M (L^5+L^3)L/P.

First replace (B) by (Z/P)(u g + v t). The error has a lift
bounded by (Z/P)(L^5+L^3) in each entry since q S=Z. Translate
the corresponding independent N0 boxes conditional on the
other coins. For the quantized change, apply this common
postprocessor to (H). Draw a1 uniform a-column mod Z,
F1 a T-column of B boxes, and r,h0 as in Section 1. Draw
Ulo,flo,nlo independently with entries uniform in [0,Z/P)
in the shapes of U,f,n0. For the last two fields c',d' of
(H), form, modulo Z,

    C[:,1]  = V a1+F1-j delta,
    C_tail  = V Ulo+flo+(Z/P)c',
    D0      = a1(r+q h0)+Ulo Rtail-nlo+(Z/P)d'.

Retain the actual V,R, and generate any further fields from
the comparison interface. This is exact because Ulo+(Z/P)U
is uniform and the two analogous noise sums are centered
JN-boxes, including their negative halves. The public -j delta
is applied by the postprocessor; the *same* theta suffices
at both endpoints. In particular there is no need to make
a second insertion with the first one's private rows fixed.

Now compare the two programmed laws *with* (B). At j=1
substitute A+l e_1^tr for A. Conditional on the programming
coins this preserves independent uniformity. Relative to j=0
the only changes left are

    F[:,1] -> F[:,1]+eta,      g -> g+r,      t -> t+h0.

The box cost is the last two terms of (A). The g,t charges
contain no factor a, since it is the two *input rows* that
are translated. No g or t was output anywhere else. Combine
the two insertions, the two ordinary changes and this coupling.
This proves (A) for the joint law, including D0, hence also
for its full postprocessing in Q167. The distinction between
the artificial j in the full law and j' in (H) is important:
an arbitrary test on a transcript already shifted by (11)
of programmed-cross could not be implemented just by adding
that unknown shift to (H).

At the (H) level the induced change after multiplication
by V has centered size <=(a+1)(L^5+L^3). It lies well within
the reading margin compared with P, and even o(P/L).
This fact by itself is not a product-field comparison.

## 3. Two ordinary right calls inflate narrow private rows

The fact that the multipliers are private now pays off.
There is an actual forward method for inflating their widths
from the ordinary scale without giving any residual to the
ordinary test. The price is one further *narrow* row per
multiplier at a freely selectable, widely separated power.

Keep the genuine algorithm and Section 1 parameters. Put

    D=2^floor(ell/2),       k1=d log2 D <= k.

Any power-of-two divisor of Z in this range with enough
slack in (C) below works. In this section work directly
in the full modulus Z, **before** the small-ring projection.
Fix either value of j and any programmed left coins. For
m=1 or q consider adding to D0

    (m l)(e+D t)                                                 (N)

with e,t fresh independent L-box M-rows. The following
replacement is proved, **in either direction**: change (N)
to (m l) g, with g a fresh DL-box M-row, at cost at most

    Ebox(M,L) + M(k1+2)/L + T k1 D H_m L/Z,                      (C)

where H_1=S+b, H_q=q b. The additional noise is not given
in either experiment. The entire V,R,C,D0 is retained.
Other additions to D0 made from known left coins and fresh
private data may be kept if independent of A,F and generated
without the right challenge's private coins. In particular
one can retain the addition for the other value of m.

**Proof.** Use a fresh ordinary comparison reduced modulo D
with M samples and L-box errors. Let W1 be its uniform M by d
matrix and y the response column with entries in [0,D).
Place Bits(W1)^tr in the first k1 rows of Rtail, padding
independently to k. All these are fair bits. Form the usual
fields, and add

    (m l)(y^tr + D t)

to D0. The left tag and l can be sampled directly here:
the two ordinary left changes happened outside this step.
Under a uniform response the addition is exactly the DL-box
case, since [0,D) fills the consecutive low positions of
each centered D-block. This is the point where it is
important that the row is *not* requested separately.

In the genuine ordinary law, write w=[G_D s1]_D for the
k1-column from the right secret, extended by zeros to k.
With e the actual fresh ordinary error there is a row c1
such that in integers

    y^tr = w^tr Rtail + e - D c1,     ||c1|| <= k1+2.

The bound uses the binary entries, the nonnegative lifts of
w, and L<D. Conditional on the remaining coins, translating t
by -c1 costs at most M(k1+2)/L. Neither c1 nor e nor w is
computed from the ordinary input. The term (m l) w^tr Rtail
now equals the D0 change from translating A_tail by
(m l) w^tr. That translation preserves the independent
uniform matrix, and to keep C fixed costs a translation
of F_tail by -(V m l) w^tr. In centered representatives,

    ||V l|| <= S+b,      ||V (q l)|| <= q b,

the latter by q delta=0 mod Z. Thus the product of F_tail
boxes costs at most T k1 D H_m L/Z. The remaining term in
D0 is exactly (N). This proves (C).

All statistical terms of (C) are negligible: M,k1,T are
at most polynomial in N, L=N^omega(1), D<=sqrt(q), and
D(S+b)L/Z=O(L/sqrt(q)), D q b L/Z=o(1/q) eventually.
The same first k1 rows of Rtail can be reused in the two
successive hybrids. There is only one challenged secret
in a hybrid; the retained noise for the other scale uses
fresh independent rows, not a second opening of W1.

There is no public g dependence after this change. If g
were also required in the output, the A translation would
not transform a separately visible y^tr+D t into an
independent narrow e+D t. This is why applying (C) directly
to the earlier (12) with its r,h0 revealed does not prove
that comparison.

## 4. Resulting smaller comparison

Use the exponent set I={1,D,q,qD}. The four independent
L-box rows e_m below are private. Define

    P*=L^3,        u_m=floor(P* [m l]_Z/Z),    m in I.

The remaining comparison is on the two fields

    V, Rtail, V U+f, U Rtail-n0 + j' sum_{m in I} u_m e_m
                                         modulo P*.             (N4)

The law of V is the same programmed one as before. Rtail
is independent fair binary, U is uniform a by k at P*,
and f,n0 are independent P*/L-boxes of the shapes in (H).
There are no other outputs. The four directions are rounded
from **one** l; they are not independent. In particular
u_{qD} is obtained by reducing qD l modulo Z before
rounding, not by multiplying a previously truncated window
by qD.

All four images have centered norm at most a+1 eventually:
for m=1,D use P* D(S+b)/Z=o(1), and for m=q,qD use
P* D q b/Z=o(1), in each case plus a rounding units.
Hence the entire change under V has norm at most
4(a+1)L, before any reduction, using the centered lifts of
the four images. This checks compatibility of the shifts
with the margin, not their comparison. The scalar c in
the exponent d=n^c is unrelated to these images.

Write theta4 for the actual gap in (N4) at enlarged size.
One obtains a second bound for the **same** beta:

    beta <= 2 Ebox(T,b)
          + 2 [theta4 + 4 a M L^2/P* + sum_{m=1,q} cost(C,m)]
          + T b/B + M(J+B)/(D L),                              (D)

where the sum has exactly two terms, the right side of
(C) for m=1 and for m=q.

Indeed apply the Section 2 lift at P* for each j, sampling
the first column separately. Replacing the sum of the four
integer products (m l) e_m by their common quantized sum
costs at most 4 a M L^2/P*: roundoff per entry is <=4 L Z/P*
and the N0 width is Z/L. This implements the insertion of
the two (N)'s with exactly theta4 plus this charge. Use
(C) twice to inflate them to the two independent DL-box
rows, one multiplying l and one multiplying q l. Apply the
same reindexing A -> A+l e_1^tr in the shifted law. Those
two private DL-boxes absorb r and h0 at total cost
M(J+B)/(DL), and the first F column absorbs eta.
At the other endpoint use the same operations in reverse.
This proves (D). The factor four in the digit charge comes
from the four additions, not four independent comparison
claims. No estimates conditional on previously released
programming witnesses enter (D).

Thus the remaining joint comparison can use 3 lambda
bits, widths L^2 for its two ordinary product masks, and
only ordinary-width *undisclosed* row factors. The intervening
DL-wide rows never enter the physical program. The bound
4 a M L^2/P*=4 a M/L is negligible in N. Uniform samples
and box endpoints in these constructions all use integral
powers of two. No unbounded rejection or real-valued
sampling is needed.

## 5. Removing the designated input from the comparison

There is a useful exact deletion of some *mask coordinates*
in the smaller experiment. It does not need the choice of
i known to the remaining comparison algorithm. Here are the
details for (N4); they apply also to (H) using P and
I={1,q}.

Let p=log2 P*, and let Jkeep contain all d l0 matrix
coordinates of V. In the last l0 (response) block, indexed
by j=0,...,l0-1, retain the union of the intervals

    [l0-log2 m-p, l0-log2 m)          for m in I.

At either end use only indices in [0,l0). For each discarded
position j and every m in I we have **exactly**

    floor(P* [m 2^j]_Z/Z)=0.

For j past the interval the power has vanished, not merely
become small. Thus the corresponding rows of every added
product in (N4) vanish. This observation is for the response
block with its *fixed* powers. It is not a deletion of these
positions in the random matrix blocks.

Generate the same W,s,eta but now use the tag

    V0=[Bits(W) | Bits(W s+eta)].

No designation enters this law. Keep the **whole** V0 as
side information, and write Vc=V0[:,Jkeep]. In (N4) use Vc
in the first product, use only the retained rows in U,n0
and in every u_m, and still give V0 and Rtail. Give no
rows of U. Call the Boolean gap there theta_c.

For the comparison postprocessor, form V by adding the
known delta to the response column encoded in V0 and
expanding it again. This requires only public arithmetic.
For a fixed i the probability that a bit in Jkeep changes
is at most

    p_bad = 2^(-d) + D P*/q.                                   (E)

Indeed, unless all d secret coordinates are even (probability
2^(-d)), the row W_i s is uniform modulo Z conditional on
the secret, as one coefficient is a unit. Adding eta does
not change that marginal. Adding S=2^(l0-ell) cannot change
any lower bit. The q and qD intervals end at or below
l0-ell. The first possible higher retained bit is at
l0-log2 D-p. The chance of a carry into it is exactly
S/2^(l0-log2 D-p) conditional on the stated unit event.
This argument includes carries which wrap the whole ring.
For large sizes that higher bit really is above l0-ell.

Except on that public bit-change event the smaller product
uses exactly the columns V[:,Jkeep]. Generate independent
fresh rows of U on the deleted positions and form their
contributions to the first product with the actual V.
Generate their second-product rows with fresh n0. Keep
the supplied first-product sum including its noise and
the supplied right-product rows on Jkeep. This gives
the full (N4) law, since no shift was required on the new
rows. Use a common default on the bit-change event. Its
mass is the same at both endpoints; one may charge p_bad
once for the missing difference. Thus

    theta4 <= theta_c + p_bad.                                  (F)

In the retained comparison the small Vc-images are still
bounded by a+1 using V0 l=eta and the vanishing coordinates
above. The same proof with D replaced by 1, p=log2 P gives
theta<=theta_c,2+2^(-d)+P/q for the two-row (H) comparison.
No order of the forward proof requires generating a private
programming secret from V0.

**A limitation on reusing this step.** The extra random U
rows are sampled in the map from the smaller comparison to
the larger one, not made available by the larger comparison.
The *full-precision* image of l restricted to Jkeep need
not equal eta. For instance deleting the response coordinate
of weight S subtracts S times the corresponding public bit
column. Although the projected shift on this coordinate
is zero, the full integer subtracted in that calculation is
not zero mod Z. Thus one cannot apply (C) to Vc at D=q
using the estimate ||V0 l||<=b. The equality V0 l=eta holds
before deletion, and (F) needs deletion. With the original
programmed V the offending charge at D=q would involve
q S/Z=1. The proof here uses D=2^floor(ell/2) before
deletion and does not rely on that further change.

## 6. Two private rows at the smaller precision

If changing the honest inner widths is allowed, there is
also a direct two-row option at P*=L^3 independent of
Section 3. This is a separate **schedule**, not a reduction
of (N4) with the fixed earlier boxes to an easier law at
those very same parameters. Keep the original definition
of L and choose

    b=2^floor(lambda/8),   B=2^floor(lambda/4),
    J=2^floor(3 lambda/4), JN=Z/L,   P=P*=L^3.

Keep the same q,S,Z and the same ordinary base input.
For large n, the propagated difference through Q167 is
at most 2^floor(lambda/2): the factor 2(m0+1)^d1 is
2^o(n), with d1 the depth of the fixed evaluator.
The bit-column lemma of programmed-cross Section 1 still
gives ||c0||<=w+1 with w=2 T(d+1)ell. The two Q166
translations on r,h0 and the translation of rho (q^2-box)
now cost at most

    M 2^floor(lambda/2)/J + M(w+1)/B + T w B q/q^2.

All three are negligible. The read bound in Section 7
below only decreases. The modified ordinary box losses
remain negligible beyond the same eta0 input.

In (H) take *both* g and t iid L-boxes. Repeat Section 2
literally. The digit charge per insertion is now
2 a M L^2/P=2 a M/L. The central shifts cost
T b/B + M(J+B)/L. With the deletion in Section 5 the result
is

    beta_short <= 2 Ebox(T,b)
          + 2 [theta_c,2 + 2^(-d) + P/q + 2 a M/L]
          + T b/B + M(J+B)/L.                                   (G)

Here theta_c,2 uses the new parameters including the new
eta box and the two retained intervals just below log2 Z
and log2 S. It involves an **unshifted** public tag, an
independent binary right matrix, and two independent
*undisclosed* L-box rows. The only change is the right
product plus the two retained outer products. In particular
the conditional comparison is independent of the scalar,
track inputs and designation. The remaining small-image
directions still depend on the very same s used in V0.

## 7. Physical and security ledger

For the schedule in Sections 1-5 the actual read error about
Z/2 times the answer, even charging a hypothetical j=1, is
bounded in an integer lift by

    S L^3 + w q^2 + B(J+q B) + (a+b') Z/L + S J < Z/8

eventually, by the bit-column calculation, q S=Z and
d1 log2(m0+1)=o(n) in Q167. Section 6 also satisfies this
bound. Use the same strict interval and finite conventions.
These are bounds on *every* genuine tape. The independent
right calls and the hidden additions used above occur only
in comparisons; all genuine samplers use fixed-length fair
draws. The Q167 scalar bound with (D) and (F) is

    T [ 2 Ebox(u0 m0,B) + 2 beta
             + M/L + M(w+1)/B + T w B q/q^2 ],

where u0 is the public description width and m0=(d+1)ell.
For (G) use beta_short and the three translation terms of
Section 6. The cost of the designation deletion has already
been included in the applicable matrix bound.

The printed controls remain V,C,O,L_field,K of Q166 with
the public tracks and their prescribed program data (the
field L_field is distinct from the numerical width L).
There is still one polynomial-size bank of O,K entries per
address, no revealed N0, no response openings, and no new
table for a hidden row. The T-dependent total has width
w=2 T(d+1)ell and costs T^(28/5) 2^o(n) by Q167 Section 4.
The two other totals cost (M+T) poly(n) including every
table-bit and row choice. Thus the same all-in scalar price
2^(6h/7+o(n)) fits the 2^floor(7h/8) padding eventually.
All work is bounded poly(N). Conditional on a negligible
remaining comparison and the independent upper transfers
of Q167 the same xi0=1/8, alpha=1/65, eps=1/9360 would
apply. The ordinary estimate is needed at enlarged sizes;
a constant residual is not enough for this route or the
final fresh-call hybrid.

**First missing step.** At the smallest explicit target (G),
prove the gap theta_c,2 negligible for the specified joint
law, or circumvent this inclusion of hidden noise. This
is not an extra black-box premise. For a constructive check
of the available freedom, for either retained column u and
any private k-row w1 of bounded entries, translating U by
u w1 adds u(w1 Rtail) on the right, with left error cost
at most T k (a+1) ||w1||/(P/L). This is negligible for
||w1||<=L. It gives cheap noise along combinations of the
actual right rows, not independent L-box entries. The
ordinary change (C) adds substantial flexibility at higher
scales but starts from nonzero narrow rows. I have not
proved the initial admission. No unrestricted B claim.
