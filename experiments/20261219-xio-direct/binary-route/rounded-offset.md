# Rare accepted phase shares: a relative threshold

20 December 2026. [Checkpoint](rounded-offset-checkpoint.md).
[December B](../plan.md), [Q92](../rounded-offset.md),
[mode-free Q91 transfer](unit-phase.md). **Keep: proved conditional
issuer transformation.** No new security premise. This is a
different threshold for a concrete short-share construction. I do
not yet have the unrestricted proposal used at the bottom.

The two useful freedoms together are:

* Success may have probability as small as any inverse power of N.
  Generation retries, but the **printed** price is one proposal per
  share, with a polynomial factor in n, not the reciprocal probability.
* On the marked record (blank on rejection) the comparison gap
  need only be smaller than the larger activation probability by
  **any fixed fractional margin**. This is computational gap, not
  a required common part in statistical distance. In exchange the
  successful program estimates a constant number of phase bits.

The two ingredients are a shared bank allowing short private
resampling, and an integer sum of fair bits masked by incomplete
information in independent share records. The latter is not a
majority of revealed keys. The fair bits are not themselves printed.

## 1. Precise sufficient proposal

Use the Q92 dyadic parameters n,h,I,J,L,q,ell with b=2 n^2 and
g=q/2^b. We will apply Sections 3-4 of [unit phase](unit-phase.md)
on L rows at a time; let D=4^(R+1)d be the last Q56 dimension
there, R=2 ceil(log2(n+2)), d the original Q91 dimension. Use
the Q92 proposal at a larger polynomial dimension D'=n^c,
c fixed sufficiently large that D'>=4D. Write k=D'-D.
All sums of field-sized data here are in Z/q, not a prime field.
Use rightmost-first whole five-state products.

For specificity take the Q56 constants at tau=1/4:

    K0 = least power of two >=2^40/tau^2,  C1=2^100 K0^2,
    a0 = 1/(16 C1).

Fix a rational 0<lambda<=1 and a fixed integer

    H >= 2^14/(lambda a0^2).

These are large **constants**. Draw A' uniform L by D', v0,v1
independently uniform, W=cut(A'(v1-v0)). A call receives just
A',W,c,v_c for its own bit c. It issues a blank, or a program
for an estimate in turns at each row of

    (A' v_c - c g W)/q.                                         (1)

Use e.g. ceil(log2(16384 H)) fractional bits. Require that on
every retained record the mean circular absolute error over the
L rows is <=1/(2048 H) at the **actual supplied input**.
The issuer itself can check this on the known values, blanking
unsuitable proposals. It can require the same check off the
comparison law. Always compare *after* this check. There is
no requirement on a rejected raw record and none is printed.
Every retained program is a fixed-schedule list of whole bit
products of total length <=L^(1-gamma) 2^o(n), fixed gamma>0,
using local index bits and bits of A'_i,W_i. One can include
further row controls computed by fixed bounded fan-in o(n)-depth
formulas on those bits. The raw-control restriction matters:
an arbitrary long bank depending on a privately selected attempt
is not free. Generation is bounded poly(N) on every branch.

Let p_c be the activation probability in this draw, p=max(p0,p1).
The sufficient bounds are

    p >= s,    s>=N^(-O(1)) a known lower bound,
    beta <= (1-lambda) p                                      (2)

eventually at each enlarged nonuniform poly(N) size. Compare the
whole marked records including the blank flag, giving the observer
A',W,v0,v1. There is just one comparison. In particular
min(p0,p1)>=lambda p by testing the flag. One concrete way to
meet the relative bound would be to couple a mass lambda p of
identical **active** proposals averaged over the supplied data,
with the remaining blanks matched maximally. Such a coupling is
not required for the theorem.

For utility we need activation at least lambda s/2 in each mode
also when W is uniform independent. This follows under exactly
the ordinary selection comparison of [Q90 Section 1](../plain-pivot.md)
at dimension D', modulus q and B=2^(n^2), as sized in Q91.
Indeed conditional on either v_c, the difference v1-v0 is
independent uniform. Add independent B-box errors before cutting;
the chance of changing any cut is <=2^(-D')+L(B+2)/g by an
odd coordinate of the difference. Apply the ordinary comparison
to the entire column and matrix with the one independent key
sampled directly. This proves the activation statement for the
flag alone. Alternatively require that uniform-column activation
bound as an explicit algorithmic property and omit this use of
Q90. No assertion about a primitive given its private randomness
is used.

## 2. Actual issuer from proposals

Consider the Q56 final task as in the Q91 transfer. It has public
A,y with A of size L by D and private u,a (a bit). Its comparison
has y=A theta+e with e in H_R-boxes, H_R/q<=2^(-n^2),
more precisely H_R/q=2^(-floor(ell/4)+4t(R+1)) with
t=ceil(n^(3/2)). In particular 2^b H_R/q is negligible.

Draw H independent fair bits c_j and independent uniform D-columns
u_j. Print

    z=sum_j c_j-a    (ordinary signed integer),   r=u-sum_j u_j.

For each share j there is one independent shared public bank
F0,F1 of uniform matrices of sizes L by k and L by 2k. Within
that bank try at most T=ceil(16 n^2/(lambda s)) fresh proposals,
stopping at the first retained one. Each attempt draws independent
uniform matrices G (2k by k), S (k by D), and D'-columns rho,V.
Form

    X=F0+F1 G,      A'=[A-X S | X],        U=[Id;S],
    Y=A' rho-y,     W=cut(Y),              v=U u_j+V+c_j rho.     (3)

Call the proposal in mode c_j with v. For a success print only
G,S,rho,V and the retained program in fixed slots. Otherwise
print a fixed failure record. In particular the trial number,
unselected masks, mode, u_j and rejected records are not fields.
The product evaluator needs no c_j: since A'U=A,

    A' v - c_j Y = A u_j + c_j y + A' V.

Subtract the known A' V phase from each estimate, sum, and add
the phase of A r-z y. Give the first-half sign of the result,
with fixed boundary ties and a constant answer on failure. Since
|Y-g W|<g entrywise, on all successes the mean circular error
from (A u+a y)/q is <=1/2048+H/2^b. This is deterministic,
even for highly correlated errors. The use of an **integer**
z, including -1, avoids every wrap condition on the bit sum.

The bank is shared over all private invocations. Given its public
row, (3) and cut use bounded fan-in O(log n) depth by parallel
partial products, carry-save sums and prefix carries. The two
matrix products have constant nesting depth. Substituting these
formulas for each attempted-program **selected** control costs
poly(n), or 2^o(n) for the extended control convention. The
printed list contains enough to evaluate the selected program,
not the work of selecting it. Additions and comparisons of the
fixed number H of estimates have the same depth overhead.
Both instruction choices, constants and inverse copies have
total price L^(1-gamma) 2^o(n) per call. The fixed schedule
uses only original rows, index bits, bank rows and fixed-slot
options. There are L poly(n) public bank bits. Subsequent
Q91 lookups charge each scheduled public bit, not a copy of
the whole bank per column.

## 3. Fresh attempts under the same bank

Here and below concentration is over honestly sampled public data;
the conditional attempt trials then use independent fresh coins.
For independent G1,G2, G2-G1 has full column rank mod 2 except
with probability <=2^(-k), by union bound on nonzero binary
columns. A full-rank minor is a unit modulo q. Thus on this
event the pair F0+F1 G1,F0+F1 G2 is independent uniform over
the common F0,F1. Each alone is exactly uniform. For any
bounded [0,1] trial statistic averaged over the short masks,
the squared L2 cost of replacing the conditional bank mean
by the fresh-X mean, over F0,F1 at fixed parent data, is
<=2^(-k) by expanding its second moment.

**Honest law.** Given the public parent and c_j, V makes v
uniform independently of all public child data, even at fixed
u_j. With fresh X use [Q54's last projection bound](../counter-product.md)
on [A' | Y] projected to [A | y] by the columns

    [ U   rho ]
    [ 0   -1  ].

For each S,rho the right block X is free and the remaining
entries are forced, so the lifted matrix is uniform on the fiber.
Two independent projections have full combined rank mod 2 except
with probability <=2^(D-k)+2^(2D-D'): a relation with no last
column uses a null vector of S1-S2, one with both last columns
requires rho1+rho2 in the span of U1,U2. The same second-moment
proof as Q54 bounds the variance of the conditional mean by
this exceptional probability. Thus at an ordinary A,y, except
with negligible probability over it and the bank, success at
each attempt is >=lambda s/4, using Section 1 and Chebyshev.
The T trials fail with probability <=exp(-4n^2) there.

Consequently failure on any of the H shares is negligible.
The deterministic mean error bound and Markov cost at most
64(1/2048+H/2^b) for angular error above 1/64 at a random row.
The true phase is uniform for u with an odd coordinate on the
ordinary law. Its boundary probability costs <=4/64+4/q.
The mean absolute sine is >=(1-2^(-D))/2 by the mean square.
Losing at most two per disagreement leaves correlation >1/4
eventually, as required.

## 4. A single share as a comparison channel

At the two comparison inputs write u=u0-a theta. In the proof
sample u_j=w_j-c_j theta with w_j independent uniform. Then

    r=u0-sum_j w_j+z theta.

Allow w_j inside the j-th comparison record. The common parent
data C are A,theta,e,u0 (also giving y). Conditional on C the
H records with their independent banks are independent channels
on the c_j. All uses of z,r are outside these channels.

For one attempt put v0=U w_j+V, v1=v0+rho-U theta. Then

    v=v_(c_j),                 Y=A'(v1-v0)-e.

Before conditioning on V,rho the two v's are independent uniform
even at fixed A',C,S,w_j. Replace W throughout the proof channel
by cut(A'(v1-v0)). This costs at most

    T (2^(-D')+L(H_R+2)/g)

per channel by the single-trial marginal and a union bound, not
by conditioning on acceptance. The actual row computations from
the printed fields remain the same postprocessing on both sides;
intermediate functional accuracy is not needed. This change is
negligible. In the modified law the per-attempt activation
probability p_c(C,F0,F1) for mode c no longer depends on w_j.
Section 3's bank estimate and the projection A'U=A alone give

    E |p_c(C,F0,F1)-p_c|^2 <= 2^(-k)+2^(D-k).

Hence for expectations of bounded tests we may replace the
first-success channel by the following **one-attempt weighted
law** with negligible error:

    draw one attempt, retain only if active, weight by 1/p_c.   (4)

Indeed conditional on the fixed parent and bank the successful
record law does not depend on the attempt number. The difference
costs at most twice the exhaustion probability plus
E |1-p_c(C,F0,F1)/p_c|, negligible by the last estimate and
p_c>=lambda s. This use of weights is only in the proof.

**Localized comparison.** Let T0 be any polynomial-size Boolean
test on C and a share record. Write b(C) for its conditional
acceptance on bit zero minus that on bit one. For every
polynomial-size parent event D0 of probability bounded below by
any fixed positive constant, one has

    |E[b(C) | D0]| <= 1-lambda + negl(N).                       (5)

To see this first consider one unconditioned attempt. Given
the proposal comparison data A',v0,v1, take S,G,F1 freely, set
A=A'U, X to the right k columns of A', F0=X-F1 G, take
theta,e,u0,w_j independently in their parent laws, and set
rho=v1-v0+U theta, V=v0-U w_j. These are precisely the inverse
translations. The joint context given the proposal data is
independent of its mode. In particular the conditional chance of
D0 depends only on A'. Its difference in L1 from Pr(D0) is
<=2^((D-k)/2): apply the reverse norm bound of Q54 to the
projection A'U, after averaging the independent parent variables.
Equivalently the squared norm follows by expanding over two
independent S and using full combined rank except at cost 2^(D-k).

Thus the supplied proposal data conditioned on D0 have marginal
within negligible variation of the original data. The conditional
context is generated by trying the above free draws until D0,
with n^2 attempts and a fixed default; except at negligible cost
the acceptance probability is at least half the fixed lower
bound. The argument applies to the blank flag as well. This
simulates any test of an active record in (4), conditional on
D0, before dividing by p_c. All negligible costs remain so
after division. In particular the two normalized active laws
differ by at most beta/max(p0,p1) plus negligible error: choose
the event or its complement **within the active branch** so its
conditional probability is larger on the higher-mass side.
The difference of unnormalized probabilities is at least the
larger mass times the normalized difference (up to negligible
normalization errors). This proves (5) from (2). No conditioning
on a prescribed successful private tape was used.

## 5. Why any constant fractional margin suffices

Here is the computational step in detail. It avoids assuming a
statistical overlap inferred from a computational guarantee.
Fix a parent comparison test of polynomial size. Use unbiased
signs T_j=(-1)^c_j and write X_j for C and the j-th full
channel record including w_j, but not T_j. For a small fixed
dyadic epsilon>0, replace each sign in the **test's bit sum**
in turn by an independent conditional sign of mean
f_j(X_j) in [-1,1]. Use the original marginal of X_j, obtained
by drawing the true channel on a fresh fair bit. We justify
functions f_j of nonuniform poly(N) size for which

    |E (T_j-f_j(X_j)) h(X_j)| <= epsilon                       (6)

for the bounded functions h needed next.

For completeness, use dyadic functions and squared loss for
the known channel distribution. Starting at a polynomial size
large enough for the parent test and sampling the other channels,
consider a fixed number >4/epsilon^2 of successive size budgets,
each larger by a sufficiently large polynomial factor. The
minimum loss over bounded dyadic circuits cannot drop by
epsilon^2 at every step (zero is available). At a step of
smaller drop use a minimizing f_j for the smaller budget.
If (6) failed, clipping f_j plus or minus epsilon h to [-1,1]
would reduce the loss by more than epsilon^2. The larger budget
covers this operation, including the use of sign(f_j) below.
All relevant h can be taken in {-1,0,1}; random tapes can be
fixed then averaged. Constant precision increments suffice.
This is an existence argument for proof weights only, not a
procedure run on any unknown input.

For the telescoping change of one sign, simulate the other
channels given C, using independent fair bits and actual tapes,
and for earlier positions the already chosen f's with fresh sign
coins. The difference of the parent test at its two possible
signs gives h after fixing those coins. Indeed r is computed
from w_j and the proposed sum. Thus each change costs <=epsilon
per parent side. Choose the budgets successively large enough
for the previously chosen circuits. H and epsilon are constants,
so the final size remains polynomial in N. The sample of
X_j always includes the bank, not a bank regenerated after
the sign replacement.

Write r_j(C)=E[1-|f_j(X_j)| | C]. Except on parent probability
<=a0/(16 H) per j, one has r_j(C)>=lambda/2. Here are details
of the localization. If the contrary bad set had larger mass,
there is a deterministic polynomial-size parent event D0 with
mass >=a0/(32 H) and mean r_j on it <=3 lambda/4. Use the
threshold 5 lambda/8 on an average of independent fresh
conditional channel draws of 1-|f_j| given C. With sufficiently
many draws the integrated probability of error >lambda/16 is
<lambda a0/(4096 H), by bounded variance; fix tapes achieving
that bound. This uses only the forward conditional sampler at
the supplied C. The larger budget in (6) covers the resulting
event, which uses only a constant number of copies of f_j.
But (6) with h=1_D0 sign(f_j) and (5) for the sign test give

    E[1_D0 |f_j|] <= (1-lambda) Pr(D0)+epsilon+negl(N).

The signed correlation of a fair T_j with sign(f_j) here
is exactly the conditional acceptance difference for its
positive test. Taking epsilon<lambda a0/(1024 H) contradicts
the preceding mean bound. The same argument applies on any
subsequence of violating sizes by nonuniformity.

After replacement the conditional sign at record X_j is a
fresh fair bit with probability 1-|f_j(X_j)| and otherwise
fixed by the sign of f_j. This is a mixture identity. Given
C the records and the mixture coins are independent across j.
Outside the union of bad parent sets the count of fair bits
is below H lambda/4 with probability <=exp(-H lambda/16) by
the binomial lower-tail bound for independent indicators.
Condition on records, mixture choices and all fixed bits.
With m fair bits the public z is a translate of Bin(m,1/2)
or of its unit shift. Their variation is the central atom by
unimodality, <=2/sqrt(m) for m>=1 (for even m=2r the atom is
the product of 1-1/(2i) for i=1,...,r, at most 1/sqrt(r+1);
an extra coin cannot increase the maximum). Everything else,
including r and the complete printed programs, is common
postprocessing.

The resulting comparison is at most

    2 H epsilon + a0/16 + exp(-H lambda/16)
          + 4/sqrt(H lambda) + negl(N) < a0.

This proves the required Q56 starting bound. No assumption on
conditional hardness for individual matrices or banks enters
the argument.

## 6. Handoff, overlap and open step

Use Sections 3-4 of [unit phase](unit-phase.md) from this Q56
leaf. The displayed quantitative arguments there use the number
of addresses only in upper bounds and uniform row permutations.
Use L addresses throughout each tree, with tau=1/4. For Q91
partition the I rows into I/L fixed chunks and concatenate the
chunk programs guarded by their address predicates. Utility
averages over the chunks. In comparison the unmarked chunks
have no M term at all, allowed by the same upper bound on the
translated box. Given theta,x and both queries, other chunks
are generated directly with independent rows and their actual
mark convention. Telescope I/L negligible losses. Total price
is (I/L) L^(1-gamma) 2^o(n), a fixed saving since
log L=(log I)/2+O(1). This supplies Q91 conditionally on (2)
and the retained accuracy. The remaining array and same-wire
checks of the December plan are separate.

**Overlap with earlier notes.** Rejection of unsuccessful proposals
occurs in [Q70](../abstaining-votes.md), and conditional sampling
and mixing under random lifts in Q54-Q56. The additions here
are short private bank resampling with the same public F0,F1,
the relative active comparison after conditioning on a parent
event, and smoothing an integer bit sum with a computational
replacement of independent share bits. In particular the proof
does not merely multiply a one-call gap by 1/s for every vote.

**Boundary.** A proposal can have exact estimates and be active
only on a fresh coin of probability s; (2) still needs a
fractional comparison saving on this active scale. A proof
paying all activations as bad events does not meet it. The
precision and share count may depend on fixed lambda, not on n.
No claim for a vanishing fractional margin follows from the
fixed-size proof. The first open step is a subtable proposal
whose retained estimates have that precision and whose two
marked laws satisfy (2). The explicit issuer above does not
construct that proposal or settle unrestricted December B.
