# Two independently programmed tags at the direct scalar price

Role 2, 21 December 2026 on 146675c with shared drafts.
[Checkpoint](programmed-checkpoint.md), [plan](../plan.md),
[Q166](../cross-masks.md), [Q167](../direct-cross.md),
[Q168](../joint-lift.md), [ordinary convention](tracks.md) Section 1.
**Partial constructive proof, not B.** I get a shorter carry,
two independent ordinary programs and an exact joint residual.
The comparison of the remaining products is not proved.
There is no assumption involving those products. All variants
below keep the literal saving; none allocates a bank per
requesting row.

The goal is every fixed polynomial source bound, N=2^n, positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), exact same permutation on every tape, same
wires, bounded poly(N) generation, one public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
the entire words given both equivalent spellings, including
unequal lengths, at nonuniform poly(N) size and poly(N) fresh
calls with gap negligible in N. Q167 needs a negligible scalar
gap. The constant in (166.2) is not sufficient here.

## 1. Bit columns before lifting

Retain the two-track issuer of Q167. In particular for
n/4<=h<=n-3 use t0=floor(h/7), T=2^t0, M=2^(h-t0),
T^6<=M<128 T^6. Write d=n^c for the ordinary dimension
(c>=3 fixed), l0=2 ceil(n^4/2), Z=2^l0, ell the largest
odd integer <=floor(l0/6), q=2^ell and S=Z/q. Let B=2^(n^2)
and b=2^floor(n^2/2) for the initial version. An X-box is
the integer interval [-X/2,X/2) with fair independent entries.

Start with the original Y0,H0 from Q167, with w0=2T(d+1)
coordinates. **Before** the Q166 outer publication replace

    Y[m,(a,k)] = bit_k(Y0[m,a]),
    H[i,(a,k)] = [2^k H0[i,a]]_q,           0<=k<ell,   w=w0 ell.

Thus H Y^tr=H0 Y0^tr mod q, with no change to the inner
comparison or the active-position convention. In a fully
populated comparison use centered v for the difference of
the two *new* coefficient rows modulo q. Then in integers

    Y v = E + q c0,
    ||E|| <= 2^(2 n^2+1),      ||c0|| <= w+1.                   (1)

These are entrywise maximum norms. The first estimate is the
two propagated errors of (167.1). For the second, each of w
summands is at most q/2 in absolute value, and ||E||<q
eventually. One must reduce each shifted coefficient, not
multiply an already centered difference by up to 2^(ell-1)
and regard that integer as centered. No carry columns are
printed.

For example, the following are sufficient for the first row
of R and the two outer noise banks of Q166:

    R[1,:] = r + q h0,         r : J-box, J=2^(4 n^2),
                               h0: B-box,
    rho : q^2-box,             N0: JN-box, JN=2^floor(11 ell/2).

Use independent B-box F. Other R rows may be bits. In this
note the new notation h0 is a row of coins, not the height.
All comparisons use the same release (166.3), with no separate
R,D0 or private index in the genuine release. The reader error
about Z/2 times the bit, even on the shifted comparison tape,
has absolute lift at most

    S 2^(2 n^2) + w q^2 + b' B(J+q B+1) + a JN + S J < Z/8

eventually for the polynomial widths a,b' below. In the actual
unshifted algorithm the last term is absent. This follows by
substitution in (166.4), including S q h0=0 mod Z. There is no
probability of a bad tape at large sizes. Use Q167's fixed ties
and common finite startup.

In the j=1 coupling of (166.3) take D=e_1 v^tr and shift
X by D, P by -A D, r by -E^tr, h0 by -c0^tr, rho by -F D.
The deterministic equalities of Q166 hold since
delta R=-D Y^tr and delta D0=-A D Y^tr. Only the *first*
column of F enters this last box translation. The cost is

    tau_bit = M 2^(2 n^2+1)/J + M(w+1)/B + T w B q/q^2.         (2)

This is negligible even after summing over T designations.
In particular the high randomizer need no longer have width
q^3. This is a genuine change to the address matrix before
multiplication; merely shrinking that box on Q167's original
integer columns would not follow from (1).

## 2. First program on the literal joint law

Let delta=S e_i, with e_i the fixed unit T-column. Use the
original Q166 V width a=d l0, with no extra response block.
For any power-of-two P dividing Z, G_P denotes the d log2(P)
by d binary powers gadget with standard powers in each block.
For a row matrix U over that ring write Bits(U) G_P=U.
All lifted entries of Bits are 0 or 1.

The only cryptographic term used below is Ebox of tracks (1):

    R0=(d+1)l0+4 n^2,
    Ebox(k,X)=eta0 + k 2^(-2 n^2) + 10 R0 exp(-pi n^4/2)
                         + k R0 d n^2 / X.

Here eta0 is the ordinary comparison of a uniform d by R0
matrix modulo Z with uniform secret and independent integer
errors of weights exp(-pi z^2/d^2), versus independent
uniform responses. Retain it at all enlarged nonuniform
poly(N) sizes, needing negligibility in N. The binary
combinations and translation proof there applies also
modulo S since S divides Z and S<=Z. Genuine issuers need
only bounded fair coins. No simultaneous shared-secret
version of the ordinary input is invoked.

The following first step is also valid for the **unchanged**
(166.1), at the original or Q167 dimensions. Use j=+1
for the original negative offset. Sample a comparison pair
(U,y) with T samples at Z and b-box error, and generate

    V=Bits(U),    C=V A+F + (y-j delta) e_1^tr,    D0=A R-N0.

At j=0,1 the uniform branches coincide. In the ordinary branch
let l=G_Z s, so y=V l+eta. Translate A by l e_1^tr. This gives
the offset -j delta but **also** the D0 translation -l R[1,:].
Absorbing eta in F costs T b/B. Thus one gets a comparison
of the two laws *with* the right translation. More precisely,
write P_j for (166.1) and P_j^- for that law with -l R[1,:]
added to D0, l fresh. Then

    gap(P_0^-,P_1^-) <= 2 Ebox(T,b) + 2 T b/B.                 (3)

This handles the common right translation jointly, not a
claim that P_j^- and P_j are close. In particular (3) alone
cannot be substituted for beta. For the next construction
it is useful to plant a column in V as well, so that one
knows the small image of the right translation in the proof.

## 3. Two programs and their exact residual

Here is a compact alternative to asking for two unrelated
estimates on the margins. Use Q167 with Section 1 of this
note, but enlarge a to (d+1)l0 and use
b'=1+(d+1)log2(S). The genuine V is iid binary. Write
V=[V0 | v0] with v0 having l0 columns. The genuine R has
the first row of Section 1 and otherwise independent binary
rows [R0; R2], arranged in two stacks of d log2(S) and log2(S)
rows. Here R0 denotes a matrix, not the sample count above.
At ordinary comparison size the matrices in (166.1) are
available, never the coefficients of their programming.

To compare j=0 with j=1, install **the same** pair of
programs on both sides, already aimed at delta:

* On the left take U uniform T by d mod Z, independent s
  uniform mod Z and eta iid b-box, u=U s+eta+delta. Put
  V=[Bits(U) | Bits(u)]. With g_P=(1,2,...,P/2)^tr taken
  in powers of two, let l=(-G_Z s;g_Z). Then

      V l = eta + delta       mod Z.

* On the right take B1 uniform M by d mod S, independent
  z uniform mod S and xi iid b-box, and generate

      b1 = B1 z + h0^tr + xi     mod S,
      R0 = Bits(B1)^tr,          R2 = Bits(b1)^tr,
      t  = (1; q G_S z; -q g_S).

  Thus, putting g=r-q xi^tr,

      t^tr R = g,         S t = S e_1           mod Z.           (4)

  In fact the right side before reduction is
  r+q h0+q z^tr B1^tr-q b1^tr up to multiples of Z.
  In particular h0 disappears and r does not. The ordinary
  response is **translated** by h0, not sampled conditionally
  on the actual first row. The T-sample and M-sample ordinary
  inputs are independent.

Each installation is a forward use of Ebox, the first at Z
and the second at S. With a uniform response the translated
bits are uniform even given the actual translating vector.
At either installation, draw A,F,N0 oneself to form (166.1)
on the supplied matrices with the selected j. Nothing there
uses l,t,eta or xi. In (166.3) use the supplied D0 as in Q166,
with all other public data regenerated. No additional use of
the omitted track is required. Once both installations have
been made one may sample the programmed law from its coins.

At the programmed point compare the unshifted law to the
following **paired** addition to the unshifted law:

    C  -> C  + eta t^tr,       D0 -> D0 + l g.                  (5)

Both dyads in (5) use the *actual* independent programs, not
new samples of their marginal factors. The law with (5)
is *exactly* programmed j=1. Indeed, replacing A by
A+l t^tr in the programmed j=1 sampler gives

    V(A+l t^tr)+F-delta e_1^tr = V A+F+eta t^tr,
    (A+l t^tr)R-N0             = A R-N0+l g.

Conditional on the entire programming, the shifted A remains
uniform. This proves equality for every test of the fields.
In terms of Q168's single matrix C R - V D0 the net addition is

    eta g - (eta+delta) g = -delta r     mod Z.                 (6)

The eta g term cancels, including the part -q eta xi^tr.
An experiment with just that product added is not the
experiment needed here. There is no need to use any opening
algorithm on the joint fields to obtain (5) or (6).

## 4. A smaller ring for the actual paired addition

A second step strips all the full-width A entries from the
remaining comparison. It is not necessary to keep an
ell-bit secret product per scalar of (5). The change on the
*upper digits* is joint, not an ordinary independent sample
for each matrix. I use a variant of the Section 1 parameters
here to maximize the saving. Choose

    lambda = n ceil(log2(log2(n+4))),   L=2^lambda,    P=L^6,
    b=L,   B=L^2,   J=L^4,   JN=Z/L,   rho width q^2.

Use B boxes in both inner tracks, h0 and F[:,1]; use JN
boxes on *all other* columns of F and all of N0. For the
ordinary programs use b boxes. Retain the ordinary base
input d,l0,Z,R0 and the same q,S. Eventually P divides
q and S. The changed B is allowed by the same estimate:
the old error translation in tracks (1) costs at most
k R0 d n^2/B on k samples; for b use the same expression
with denominator b. Both are negligible in N for k=poly(N).
Here R0 is the base sample count.

The actual inner error is now <=B(m0+1)^d1 with
m0=(d+1)ell, d1=O(D+log n) of Q167. The exponent in the
last factor is o(n), so each error is at most L^3/2
eventually, and ||E||<=L^3. Replacing the first numerator
of (2) by M L^3 gives

    tau_small = M/L + M(w+1)/L^2 + T w L^2/q.

For the read, bound the absolute error by

    S L^3 + w q^2 + B(J+q B) + (a+b') Z/L + S J.

Each term is o(Z) for the stated dimensions. It matters
that the extra R entries are bits, not wide residues.
Only F[:,1] multiplies the wide row and only this column
enters F D. These enlarged boxes cannot simply be assigned
to every column of the unmodified (166.1).

**Quantization.** For Q=Z or S define

    top_Q(x) = floor( P [x]_Q / Q )     in [0,P).

Use this entrywise. On the programmed tape of Section 3
define u=top_Z(l), v0'=top_S(l), and for the tail entries
of t put z'=top_Z(t_tail). Equivalently z'=top_S(t_tail/q)
since all those entries are multiples of q. Consider the
following two small-ring shifts:

    c = [ 0 | eta (z')^tr ],          d1' = u r - v0' xi^tr
                                      modulo P.                (7)

These are the only shifts needed after quantization.
Specifically replace (5) by (Z/P) times (7) in the two fields.
The first column of (5) costs at most T b/B to delete.
On the tail each component translation changes by a lift of
absolute value <= b Z/P. On the right, approximate l r modulo
Z using top_Z and l q xi^tr using top_S, *not* top_Z twice.
Indeed q l mod Z depends only on l mod S. The sum of both
roundoff errors has a lift of absolute value
<=(J+b) Z/P. All the above statements hold at every fixed
programmed tape, even at the last digit or for a negative
signed input. By independent box translation the total TV
charge is at most

    tau_digits = T b/B + T(b'-1) b L/P + a M(J+b)L/P.           (8)

It is negligible since b=L, J=L^4, P=L^6 and log2 L/n
diverges. Thus the relevant bits in each scalar of l are in
two ranges of 6 lambda consecutive positions, ending just
below log2 Z and log2 S respectively. No approximation to
a *carry of the whole matrix product* has been made.

**Smaller comparison and full lifting.** Keep V,R from the
programmed tape, including the same first row r+q h0.
Write Rtail for all its bit rows. Take independently

    U : uniform a by (b'-1) matrix modulo P,
    f : T by (b'-1),   n0 : a by M,  independent P/L-boxes.

Let omega be the Boolean gap between the following two actual
laws for k=0,1 at the enlarged size:

    V, R,   V U + f + k c_tail,     U Rtail - n0 + k d1'
                                         modulo P on the products.  (9)

No l,t,u,v0',z',xi,eta is given. V,R are still the full
programmed binary arrays and the address row; the small
ring does not mean they can be resampled independently of
(7). In particular adjacent gadget powers can give overlapping
bit ranges. This proof asserts no bound on omega by itself.

Here is a forward lift using just (9). Independently sample
the whole first column a1 of A and the first B-box column f1
of F. For the other columns sample Ulo uniformly in
[0,Z/P), entrywise. Independently sample flo,nlo in the
same interval with their respective tail and right shapes.
For the two supplied product fields c0,d0' of (9), return

    C[:,1] = V a1 + f1,
    C_tail = V Ulo + flo + (Z/P) c0,
    D0     = a1 R[1,:] + Ulo Rtail - nlo + (Z/P) d0'    mod Z.

This is exact. A_tail=Ulo+(Z/P) U is uniform and
flo+(Z/P) f is exactly centered JN-box noise, since the low
digits fill each of the consecutive subintervals, including
the ones indexed by negative integers. The same holds for
nlo+(Z/P) n0. No high carry needs to be sampled separately.
Unlike an approximation discarding the lower digits of the
actual transcript, this reproduces **both entire fields**.
It also eliminates the *first column of the uniform mask*
from the remaining comparison despite the occurrence of
r in (7).

Consequently for this variant the Boolean bound is

    beta_variant <= 2 Ebox(T,b) + 2 Ebox(M,b)
                          + tau_digits + omega.                (10)

The ordinary terms are the costs of planting the tags on each
side **before** the reindexing. A simulator at either planting
needs no hidden coin of that input. The direct calculation
of (7) in the intervening proof does use both sets of coins,
as is legitimate for sampling the two actual laws of (9).
A proof for (9) cannot invoke either ordinary input while
asking it also for those coins.

**Small read identity.** This is not a reduction to a
visible offset in one coordinate in (9). For example let
epsilon_l=l/Z-u/P, epsilon_s=[l]_S/S-v0'/P and
epsilon_t=t_tail/Z-z'/P, using canonical representatives in
the numerators. Their entries are in [0,1/P). By (6), the
matrix c_tail Rtail - V d1' modulo P has a real lift

    -(P/q) e_i r - P eta epsilon_t^tr Rtail
                     - (P/Z) eta R[1,:]
                     + P V (epsilon_l r - epsilon_s xi^tr).

The expansion follows by subtracting the discarded first
column and the fractional parts from the two products in
(5). This lift is integral since it differs from an integer
matrix by entrywise multiples of P. Its max norm is at most

    (P/q) J + b b' + (P/Z) b (J+q B) + a(J+b).

In particular it is o(P/L). This checks the sign and both
scales of the forward transformation. It does **not** justify
replacing the two product fields by their unshifted law:
their errors are on two different axes. The calculation
uses only a forward identity of the kind in Q168, not any
procedure for reading private data from the published fields.

## 5. Removing the right program altogether

There is a shorter endpoint with no multiplication of one
program's hidden error by the other program's hidden secret.
Use the same real sampler as in Section 4. In (9), keep
only the left program V, sample R exactly as in the actual
unprogrammed sampler, remove the c_tail shift, and replace
d1' by

    d2' = u r + v0' h0       mod P.                              (11)

Denote this gap by omega_L. Thus the actual required fields
in this sufficient comparison are just

    V, r, h0, Rtail, V U+f, U Rtail-n0+k d2'   mod P             (12)

with reduction mod P applying to the two products, not to
the sampled inputs. The independent small rows r,h0 may be
given explicitly: they are sampled directly in the reduction.
U,f,n0 have exactly the small dimensions and laws of (9).
No part of the challenge response other than the public V
is needed in addition to those displayed fields. In particular
the postprocessor does not get u or v0'.

Here is the bound:

    beta_variant <= 2 Ebox(T,b)
           + T b/B + a M (J+B) L/P + omega_L.                   (13)

To prove it, at the common left-programmed point translate
A in j=1 by l e_1^tr. This gives C=V A+F+eta e_1^tr and
D0=A R-N0+l(r+q h0). Charge T b/B for the eta translation.
Quantize as in Section 4: d2' is the two-window truncation
of precisely that right addition, with translation error
<=(J+B) Z/P per coordinate. Apply the same full lift, now
with the first C column already clean and *no* small-ring
change in the other C columns. This proves (13).

Equivalently, on the full-precision tape of Section 3, subtract
the image of l (t-e_1)^tr from (5). Indeed

    V l (t-e_1)^tr = eta (t-e_1)^tr,
    l (t-e_1)^tr R = -l q (h0+xi^tr).

The delta term in the first identity is zero since t-e_1
is divisible by q. This leaves exactly the previous two
additions. In particular the independent right program can
move the unknown h0 contribution to a fresh error, but also
introduces a matching cost on the other field. It does not
remove both for free. Do this identity **before** quantizing:
multiplying separately rounded digits is not exact in general.

One extra feature of (12) is that both private columns have
small images even though their entries need not be small.
In centered lifts,

    ||V u|| <= a + P(S+b)/Z,       ||V v0'|| <= a + P b/S.

For the first bound sum the <1 rounding errors against the
binary V and use V l=delta+eta mod Z. For the second reduce
that equality mod S first: the shift is exactly zero there.
Consequently V d2' has a lift bounded by (a+1)(J+B)
eventually. This is a joint calculation for the programmed
column windows. No small-image witness is made public.
The comparison (12) has no explicit message offset, no
multiplication by the first wide row in its uniform field,
and no need to change the left product. It still includes
that product, which uses the very same U, and the full V.
The two digit ranges refer to *every* gadget multiple;
the bound does not count them as independent coins or
as only two short substrings of the original secret.

## 6. The literal original (166.1)

The extra l0 columns of V can be avoided without changing the
ordinary dimension. This gives another reduction for the
**original** Q166 law, also at Q167's new sizes. Go back to
a=b'=d l0, F width B=2^(n^2), b=2^floor(n^2/2),
J=2^floor(ell/2), h0 width q^3 and Jn=2^floor(11 ell/2),
and all R rows drawn as in Q166. Put

    k0=ceil(l0/(d+1)),     K0=2^k0,       Q=Z/K0.

Then (d+1) log2 Q <= a, K0 divides S eventually, and
K0 b/B is negligible since k0=O(n) for c>=3. Sample the
left program at Q, not Z. Use the same d-dimensional
ordinary input reduced modulo Q, add delta/K0 to the
response, expand the matrix and response into binary
columns, and fill V to width a with independent bits.
Use l=K0(-G_Q s;g_Q;0) modulo Z. Now

    V l = delta + K0 eta     mod Z.

Both ordinary calls still cost at most Ebox(T,b) each.
This variant of the plant is for the original parameters;
the shorter b,B in Section 4 were chosen separately.

As in Section 5 the surviving full right translation is
l(r+q h0). For example take p0=ceil(5 ell/4),
p1=ceil(15 ell/4), P0=2^p0, P1=2^p1. Approximate l modulo
Z to its top p0 bits for the r term, and l modulo S to its
top p1 bits for h0. Write

    d_orig = (P1/P0) top_{Z,P0}(l) r
                          + top_{S,P1}(l) h0       mod P1,

where top_{Q',P'}(z)=floor(P' [z]_{Q'}/Q').
Thus the small-ring addition lifts by Z/P1. The required
comparison here is for

    V, R,   V U,    U Rtail - n1 + k d_orig      mod P1,

again with V,R retained in full, U fresh uniform modulo P1
of shape a by b'-1, n1 an independent Jn P1/Z-box matrix
of shape a by M, and k=0,1. Call this actual gap omega_orig.
The public Rtail is the full original set of rows after
row 1. Its high and low signed parts need not be provided
separately. The first row is generated from r,h0 as usual.

The exact same lower-digit lift works with **all** F
sampled directly by the postprocessor instead of f and flo:
the first product now has no f. The high-digit component
of N0 uses n1, the low component a fresh uniform interval
[0,Z/P1); these widths are integral powers of two eventually.
The remaining parts are as in Section 4, using the given
Rtail for both terms of the expansion. Thus at the original
dimensions and widths,

    beta <= 2 Ebox(T,b) + T K0 b/B
          + a M Z (J/P0 + q^3/P1)/Jn + omega_orig.              (14)

Indeed q S=Z accounts for the second contribution. The
statistical translation is O(a M q^(-1/4)), negligible in N.
This bound does not discard the first product. It asks for
a stronger comparison than might be needed because that
product has no noise in this particular projection. The
variant (12) keeps independent noise in *both* products
and uses the substantially smaller modulus. I would prioritize
(12) of these two residual problems.

## 7. Prices and remaining step

The programmed width of V is (d+1)l0; R has one wide row
and (d+1)log2 S bit rows. All are polynomial in n. For
the variant (10) or (13), the complete scalar bound is

    T [ 2 Ebox(u0 m0,B) + 2 beta_variant + tau_small ],

where u0 is Q167's fixed description width. Every charged
statistical term is negligible even after summing over T,
and the same is required of the ordinary term eta0 at the
indicated sizes. The two outer coefficient rows being switched
are available in the middle; a track being installed or
erased has no selected coefficient. No two ordinary inputs
must share a secret. The track depths and bit reads remain
those of Q167. The Y expansion multiplies width by ell only;
each expanded entry is one of the old bit reads. With the
literal sum bound of Q167 Section 4 the long total still costs
T^(28/5) 2^o(n). All a+b' table terms of K,O cost
(M+T) poly(n) as before, including every lookup of a table bit
and the selected V or C coefficient. No M by T mask, matrix
product (6), scalar carry, l, t, or planted tag opening is
printed. The total is

    2^o(n) [ T^(28/5) + M ] <= 2^(6h/7+o(n)).

This allows the same padding to 2^floor(7h/8) eventually.
All work is bounded poly(N). Conditional on a negligible
remaining gap and Q167's ordinary and upper transfer estimates
this preserves xi0=1/8, alpha=1/65 and eps=1/9360. The
array, routing and shuffle proofs are separate inputs;
the scalar proof alone is not a statement about final words.

**Boundary checks.** When E=0 the high translate in (1)
can still be nonzero. Taking h0=0 in (4) still leaves
r-q xi^tr. Setting r=0 makes the net addition in (6) zero;
that is not a permitted replacement for absorbing an
arbitrary E in (2). For a zero column of Y take all its
shifted bits zero. All bounds are asymptotic with the
common finite conventions of Q167; no selection on an
ordinary challenge enters a genuine generation tape.

**Status.** The short carry, independent ordinary installations
and forward small-ring lift are constructive at the saved
price. Equation (14) uses the literal original law.
For the adapted publisher one can use (10) or (13).
The first missing step is a negligible Boolean bound on (12)
or (9) on its actual programmed inputs, or an alternative
compact use of the ordinary programs avoiding that step.
This is a task to prove, not an additional assumption.
No conclusion for B yet.
