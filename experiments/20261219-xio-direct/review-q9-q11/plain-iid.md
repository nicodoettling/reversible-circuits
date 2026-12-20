# Two calls, one iid matrix, iid errors, no offsets

20 December 2026. **Keep, conditional proof.** [Checkpoint](plain-checkpoint.md).
[December B](../plan.md), N=2^n, rightmost first, same wires,
complete publications and enlarged nonuniform poly(N) sizes.
Use [Q80](../quadratic-blocks.md) Sections 4-5 and the Q82
proposal X_1=X_0+F T. This replaces the four-slot construction
in the checkpoint. There is no separate G, no forced positions,
no offset-dependent matrix, no restriction on the number of
errors per square, no occupancy schedule, and **two** calls
give gain d^2. The reduction is for unrestricted sources, not
a restricted set of input words. The iid publisher below is
a task to construct, not an assumption. No claim to solve it.

The idea is to use the **same** solution coordinate at both
calls. Each call sees only its own iid matrix. Given that one
matrix the solution coordinate can be planted by drawing the
other matrix afterwards. After both switches, the free part of
the coordinate is an ordinary additive mask. Only then is it
used by value. These are three different comparisons.

## 1. Sufficient iid publication task

Use [Q75](../open-cycle.md)'s sizes with b=ceil(h/2), J=2^b.
Let d in (0,1] be an explicit dyadic lower bound, d>=2^(-o(n)).
Take delta=d^2, M=2^ceil(log2(256 J n^2/delta)). For large n set

    k = 2^(2 floor(b/5)),     p=k^(-1/2),
    L = k+k^2+1,             D=L+k,
    h0 = 1-(1-p)^4,          t = p + (1-2p) h0/2.                (P1)

Thus t<=3p and t is exactly dyadic. All matrices and sums below
are binary. Let R(X;u,E)=Xu+E, where X is a single M by D iid
fair matrix, u uniform D-bit and E iid rate t on the M addresses.
There is no other structure in R. Use the Q81 whole-product
interface, with common bank given X,W and independent public
coins, private publication coins per response and a fixed
summed-option cap M^(1-gamma) 2^o(n), some constant gamma>0.
All algorithms have bounded poly(N) cost and are total.

* Draw X and two independent identically distributed openings (u,E),(v,E') as
  above. Set W=R(X;u,E)+R(X;v,E'). Compare publication on
  (0,u,E) and (1,v,E') with gap beta negligible in N. Include
  X,W, **both ordered openings** and bank coins. Each issuer
  gets its own opening, not the other. The exact underlying
  bit tables mu W + R are identical.
* Draw X and uniform Y independently and set W=Y+R(X;v,E')
  for independent (v,E'). At address m let f_(X,m)(Y) be the
  mean sign of the marked publication, averaging this opening,
  bank and response coins. For c(X,m)=E_Y f_(X,m)(Y)(-1)^Y_m
  require E_(X,m) |c(X,m)| >= d, m uniform. This is only an
  average, over iid X and all addresses.

Use just the ordinary [Q8](../sparse-transfer.md) Section 1
binary decision term eta at width k, M samples and rate p,
negligible in N at all enlarged sizes. As in Q80, M and N
are polynomially related to k. The outer ordinary terms are
separate. Programming a masked table R costs eta: use the last
k columns and an ordinary value, adding the first L columns
times an independent known vector and independent Bernoulli(h0/2)
bits. XOR with Bernoulli(p) has exactly rate t. The full X
can be used elsewhere with independent draws. This change
does **not** release the particular opening used to mask.

## 2. Two slots in one attempt

Use Q80's four operands with A iid M by k, same A throughout
an attempt, ordinary stream A s_i+e_i of rate p. At a single
link the four draw positions are distinct by Q75. Put

    F[m] = (a_m, a_m tensor a_m, 0),
    w = (s_4, (s_1+s_2) tensor s_3, 1),
    Y = F w + E_base.

Here Y is the Q75 link value and E_base is Q80's exact four-error
expansion. Do not truncate. In particular E_base(m)=0 whenever
all four errors at m vanish. F need not have full column rank.
The final zero column costs one coordinate and forces w nonzero
even when all original linear seeds vanish.

Once per attempt draw independent uniform T of size L by D
and X_0 of size M by D, both independent of A. Put

    X_1 = X_0 + F T.

For either a in {0,1}, X_a is iid uniform independent of A,T.
A rank defect of T costs at most 2^(L-D)=2^(-k) by the union
bound over nonzero row combinations. Suppress this attempt on
defect, using a fixed empty transcript with ineligible flag.
For the pilot analysis below always analyze the *unconditioned*
matrix law first.

For each link and row, with T full rank, draw u uniformly on
T u=w by a particular solution plus a uniform kernel vector.
Use the same u on both legs. Independently at each address:

* If any base error was proposed, use a fair bit b_0 and
  put D_0=b_0, D_1=b_0+E_base(m). Otherwise put D_0=D_1=0.
* Draw an independent bit e of rate p, and put
  E_0=D_0+e, E_1=D_1+e.

The combined tables

    Y_a = X_a u + E_a,             Y_0+Y_1=Y                    (P2)

are exact on every good-rank tape, with no mark cap. The
identity uses (X_0+X_1)u=F w and cancellation of e. For a fixed
leg a, conditional on A and the four linear seeds, a proposal
occurs independently with probability h0 at each address,
and D_a on a proposal is fair **even given all four errors**.
Thus E_a is iid rate t. This statement does not assert that
the two legs are independent.

Publish ordinary calls at the two legs with independent fresh
uniform W_a and bank coins per leg shared across rows. The
issuer for a leg is not passed T,A or the other matrix.
Use the product of the two signs. All link splitting coins
are local except for the underlying Q75 streams, the common
matrices and the public columns and banks as just specified.

## 3. Exact forward embedding at either leg

For each a in order, first program W_a=Y_a+R(X_a;v,E')
using Section 1. Given the ordinary sample's matrix block,
complete X_a, draw A,T independently and set X_(1-a)=X_a+F T.
This is the actual joint law. All target data in (P2) can be
generated. The fresh v,E' are used only through the response
value in this change. Cost eta. Next switch the response from
(0,u,E_a) to (1,v,E'). Here the full comparison gives both
openings. The following forward construction proves that its
average gap suffices for the entire context.

Given X_a,u,E_a and the marked inputs, draw A and the four
base linear seeds independently. For a supplied bit o of E_a
draw the corresponding four base errors and the mask bit e by
their product masses times the following likelihood:

    four errors all zero:     1_{e=o}
    at least one error:       1/2.

Normalize by t if o=1, by 1-t if o=0. With a proposal force
b_0=o+e+a E_base(m), otherwise use both zero D's. These are
independent local samples conditional on the supplied leg and
the linear seeds; a proposed bit has likelihood 1/2 regardless
of the value of E_base. In particular this gives the joint
compiler distribution of the other leg and every repeated use
of each base stream, not just its individual marginal. It is
only forward sampling of stipulated compiler coins.

On u=0 return a fixed comparison result. Otherwise take a
coordinate i with u_i=1. Generate T with all columns except i
iid uniform and set column i so that T u=w. If rank deficient,
again return a fixed result. Else set X_(1-a)=X_a+F T. This
gives **exactly the right submeasure**, without conditioning
a comparison on either test. For fixed w, any full-rank T
and nonzero u with T u=w have masses

    actual:   2^(-L D) 2^(-k),
    supplied: 2^(-D) 2^(-L(D-1)).

They are equal since D=L+k. The two sides of the comparison
give the same missing masses at either abort. In the actual
good-rank experiment u=0 is impossible since w ends in one.
Suppressed attempts have identical output. This proves cost
beta per argument change. Without the extra zero column, w=0
would be possible; then u=0 costs at most 2^(-k) extra per
change for a [0,1] test, by uniformity on the kernel.

Use the supplied W_a, bank coins and program at this leg,
the other leg's actual (P2) and the correct previous regime
if that leg was already switched. Reuse A,T,X_0,X_1 globally,
and the four base draws everywhere in their original positions
(public streams, repeated names and both incident mask links).
Generate all other local splits with their actual operands;
earlier fully switched links can use their Y-only rule below.
Use the supplied W_a and bank coins in every other row of the
same call. Draw pilot estimates, the other attempts and all
remaining compiler coins by the prescribed algorithms. The
test may include source words, schedule, selection and scores.
No step fixes a particular eligible matrix or guard value.
Neither the ordinary programming comparison nor a later mask
comparison gets an opening of its ordinary decision sample.

## 4. One ordinary change after both switches

At this point u and e are used only through the two target
tables. Fix good T temporarily and choose a deterministic
basis K of its kernel as D by k columns and a right inverse
J_T of size D by L. The matrix [K | J_T] is invertible: apply
T to a linear relation first, then use independence of K.
In (P2) put u=J_T w+K z, z uniform. Then

    Y_a = X_a J_T w + D_a + (X_0 K z + e),   a=0,1.             (P3)

Both occurrences of the parenthesis are identical, since
T K=0. Draw A,T independently of an ordinary width-k challenge
(B,b'). On good rank take a fresh iid M by L matrix U and set

    X_0 = [B | U] [K | J_T]^(-1),     X_1 = X_0 + F T.

Thus X_0 is iid uniform given A,T and X_0 K=B. Generate all
other uses of this pair on these actual matrices. Use b' in
both places in (P3), drawing neither z nor e separately.
This is the actual law for an ordinary sample and a uniform
split of the true Y for a uniform sample. On rank failure the
transcript is suppressed either way. Cost eta. In particular
the extra information from the *other* matrix does not require
a decision premise given some additional function of z.

The resulting simulation given Y and the setup is just one
uniform split followed by two independently drawn marked
openings with their programmed W's and fresh bank coins.
Summing the changes, the cost per link in an actual row is

    a_link <= 3 eta + 2 beta                                      (P4)

in the ideal laws. All honest sampling above uses bounded
fair bits and public finite matrix operations. The 32-point
conditional law in Section 3 can be implemented in the proof
to TV <=2^(-n^2) per draw by cumulative rounding on n^2+5
bits. The extra charge in the full proof is at most
poly(N) 2^(-n^2), by coupling until first mismatch.
No search over openings is needed.

## 5. Absolute gain before rank suppression

At fixed matrices, average a uniform link table Y and its
uniform split. Its two components are then independent uniform
tables (not at fixed Y). Independent marked calls and the
product of signs give the singleton coefficient

    c(X_0,m) c(X_1,m).

Given A, let V be the space of M by D matrices with every
column in im F. Before rank suppression, F T is uniform on V,
independently of X_0. Conditional on the coset X_0+V, X_0
and X_1 are therefore iid uniform on it. This statement does
not fix T, and does not require F injective. For a uniform m,

    E |c(X_0,m) c(X_1,m)|
      = E_(A,coset,m) (E_(X in coset) |c(X,m)|)^2
      >= (E_(X,m) |c(X,m)|)^2 >= d^2.

The outer average of the inner mean uses an iid matrix X.
Absolute values are **inside** the square, so the two signs
need not agree. The pilot estimates the coefficient of the
actual product, not the two absolute values.

Apply Q80's pilot argument with delta=d^2 to the unconditioned
law, using simulated splits. To be explicit, at least delta/4
of the matrix draws have at least delta/4 of their addresses
at or above delta/2 in absolute coefficient. Good estimation then
retains these. Deduct 2^(-k) for suppression and the estimation
tail before using the per-attempt lower bound delta/8. This
still holds for all large n; no increase of the attempt count
is needed. No independent-coset assertion on the good-rank
law was made.

In Q80 Section 5 replace its a_star by

    8 F_calls K_trials a_link + (5 T_letters V_names
                                 + 8 F_calls K_trials) eta,

using subscripts to distinguish the Q75 counts from our
matrices. Keep the remaining Q80 losses. After all links of
the changed row are simulated, private base streams occur only
through Y. Replace them by value as in Q80, drawing A from
the ordinary comparison, then T,X_0,X_1 and the pilots. Couple
the parity laws before programming downstream columns. The
same group of matrices is used on all eight links, but the
uniform split and both marked draws are independent per link
given those matrices and its table. Thus the product mean is
the common function needed by the even-power score. Use Q80
for the q probes and coverage, selecting and verifying only
at the prescribed stages. This preserves the same exact taped
fallback, physical and outer terms and the scalar saving
xi<gamma/2. All multiplicities are polynomial in N; the
two copies and product conversion cost constant factors.

## 6. Printed size and a support-free gain check

There is no need to change the iid experiment to a sparse
promise. For an **unprotected** exact-on-good-tapes evaluator
use a fixed array of ceil(16 M p) binary addresses, each with
an enable bit. Store the positions of E in order; on overflow
use a fixed dummy. Each position compares to the current
address by a balanced AND of O(n) equality bits and the
enable. Each address digit or its complement is a global
option; the stored digit selects the alternative. By the
five-state product rule the cost of this balanced AND is
poly(n), including all copies and alternatives. XOR these
whole equality products with the D selected column bits of X
and the selected bit of W using controlled double
transpositions as in Q80. The price is

    (D+M p) poly(n) = M^(4/5+o(1)).

There is no bank table indexed by a stored sparse address.
For one opening the overflow probability is at most
(3 exp(1)/16)^ceil(16 M p) by the subset bound. The true
values agree identically in the comparison *before* dummies;
this is not a comparison of the printed programs. More
generally k=M^(a+o(1)) rounded to a power of four for any
fixed 0<a<1/2 works, giving exponent max(2a,1-a/2), minimized
at 2/5 for a. This optimization concerns this literal array.

Even a separate utility proof need not use the true sparse
bits directly. In the marked experiment the reference sign
of W_m+(Xv)_m differs from the true sign only when E'_m=1.
Hence the absolute average coefficient using that proxy
changes by at most 2t, for **any** publisher, by the triangle
inequality on the same samples. Equivalently, measure the
proxy correlation in a draw of independent X,v,E' and independent
uniform W. This follows by translation of uniform Y, not
by an ordinary decision comparison with its seed. A proxy
gain >=2d for d<=1/2 suffices eventually since t=2^(-Omega(n)).
The actual argument comparison must still include the ordered
openings with their errors. Discarding those inputs in a
utility calculation does not justify discarding the comparison.

**Verdict.** No offsets or conditioned sparse lists remain in
either the iid task or its proof. Only the displayed comparison
and gain for a short issuer together would finish this route.
The printed equality list and the linear proxy are not protected
issuers. Neither the matrix completion in Section 3 nor the
value-only change in Section 4 is used to infer private data
from any ordinary sample.
