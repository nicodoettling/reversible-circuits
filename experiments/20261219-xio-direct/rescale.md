# Q38. Computational contraction also amplifies on a common fiber

20 December 2026. **Author proof of a general reduction. Missing
short update.** [Q36](reblocking.md) Sections 1 and 5 use total
variation and maximal couplings. Here **an inverse-polynomial
computational gap is enough**, with no coupling assumption. This
is a separate proof. It uses nonuniform tests exactly as specified
in [December B](plan.md). The argument is for positive security
proofs, and assumes no new primitive.

## 1. Statement

Use N=2^n and fix one bit function on h inputs, n/4<=h<=n-3.
At each stage i=0,...,r let F_i be a set of valid descriptions
of this same bit, with public lengths. Membership need not be
decidable efficiently. Given any state in F_i, a fresh bounded
randomized map K_i must always produce a state in F_(i+1).
Use a polynomial number of stages, with **the whole schedule**,
all tapes and the lengths bounded by poly(N). Do not publish
earlier stages or their tapes.

For each fixed polynomial test budget S(N), suppose that for all
sufficiently large n, all stages i, all these fibers, and all
x,x' in F_i,

    |Pr[T(K_i(x))=1] - Pr[T(K_i(x'))=1]| <= epsilon_i              (38.1)

for every nonuniform test of size <=S(N). Tests may know x,x'
and the entire fixed external context. The epsilon_i in [0,1]
are uniform upper bounds at these sizes. Assume the product of
these upper bounds is negligible in N. More precisely, for each
desired final power, one needs the product small enough for that
power at a particular **larger polynomial** size specified below.
Fixed rates that hold eventually at every polynomial size suffice.
This is a requirement on an update to be constructed, not an
independent hardness assumption.

**Claim.** The final laws from any two initial states in F_0
have negligible computational gap in N with the same external
information. The statement also works for any common permutation
fiber, or any public sequence of classes preserved on all tapes.
It need not be the same map at every stage.

## 2. Proof by rescaling acceptance probabilities

Fix the final test D and the whole external context (including
the two original descriptions). For a state x at stage i let

    f_i(x) = Pr[D accepts after running all remaining stages from x],
    d_i = max_(x in F_i) f_i(x) - min_(x in F_i) f_i(x).

Then d_r<=1. Fix any desired integer k>0. Let tau=2^(-j)
where j is an integer chosen so that

    N^(-k)/(32(r+1)) < tau <= N^(-k)/(16(r+1)).

One can round j upwards. Thus 1/tau is polynomial in N at fixed
k. For a particular i, let l and u be the minimum and maximum
for f_(i+1), rounded **outwards** to multiples of tau, with
l>=0, u<=1. Hardwire these two numbers as nonuniform constants
in a test. They have O(j+1) bits. Their efficient computation is
not required, and these numbers do not occur in the compiler.

When l=u the true acceptance probability is constant on F_(i+1),
so d_i=0. Otherwise on receiving any y use m=ceil(tau^(-2))
independent runs of the **original remaining schedule** from y
and D, forming the empirical acceptance frequency Z. Clip
(Z-l)/(u-l) to [0,1] and accept with this probability rounded
down to the tau grid, using j fair bits. Totalize all later
maps on malformed strings with the same public resource bounds.
For every y in F_(i+1), this randomized test T satisfies

    |l+(u-l) Pr[T(y)=1] - f_(i+1)(y)| <= 2 tau.

Indeed clipping the unscaled estimate to [l,u] can only reduce
its absolute error, and E |Z-f_(i+1)(y)| <= 1/(2 sqrt(m)) by
the variance of independent Bernoulli trials. Rounding costs at
most tau more in this inequality. No division by a very small
diameter is charged to the error. Rational arithmetic on the test
itself has polynomial bit cost. For a deterministic-test convention
fix its random tape and average (38.1).

Apply (38.1) to this test on K_i(x),K_i(x') for states attaining
the two extrema at i. Both laws are supported on F_(i+1). The
display gives

    d_i <= (u-l) epsilon_i + 4 tau
        <= d_(i+1) epsilon_i + 6 tau.

Consequently

    d_0 <= product_(i<r) epsilon_i + 6 r tau .                      (38.2)

The crucial size bound is polynomial in the aggregate size of the
honest remaining schedule and D, multiplied by a polynomial in
m and j. We do **not** recursively execute the auxiliary rescaled
tests. Each one estimates its own f_(i+1) by fresh executions of
the original suffix. A single polynomial budget covers all stages
at this k, even when r is polynomial in N. For product at most
N^(-k)/2 eventually, (38.2) is <N^(-k). Since k is arbitrary
this proves the claim. Hardwired advice, maximizing inputs and
auxiliary descriptions may vary with the stage and fiber, exactly
why uniform nonuniform bounds are needed. For polynomially many
fresh outputs telescope the calls, generating the other calls
from the given pair. Fixing external random tapes or averaging
over them does not require independence of the compared source
descriptions.

## 3. Application with a short local issuer

Use Q36 Section 5 with the following replacement in (36.4):

    gap of nonuniform poly(2^H) tests on a **single** (35.1) move
        <= 2^(-c H),   for any one fixed c>0.                     (38.3)

This must apply to the entire local program, for fixed legal
layouts, including all public context. Require the size, correctness
and bounded cost conditions there. The local rule is to be designed,
not assumed to be secure. The proof may use the allowed independent
premises only as in [the plan](plan.md).

Choose H=D n with D>4/c as there. For each stage of the Q36
schedule and each two equivalent five-state programs, compare
along the h-bit path, padded to H. Each of the <=N^2 edges costs
(38.3) at the enlarged polynomial test size, since deterministic
specialization on the unused bits is efficient. Any particular
context, extremal descriptions, move or path data needed by one
test can be fixed nonuniformly. Thus (38.1) holds at epsilon_i
<=N^(-2). As r tends to infinity this suffices. Q36's public
size schedule still gives subexponential final length, so pad
to e.g. 2^floor(h/2) for the scalar task. All tapes are correct.
The [array](binary-route/array.md) and [outer](review-q9-q11/outer.md)
proofs have their separate dependencies for the full sampler.

This is a smaller comparison demand than negligible advantage
for a local transfer. Its short-output condition is **stronger**
than merely printing 2^((1-xi)H) gates. Neither (38.3) nor the
small size follows from the Q35 weak construction at the same
time. In particular 3/H is not 2^(-c H).

## 4. Alternative: repeat on a length-preserving family

If the scalar programs admit a bounded reusable update that
never exceeds a common length 2^((1-xi)h) and works for **all**
programs in that family, it suffices to obtain (38.1) with
epsilon_i<=1-N^(-a) for some fixed positive integer a on every
equivalent pair. Take r=N^(a+1); the product is at most exp(-N).
No enlargement of the input class is needed in this version. It
also applies directly to the desired n-wire positive words if
one can put both padded originals into a preserved family with
that bound and a common public length Theta(N^(1-epsilon)).
Then it bypasses the outer conversion entirely and does not ask
for intermediate uniformity.

This last condition is on whole pairs, not just adjacent layouts.
No such general update has been proved. A bound for the original
roots alone, with no bound after feeding outputs back into the
next stage, does not justify the rescaling proof.
