# Rounded votes: comparing only rare offers with detectable coherence

20 December 2026. [Midpoint](rounded-votes-checkpoint.md),
[Q92](../rounded-offset.md), [compact pad](rounded-offset.md),
[December B](../plan.md). **New sufficient construction task for
general inputs; not a full issuer.** No restriction on the Boolean
source, no premise about proposals, no identification of any
undisclosed parameters. All scores below use the issuing algorithm's
own supplied numerical values. All comparison simulations use the
two supplied keys. No external result beyond the ordinary raw
comparison already used in Q92 is required.

The [earlier rare-offer result](../binary-route/rounded-offset.md)
allows a constant fractional comparison margin for rather precise
phase estimates. Here the margin requirement is stronger but the
estimate requirement disappears. A candidate may have **zero mean
signed accuracy**, with only correlations between errors at
different keys and different addresses. It may earn those
correlations separately on many blocks with unrelated signs,
permutations and strengths. It can be blank almost always. The
printed price depends on the conditional squared correlation, not
the inverse probability of getting an offer. The reduction enters
and leaves the counter calculation directly at Q92, without Q91.

## 1. Quantitative statement

Use Q92 n,h,L,d,q=2^ell and the full support of (92.1). Write
chi(z)=exp(2 pi i z/q), cut_b for the first b bits, g_b=q/2^b.
All residue equations are modulo q. For the output Q92 instance
use b_out=6 n^2, allowed eventually. For the offer use

    t=ceil(n^(3/2)),    R=2 ceil(log2(n+2)),   D_i=4^i d,
    H_i=q 2^(-4 n^2+4 t i)      (0<=i<=R+1),
    D=D_(R+1),          b_in=2 n^2,            g=g_b_in.

Thus D=poly(n), H_i are powers of two dividing q eventually,
H_(R+1)/g<=2^(-n^2) and g_b_out/H_0=2^(-2 n^2). Use the
Q92 ordinary d-dimensional comparison and its same family at
dimension D, with the usual enlarged nonuniform poly(N) sizes
and negligible-in-N gaps. The latter use is only for the
mode-zero activation flag in Section 3. Equivalently give its
independent-public-column activation bound directly and omit
this use. The dimension D at the offer can also be increased
to a prescribed large n^C by increasing the last lift's free
width and using the same full-column-rank estimate.

At dimension D draw exactly

    A uniform L by D, v0,v1 iid uniform, U=cut_b_in(A(v1-v0)).

Allow arbitrary bounded public preprocessing of A,U and public
coins, including independent reference calls. On (A,U,c,v_c)
generate a sign program B_l in {-1,1}, or blank. A sign means
(-1)^bit. Use the fixed public input convention of Q92; only
the parameters of the *one* mode are issuer inputs. The following
fitting rule is part of the algorithm.

* Partition the L addresses into public blocks B. In each block
  have a public menu of unit complex arrays h_j(l), including
  possibly just 1. Examples and the literal price are below.
  Compute a dyadic approximation Z_l to
  chi((A v_c)_l-c g U_l) from its first n^2 residue bits. Use
  error <=16 2^(-n^2) and norm <=1. Approximate the unit menu
  entries similarly by common dyadics hhat_j. Compute

      c_Bj = avg_{l in B} Z_l B_l conjugate(hhat_j(l)),
      j_B  = first maximizer of |c_Bj|^2,
      E    = sum_B (|B|/L) |c_B,j_B|^2.                         (1)

  Use equal dyadic block sizes, or bounded rational arithmetic
  with final dyadic rounding of the weights at precision 2 n^2.
  Different dyadic sizes per block also work. Print only on
  E>=eta, allowing further rejection. The accepted record gives
  B, the selections and the weights for the following reading:

      W_l=c_B,j_B B_l hhat_(j_B)(l)       (l in B).              (2)

  The maximum and threshold tests use the given dyadics with
  fixed ties. They are never performed on a second private key.
  Include any other released data in the comparison. A rejected
  offer is one blank. All operations are total and bounded poly(N).

Let p be the mode-zero activation probability on the above draw,
with known lower bound p>=s>=N^(-O(1)). Take fixed 0<gamma<1 so the scheduled cost
of (2), including each bit of the selected data and all program
copies, is <=L^(1-gamma) 2^o(n). Require eta in (0,1] explicit,
eta>=L^(-gamma/128). Define

    m=ceil(2^14/eta),    T=ceil(8/s),   B0=ceil(N^4/s),
    K0=least power of two >=2^40/(1/4)^2,    C1=2^100 K0^2.

The open comparison target is on the **single marked record**
at this same draw, giving A,U,v0,v1 and the public bank and
tapes to the test:

    beta <= 1/(128 C1 m T).                                     (3)

This is a fixed constant times s eta. No bound on a raw
unfiltered transcript or a conditional gap at any fixed matrix.
The numerical constants are conservative. Sections 2-6 prove
the transfer. It is not assumed that an offer achieving both
p and (3) exists.

## 2. What is proved directly about offers

**Statistical fit.** When v0 has an odd coordinate, each A_l v0
is uniform marginally. In the two modes the arguments used to
make Z_l differ by less than g, always. The two *entire* arrays
of n^2-bit tags are equal except with probability

    epsilon_tag <= 2^(-D) + L (2 g+2) / (q/2^(n^2)).             (4)

Use the two boundary strips modulo the cell size and a union
bound. No conditioning on the program or acceptance. Thus
appending these fits to an already compared *unfiltered*
proposal costs at most its gap plus (4): in the proof use v0's
tags on both sides. More usefully, (3) can just be proved on
the marked records, even if raw proposals differ elsewhere.

One unconditional comparison construction is to generate all
candidate controls from the common bank, the computed tag array
and fresh coins only, with the same rule in both modes. This
can include arbitrary optimization on these given labels,
postselection and generation of a different whole program for
each block. Its full marked gap is <=epsilon_tag by identical
coins, regardless of acceptance. In particular **all** the
following public template choices can use B_l=1 and this rule.
For this implementation the only open bound is the mass passing
(1); no comparison problem remains. There is no claim of such
mass merely from the size of a menu.

**Utility of (2).** If z_l is any true argument within g of the
one used in (1), then, deterministically on every retained offer,

    avg_l W_l conjugate(chi(z_l)) = E + O(2^(-n^2)),
    avg_l |W_l|^2                 = E + O(2^(-n^2)).              (5)

Indeed substitution gives exactly sum |B| |c_B,j_B|^2/L with
Z_l in place of chi(z_l), and the other identity uses the
unit norms. This is a first and second moment identity with
the **same** main term, not an assumption of independent votes.
In particular eta squared is not the accuracy parameter paid
again in the amplifier.

**Cross-key example.** Generate a fresh public r and a sign array
D_l on the same A,U by any ordinary generation on r. Store
h(l)=chi(A_l r) D_l, with the stated precision. A candidate
on v0 can be scored by

    avg_{l in B} [chi(A_l v0) B_l]
                    conjugate([chi(A_(pi l) r) D_(pi l)]).

Up to rounding this is (1) with menu h(pi l). Its squared
modulus averages products over two addresses in B; it is a
four-entry statistic on two keys. The keys' absolute phases
of error can disagree completely, and both individual signed
means can vanish. If the two error arrays are proportional
within a block after a permutation then its contribution is
the full block weight, independently of the direction of that
proportionality. The reference tape is public and regenerated
before the one challenged call. No comparison for the generation
of D is needed. The comparison of B itself is not deduced from
correlation.

**Schedules.** An arbitrary list of permutations, regroupings
or unrelated templates per block works if the sum of list
sizes fits the price: gate each public table value (including
membership) by its one private selection bit and XOR. Precompute
one truth column for each scheduled public bit, not a private
copy of an entire column. Also one can allow **all** XOR shifts
separately on each block of length >=L^omega, fixed omega>0,
for price <=L^(1-omega/16) 2^o(n) per common template. On a
2^a block apply [Q95 Section 2](../row-certificates.md)'s
truncation to F(x+y), F any bit of its public template, x
the block address and y the chosen private shift. Each collected
x predicate is a single public input, each y predicate a single
private option. The <=2^(15a/16) exception tests on x+y use
poly(n) letters with fixed bit positions and private constants.
Sum over blocks with membership guards. Equivalently use
[the fixed-cover lemma](../binary-route/lookups.md) for a
3a/4 exponent. Arbitrary permutations of the common coordinate
order before such shifts cost only public reindexing. A private
choice of permutation does not change the instruction schedule.
Use any smaller gamma covering all costs. The polynomially many
bits per weight and phase do not affect that exponent.

## 3. Warm-up: sample a public bank by a pilot, not by the user

Build the input to [Q56](../counter-bit.md) at dimension D_R.
Call the public matrix and column A0,y, private input u,a.
For utility A0,y,u,a are independent uniform. For comparison
y=A0 theta+e with e in H_R-boxes, inputs (u,0),(u-theta,1).
A box has half-open signed integer endpoints as in Q55.

For each of m independent repetitions, perform up to T independent
**public** attempts. Each has an XOR row permutation P, fair bit f,
uniform sign sigma, k=(-1)^f, independent uniform S of size
3D_R by D_R, X of size L by 3D_R, D-column rho and independent
H_(R+1)-box column h0. Set

    C=[Id;S],   A=[P A0-X S | X],     A C=P A0,
    Y=sigma k P y+A rho+h0,           U=cut_b_in(-Y).

Generate the offer's public bank. Pilot once with a fresh
independent uniform key in **mode zero** and fresh issuer coins.
Keep the first bank with a nonblank pilot, retaining none of the
pilot's private program choices for the actual reading. On
exhaustion output the zero vector for this repetition. All
public decisions and even the pilot tapes may be included in
comparison. They are independent of the private call input.

At the chosen bank try up to B0 private calls from scratch, with
independent uniform D-columns V and fresh coins:

    c=a XOR f,        v=sigma C u + V - c rho.

Print only the first active offer and **its** V; no index or
failed private calls. Use a fixed zero record on exhaustion.
All positions are padded. The signed argument in (5) can be
z'=A v+c Y because -Y and g U differ by less than g. At the
renamed row P l write

    z=(A0 u+a y)_l,     d0=(A V)_(P l) - f sigma y_l.
    z'_(P l) = sigma z + d0 + c h0_(P l).

Use W_(P l) chi(-d0) if sigma=1, and its **complex conjugate**
if sigma=-1. Return the sign of the imaginary part of the
sum over m repetitions, ties fixed. This is one bit.

**Pilot probability.** At uniform A and independent uniform U
the mean mode-zero activation pbar is >=s/2 eventually. Under
(92.1), v1-v0 is independent of v0. Add independent ordinary
2^(n^2)-box errors to its response before cutting; the cut
changes with probability <=2^(-D)+L(2^(n^2)+2)/g. Apply the
ordinary comparison of Q92 Section 2 at D to the resulting
whole column and matrix, sampling v0, the public bank and the
flag normally. No comparison with the numerical direction
supplied is used for this claim. This is the only activation
transfer; in particular mode one may have quite different
activation rates at individual banks.

## 4. Conditional utility of the warm-up

At fixed A,Y and public offer bank let p_c denote activation
under a uniform mode-c key. At fixed parent data, f,sigma,P and
lift, each private v is uniform by V, even for fixed u. The
first active record thus has the single active law with mass
1-(1-p_c)^B0, using zero if none. The pilot has separate coins.
Divide the corrected trial by chi(z). Except for a rotation of
norm error <=2 pi H_(R+1)/q, what remains is

    W_(P l) conjugate(chi(z'_(P l)))     or its conjugate.

In particular its conditional mean no longer depends on u.

At **fresh independent uniform** A,Y, the public offer data,
pilot and c-law of the reading, before this final conjugation
and row selection, are independent of P,sigma, and c is fair
for either a. Averaging over P gives (5) and the two signs
remove any imaginary remainder. Let

    mu = E[p_0 (1/2) sum_c E(E_selected | bank,c)] / pbar,

where E_selected is the energy of the private winner, zero on
exhaustion, and the outer average uses these fresh uniform data.
Then mu<=1 and

    mu >= (eta/2) [1 - 1/((B0+1) pbar)].

Use only c=0 and p_0(1-p_0)^B0<=1/(B0+1). Both the expected
single-attempt divided vector (zero on pilot failure) and the
expected squared norm are pbar mu up to negligible rounding
and rotation errors.

**Conditioning check.** The T public attempts are independent
given A0,y, not unconditionally. For each of the pilot probability,
pilot-weighted divided mean and pilot-weighted second moment,
the conditional expectation at a uniform A0,y differs from
the preceding global value in L1 by a negligible amount. Indeed
fix P,f,sigma,h0 and apply [Q54 Section 2](../counter-product.md)
to the uniform base [P A0 | sigma k P y+h0]. Its lift is [A | Y]
by the displayed formulas. The projections back use C and
(-rho;1). Two such projections together have full column rank
mod two except with probability <=2^(1-2D_R): after elimination
the residual is a uniform 3D_R by (D_R+1) binary matrix. A unit
minor gives surjectivity mod q. For a centered observable of
the base, the squared L2 norm of averaging it over projections
at a fixed uniform lift is at most that exceptional probability
times its second moment, by expanding two copies. Transposing
the conditional averaging operator gives the same bound in the
direction used here. The bounded lift observables integrate out
pilot and private choices after dropping the tiny rotation.
Average back by Jensen. This works at each fixed l,a. There
is no comparison conditional on a successful lift.

For pilot probability p and weighted value z0, taking the first
success replaces z0 by z0 sum_{j<T}(1-p)^j. On [0,1] the sum is
bounded by T and its slope by T^2, so the same L1 statements
survive the polynomial attempt cap. Write

    nu = (1-(1-pbar)^T) mu >= eta/4   eventually.

Consequently the mean output vector divided by chi(z), given
the parent, is within negligible L1 error of nu; the unconditional
second moment is nu+negligible. This calculation is before
conditioning on the released preprocessing. The m trials are
independent conditional on the parent. Thus the mean absolute
error of their average from nu chi(z) is at most

    sqrt((nu+negl(N))/m) + negl(N).

At an odd-entry u, z is uniform in the original experiment,
so E |Im chi(z)| >=(1-2^(-D_R))/2 unconditionally by the mean
square. On a sign mistake the absolute sine is at most the
vector error divided by nu, including ties. With the stated m
the sine correlation is therefore >1/4 eventually. The argument
does not assume that selected rows, blocks or address errors
are independent.

## 5. Whole comparison: paying T, not T times B0

Telescope one repetition, then sum over the T possible selected
public attempts. For the one attempt under consideration use
the Q56 parent comparison data A0,theta,e,u. Suppress address
permutations in vector notation except on public columns. Define

    theta' = sigma k C theta + rho,
    v0 = sigma C u + V - sigma f C theta,     v1=v0-theta'.

For private parent (u-a theta,a), v is exactly v_(a XOR f).
Moreover

    Y=A theta' + sigma k P e + h0.

Temporarily use U*=cut_b_in(A(v1-v0)) for the offer bank and
**all** uses of this attempt's cut, including pilot, fits, and
all retries. The pair difference does not depend on V. Its
marginal before selection is independent uniform given A, so
the cost per side is at most

    eps = 2^(-D) + L (4 H_(R+1)+4)/g.

This is the unconditional boundary bound for the one attempt.
One can first switch all T cuts under a union bound, using
neutral data for each. The displayed operation does not
reveal a direction to an issuer. It uses only the supplied
data of the proof comparison.

**One-attempt embedding.** Given A,U*,v0,v1, the public bank
and one marked offer, draw P,f,sigma,S,theta,e,u independently
as prescribed. Set

    A0=P^(-1) A C,        X=last 3D_R columns of A,
    rho=v0-v1-sigma k C theta,
    V=v0-sigma C u+sigma f C theta.

Draw h0, construct the actual Y, and use U* for the modified
bank. These are inverse changes of fresh uniforms, so give the
entire correct joint law: at fixed S,P the original map from
(A0,X) to A is bijective, and rho,V made the two v's independent
uniform at fixed earlier variables. The observer can generate
all other repetitions on their appropriate sides and other
public attempts on this parent, including all shared controls.
The originally supplied V for this particular trial is computed
the same way on either marked input. No call sees the proof
variables except through its own stated inputs.

**Winner identity.** At fixed parent, public attempt and bank
before the pilot, condition also on the outside context as
needed. Each private attempt has activation p_c (uniform V),
independent of the pilot given this information. For a fixed
successful pilot tape and outside test let a_c be its one-call
acceptance on active results, zero on blank, including V on
active results. Write H_c for the acceptance on the actual
B0-capped private winner with its V. The test only sees this
winner or the fixed blank, not the unsuccessful private tapes.
For each c, including p_c=0,

    |p_c H_c - a_c| <= p_c (1-p_c)^B0 <= 1/(B0+1).

Indeed the conditional winner on success has the one-active
law. Thus the contribution conditional on this being the
first *possible* public success, still weighted by the
probability of the pilot's success, is

    p_0 (H_0-H_1)
       = (a_0-a_1) - (p_0-p_1) H_1 + error,    |error|<=2/(B0+1).   (6)

Here H_c denotes an acceptance, not the box widths in Section 1.
The orientation reverses if f=1. These are quantities in an
identity, not probabilities the algorithm has to compute.

Each difference on the right of (6), averaged, costs one
ordinary marked comparison (3). For the first use the supplied
active result with reconstructed V, returning zero on blank.
For the second use its active flag times an independent actual
c=1 winner test on this bank (generate it with fresh private V
using the known parent numerical data). The sign for f=1 is
implemented by complementing a test, not by disclosing c.
Gate both tests by failure of the earlier public pilots; all
those attempts and the outside context are independently
regenerable in the embedding. Private retries for H_1 do not
use the supplied offer's coins.

There is a small conditioning detail if the public pilot tape
is present. In the two tests sample the current successful
pilot conditionally by trying B0 independent pilots on this
public bank, using a fixed default on failure. Use the same
conditional kernel for both tests. Integrate (6) first over
that kernel: its left side differs from the desired successful
pilot integral by <=2 p_0 (1-p_0)^B0 <=2/(B0+1), since only
the left side has to match the true conditional experiment.
This also covers p_0=0. One does not divide a computational
gap by a possibly very small bank-specific p_0. Other public
tapes need no conditional generation; an earlier success
simply zeros this contribution. Public exhaustion is common.

The total warm-up comparison, including the full preprocessing,
is at most

    m T (2 beta + 4/(B0+1) + 2 eps) <= 1/(16 C1)                (7)

eventually. In particular T/(B0+1)=O(N^(-4)), m=O(N) and all
additional simulations have bounded poly(N) size. This is a
first-success argument under a shared bank. A union bound on
B0 private comparisons would not give (7).

## 6. Return to Q92, including its top-bit utility

Use the internal [Q56 Sections 2-3](../counter-bit.md) recursion,
with [Q55 Sections 4-7](../counter-recursion.md) and [Q54](
../counter-product.md), at our single q, with R levels and the
warm-up as the last call. Its required sine gain and starting
gap are exactly Sections 4-5. For clarity the scale checks are:

* Each 2^j with j<t divides H_(i+1), so the ordinary projected
  column is uniform after the fresh smudge; H_(i+1)/H_i=2^(4t).
  The translated-box loss is <=L 2^(-3t) per trial, the
  wrap cost O(2^(-t)), and the rotation loss <=2 pi H_R/q.
* The rank terms <=2^(1-2D_i) times polynomial factors fit
  2^(-t/2), since d>=n^3. There are polynomially many trials
  per internal node. Warm-up banks are independent between
  descendants as required by Q54; they can be reused across
  private calls under the same public preparation. The warm-up
  test bound already includes those public preparations.
* Thus Q56 gives b_parent<=C1(b_child^2+Q^(-1/2)+2^(-t/2))
  and the alternative linear polynomial loss. For each desired
  decay power c use the deepest ceil(log2((c+4)n)) levels with
  a_j=2^(-2^j)/(4 C1), Q_j=ceil((4 C1/a_j)^2). The bound starts
  below a_0, the three terms fit a_j by induction, and the sum
  of log Q_j is O_c(n). The remaining linear losses multiply
  to 2^O(log^2 n). As in Q55 this only enlarges tests within
  poly(N). The resulting root comparison is negligible in N.

We have a sign F with uniform A,y,u,a sine correlation >=1/4,
and root comparison on y=A theta+H_0-box noise for inputs
(u,0),(u-theta,1). To get Q92 at dimension d, take its given
A,U_out, choose a public fair bit f, k=(-1)^f, an independent
H_0-box column h and an independent uniform d-column R0. Put

    y = -k g_b_out U_out + h.

Issue F with private key x_c+R0 and bit c XOR f. At address l
multiply the sign by a fresh random sign of mean within o(1) of

    cos(2 pi ((A R0)_l + f y_l)/q).

This last correction can be a single shared public bit per
address. It depends only on the indicated public data and fresh
independent coins. Shared coins here are part of public generation
and the complete comparison, as in Q91. If desired precompute
this whole column once per block for the scalar assembly.

**Comparison.** With theta=k(x0-x1), y differs from A theta+h
by at most g_b_out per coordinate. Replace by fresh ordinary
H_0-box noise at cost <=L g_b_out/H_0 per side, retaining the
original h by subtraction (totalize the representation off its
box). Given the root comparison data A,theta,e,u choose f,R0
independently, set x_f=u-R0, x_(1-f)=u-theta-R0, compute U_out,
and reconstruct h. These x's are exactly the independent pair.
For f=1 the root call is reversed. Generate all other fields,
including the cosine bit, by the same map. This gives negligible
gap for the entire Q92 program with both keys supplied.

**Utility.** At c=0 use the ordinary comparison exactly as in
Section 3 at dimension d to replace U_out by independent uniform:
x0 and x1-x0 were independent, and the only statistic here
requires x0, not x1. The pre-cut box error is negligible even at
b_out. Now y is uniform independent of A,f since H_0 is a multiple
of g_b_out. Also u=x0+R0 and R0 are independent. At fixed A,y,u,f
and an odd-entry row, z=A_l x0 is uniform by R0; the root output
depends on u but not on R0 separately. Writing w=A_l u+f y_l,
the exact grid average is

    avg_z (-1)^top(z) cos(2 pi (w-z)/q)
       = (2/q) cos(2 pi w/q) + (2/q) cot(pi/q) sin(2 pi w/q).

Sum the first half geometric progression and subtract its
translate. Losing O(2^(-d)) for the other rows, Q56's sine
gain gives mean correctness sign >=1/8 eventually with e.g.
cosine rounding error <=1/128. This delivers the actual Q92
top-bit interface, not just a comparison at a different task.

## 7. Physical price and remaining step

Use dyadic unit vectors approximated inward to the stated
precision. For instance truncate angles to n^2 bits, use rational
arctangent series for pi (fixed arguments bounded away from 1)
and Taylor sums on a bounded interval with O(n^2) terms and guard
bits, then shrink and round inward. The generation calculations
are bounded poly(N) with polynomial bit precision. For the
warm-up at evaluation one can truncate d0 to O(log m+n)
leading bits and implement the rotation to negligible or
o(eta) error: **do not** tabulate a privately addressed phase
at exponential cost. One explicit choice is one dyadic unit
vector per binary digit's fixed angle, selecting its factor
or 1, and multiplying the O(poly(n)) complex factors by a
balanced product tree, with polynomially many bits even for
the exact products of the dyadics. Taking n^2 leading bits
and O(n^2) fractional bits per factor suffices by telescoping
products of norm <=1. Depth O(log^2 n) by carry-save arithmetic,
including computation of A V on the requested row. The same
method works for all quantities needed in generation. Round
ties and zero sums by a fixed rule.

Sum m signed fixed-width imaginary parts by three-to-two
carry-save reduction, then parallel carries, including enough
sign-extension and guard bits. At most 2 log2 m+O(1) stages
of <=12 Boolean layers suffice. Depth above the offer bits is
<=24 log2 m+O(log^2 n). By the whole-product five-state rule
(identity or fixed 5-cycle, rightmost acts first) price with
all copies and inverses is at most

    2^o(n) m^64 L^(1-gamma) <= 2^o(n) L^(1-gamma/2).

All discarded pilots and private attempts cost generation only.
Only one public bank per repetition supplies the scheduled bits;
pad defaults and unused slots. The R internal levels add
2^O(log^2 n) calls and 2^o(n) unfolding overhead with polynomial
arithmetic width as in Q55. Schedules are fixed over all private
users, the public rows are charged per scheduled bit in Q92,
and all loops have bounded poly(N) generation, including rejection
and every comparison simulation. Public control tables need not
be short standalone programs: Q92 charges their actual bit scans.
For the Q92 scalar replacement regenerate independent public
tapes on every other block and use the supplied tape at the
selected block; at the raw change recompute public preprocessing
from the replaced U by that same algorithm. There is no private
selection of a public bank at that stage. Thus the original Q92
cost with fixed slack, or the compact-pad variant for uniform
parameter families, applies with any fixed saving below gamma/2
at the issuer. Honest verification, fixed fallback and the
outer handoffs are separate as in Q92.

## 8. Simpler top-only route for negligible marked gap

There is a direct alternative to Sections 3-7. It needs no
dimension lift or counter lemma and permits rare correlations
with the literal signs, not their first harmonics. Use the
[compact-pad one-block construction](rounded-offset.md) with
L=J, including its parameter rescaling when needed. Use b=2 n^2
at that internal scale. Take real sign templates and replace
Z_l by the local sign (-1)^top((A v_c)_l-c g U_l). On each
block take the best absolute correlation and orient by its sign.
Retain only when the weighted average of these absolute values
is >=delta, delta>=2^(-o(n)) known. This is now a bit program;
its choices and every printed field must have negligible
**marked** gap. Template-only fitting on the one tag vector
still has statistical comparison by (4). Assume as a target for
construction mode-zero acceptance >=s in the actual (92.1)
law, not on independent public columns.

Generate ceil(8/s) independent full one-block records, including
raw data, offset, uniform XOR renaming and a fresh public pilot
as in Section 3 on the actual A,U of each record. Take the first
passing pilot. For each real source row take the first active
among B0 fresh uniform x trials in that bank and print only
its selected program and K=alpha_i-x. Use an independent fair
output on failure, including no pilot. In particular no rejection
history, unselected key or tag table is printed.

The pilot succeeds on a single record with probability p on
the nose: conditional on the old raw tape the presented A is
uniform, independent of the block displacement and of the
renaming. For any one user at that bank the per-attempt joint
probability of pilot success and private exhaustion, averaged
over the bank, is E[p_0(1-p_0)^B0]<=1/(B0+1). The total loss
is at most ceil(8/s)/(B0+1). The original address is uniformly
renamed even after selection, since the decision uses only
the presented data and fresh coins. Thus every selected user's
mean sign at each original address is >=delta before the raw
operand error. Charge raw threshold crossings by a union over
all ceil(8/s) B0 potential trials at the given row and address
using nu* of the compact-pad review, never a conditional uniformity
claim for the winner. The final per-address gain is >=delta/2
eventually. Independent whole-record repetitions, majority and
verification cost 2^o(n) and the two honest fallback terms as
in Q92. The caps affect generation but not printed length.

For comparison it is convenient to preallocate even discarded
records. Switch **all** potential offers at the selected source
row in one record using B0 marked comparisons. For a fixed trial
the supplied v0,v1 set x=v0 and the common displacement b'=v1-v0.
Regenerate the entire honest joint context by the compact-pad
bijection, including the pilot, using that same b' at other
trials. No successful outcome is imposed in the comparison.
Now for the whole row change variables simultaneously to

    b0=b'+alpha_i,       x'_j=x_j+b'      (every potential j).

This is a product-law bijection at fixed original data. For
whichever j wins, K=b0-x'_j. Its mode-one fitting rule uses
only x'_j and the public cut. Replace the cut in all uses,
including the pilot and blank decisions, by (92.4) once, at
cost J kappa*. The same cut suffices for every retry. The
remaining map is total on the raw comparison, with no selected
alpha_i needed. Use the compact-pad statistical changes and
ordinary raw switch, and reverse. Relative to the one-block
bound in that review replace beta by B0 beta and multiply the
record bound by ceil(8/s). All these factors are polynomial in N,
so negligible marked gap suffices even for very rare offers.

**Boundary.** The gap allowance in Sections 1-7 is proportional to the
*active energy scale* s eta. It does not allow paying every
activation as a comparison error. For the statistical tag-only
construction (4) proves the comparison outright but I have not
proved the needed probability of active fits. For the broader
key-using construction it remains to meet that probability and
(3) together. No positive score for an arbitrary bank or
independent reference call is inferred from the calibration
identity. The advance is the general rare, phase-insensitive,
blockwise correlation transfer with a single charged comparison
per selected offer up to the factor in (7), not a full solution
of December B.
