# Q80. A quadratic switch for one sparse collection of squares

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md). This is an unrestricted reduction. It is
not the low-degree *case* of the [two-opening selector](binary-route/selector.md):
here the predicate really has degree **two** for all input
sizes in the compiler. There is still no privacy proof for
its short literal program.

The inner independent input is just ordinary binary LPN at
the rate in [Q8](sparse-transfer.md) Section 1. No local
Boolean generator is needed. The ordinary LWE inputs of the
outer compiler remain separate. The main changes from [Q9](common-affine.md)
are that we use four noisy linear streams *directly* on the
[Q75](open-cycle.md) cycle, operate on a single row, and allow
weak average sign readings. There is no nonlinear interpolation
of a complete garbling in the publication problem.

## 1. Reader

All arithmetic is binary. Use n,N,h,b,I,J of Q75, and an
explicit dyadic 0<delta<=1 with delta>=2^(-o(n)). Put

    M = 2^ceil(log2(256 J n^2/delta)),
    S = 2^floor(b/9),   B=S^2,   k=B^2,   P=n^2.

A cell m=(z,x,y) names one of M/B square blocks z and two
locations x,y in [S]. Draw one common iid fair M-by-k matrix
A; write a_m for row m. A public instance also includes a
column W of M bits. A private argument consists of

    mu in F2,    u,v,w in F2^k,
    L[z,j,:], R[z,j,:] in F2^S,     j in [P].

Each pair of last vectors is either two zero vectors or two
unit vectors. Read the one bit

    B_m = mu W_m + a_m w + (a_m u)(a_m v)
                + sum_(j=1..P) L[z,j,x] R[z,j,y].                (80.1)

Thus aside from one product of two dot products there are
only products of two individual bits from the same block.
Even the product of dot products can be made linear: add the
k^2 private bits u_i v_j and use public a_m[i] a_m[j].
Only the last sum then needs products. All coefficient
matrices and weights are independent of any unknown gate.

For large n the nonlinear list has 2PM/S = M^(8/9+o(1))
bits. The linear part including the optional expansion costs
<=k^2+3k+1 = M^(8/9+o(1)). The literal five-state evaluation
also costs M^(8/9+o(1)) **summed options**, even after the
expansion. For each j scan L by the global indicators
[(z,x)=(z0,x0)], selected by the corresponding private bit;
do the same on (z,y) for R. AND these two whole products
once per j. Long XORs concatenate copies of one controlled
double transposition, with two conjugate copies converting
parity to a designated cycle. See [the price calculation](binary-route/shares.md#6-literal-price-and-remaining-step).
The dot products use the k public column flags, and the W
term needs one flag. This bound counts allowed alternatives
at every position, not merely the selected ones. In particular
the cost of this explicitly unprotected program is sublinear.

## 2. Two input laws

With A fixed draw a stream on seed (s,e) by

    D(s,e) = A s + e,

where s is uniform and each independent e_m has probability
1/B=k^(-1/2) of being one. Use the ordinary comparison of
(A,D) with (A,uniform) at M samples, gap eta negligible in N
for all enlarged nonuniform poly(N) sizes. M=k^(9/4+o(1));
this is an ordinary polynomial sample count at polynomially
related scales. The seed includes the noise draw. It is not
a succinct seed claim. Fresh independent bounded fair tapes
give this distribution exactly since B is a power of two.

Draw five independent seeds conditional on A, with streams
D_1,...,D_5 and seed parts s_i,e_i. For the comparison put

    Y = (D_1 + D_2) D_3 + D_4,       W=Y+D_5.

The normal argument has mu=0, u=s_1+s_2, v=s_3 and w=s_4.
Its sparse list in each block is the support of

    E = (e_1+e_2) (A v) + (A u) e_3 + (e_1+e_2) e_3 + e_4.

The marked argument has mu=1, u=v=0 and w=s_5, with lists
from e_5. Use increasing address order and pad with zero pairs.
Each used pair encodes one point exactly. Whenever the lists
fit, the **entire** two tables of (80.1) are Y by expansion.
No wrap, approximation or correctness transfer is being made.

A block's ordinary load is bounded by the number of proposed
hits among 4B independent Bernoulli draws; cancellations only
decrease it. For the marked load use B draws. By summing over
P-subsets, the probability of either overflow anywhere is at most

    tau = 2 (M/B) (4 exp(1)/P)^P.                                 (80.2)

The estimate is uniform over A and the linear seed parts.
It applies before any success or placement conditioning.
For a single invocation with excessive load emit a fixed legal
dummy in that format, using the same public bank algorithm.
The comparison may skip trials where either load fails, charging
tau, without either party detecting whether the *other* failed.

## 3. What remains to construct

Use the single-position packed issuer of Q75 Section 1,
including its fixed test of a whole product of five-state
letters and worst-case option cost M^(1-gamma) 2^o(n),
gamma>0 constant. Given A,W and fresh public coins, generate
the bank. A call receives these fields and just **its own**
argument in Section 2; different responses have independent
coins conditional on the public fields. The two sides can
equivalently be one algorithm reading mu. Seek:

* On the programmed comparison of Section 2 compare the
  full two publications with gap beta negligible in N. Give
  the test A,W, all five seeds including the noise tapes and
  the public setup coins. It suffices to bound the absolute
  difference of the two acceptance means with the common
  no-overflow indicator inside both expectations.
* For independent uniform Y and independent marked seed,
  use W=Y+D_5 and the marked argument. Write f_(A,m)(Y)
  for the expected response sign at m, averaging over D_5
  and all issuer coins, with A fixed. Use actual dummy rules.
  Let
      c_(A,m) = E_(uniform Y) f_(A,m)(Y) (-1)^Y_m.
  Require only E_(A,m) |c_(A,m)| >= delta with uniform m.

There is **no** accuracy requirement for an individual
normal witness in this formulation. The sign of a nonzero
correlation need not be known. An equivalent sufficient
utility input, up to slack, is mean correlation >=2 delta
on normal calls with independent W. Indeed program W via
D_5, switch, then replace D_4 in Y; for this last test D_4
is needed only by value. These operations change a bounded
sign mean by <=2(2 eta+beta+tau), so imply the marked bound
eventually. One can use the marked condition directly, also
at delta>1/2. Neither condition is assumed as a primitive.

## 4. Handling a common random matrix without conditional security

A distinction from Q75 is important. A is fixed in many calls,
and ordinary LPN does **not** give a comparison at every A.
Use independent attempts as follows. In each draw A once,
and for each m estimate c_(A,m) from independent experiments
of Section 3 on uniform Y. With ceil(10^5 n^2/delta^2)
experiments per m, all estimates differ by <=delta/8 except
with probability <=2M exp(-100 n^2), by the bounded sign
inequality. Keep addresses whose estimated absolute value
is >=3 delta/8. Call the attempt eligible if their number
is >=delta M/8.

For at least a delta/4 fraction of matrices A, at least
delta M/4 addresses satisfy |c_(A,m)|>=delta/2. Indeed the
joint fraction above that threshold is >=delta/2, by the
assumed mean and unit bound, and the second threshold follows
by averaging again. On those matrices and good estimation
the attempt is eligible. Conversely on *any* eligible attempt
with good estimates every retained coefficient has magnitude
>=delta/4. Use ceil(256 n^2/delta) independent attempts,
keeping the first eligible (or a verified direct fallback
if none). Failure to find one costs <=exp(-32 n^2) eventually.

For analysis issue every attempted compiler before selection.
Never ask an ordinary comparison on a conditioned draw of A.
One challenge supplies A and the selected fresh stream value.
Generate every independent other seed using that A, compute
the pilot estimates from scratch, and recompute all downstream
fields including all selection bits. When a comparison needs
the seed, as in the two-publication switch itself, its specified
input gives exactly the seeds in that call and the matrix.
At a stream replacement the replaced seed must instead be used
only by value. These are different changes, not a simultaneous
assumption on seed openings and generator values.

## 5. Handoff and losses

In each attempt use Q75 Sections 2-3 with the retained set,
all streams given by D at the same A, W and the public bank
coins of a call shared across all I rows. Use its V,F,T,K
with the present delta. For each row and each of its 8 F K
calls program W with a fresh D_5, then switch its argument.
The four operands are independent draws given A for exactly
the wiring reasons in Q75: the two consecutive cycle masks
are distinct variables, and the two public or private operands
of each difference are distinct. There is no dependence on
the actual guard or score when deciding which calls exist.

For one change, fill the supplied four seed positions, including
public operands at every use and masks on both incident links.
All other responses can use the given public bank coins and
W, including at another row. Use a fresh D_5 only via W for
the ordinary programming step; later use an honestly generated
D_5 in the switched response. The slot cost is <=eta+beta+tau.
After all switches for that row its private draws occur only
through the target tables Y. In particular no ordinary sparse
lists for it are still printed in that hybrid. Replace those
draws by independent uniform tables, once per variable. Conditional
on A, the independent pilot and the external public streams after
these changes, the even or unrestricted parity laws of Q75 apply
independently by address. Do not condition on programmed W or
downstream publications; generate those after coupling Y. Equal row
answers permit the same coordinate relabeling on all guarded
positions; unguarded positions have unrestricted law. This
fixes all marked inputs, including their dummy decisions. Reverse
the changes at the other source. Per attempt the raw gap is
<=2 I a_star, where

    a_star = 8 F K (eta+beta+tau) + (5 T V+8 F K) eta.

As in Q75 use just the event of a wrong answer at that row for
utility. Transfer it with the same changes, then replace one of
each pair of public q streams for that event by value. Given
A, the independent pilot, boundaries and the external streams
other than the fresh q probe, the expectation on a trial
whose first seven links pass at the set C is

    sum_(J' : m in J', J' subseteq C) 2^(-|J'|) fhat_(A,m)(J')^8.

Here subsets include C itself. The singleton contribution is
nonnegative also when c_(A,m)<0. It is >=(delta/8)^8 / 2 on
retained passing points under good estimation. Conditional
on A the fresh bank and marked coins at the eight links and
at successive repetitions are independent. Thus the original
threshold and tail bounds apply. Coverage uses only the public
stream *values* with the pilot fixed, still charging ordinary
comparisons before conditioning on A. A sufficient bound on
an attempt being eligible but incorrect is

    rho_0 <= 2 M exp(-100 n^2) + (b+2)eta + J exp(-16 n^2)
             + I [ a_star + F K eta + 32 M T (31/32)^V
                              + F M exp(-300 n^2) ].

If L is the number of attempts, select by the pilots and
verify the complete chosen scalar program everywhere only at
the honest endpoints. This gives gap at most

    2 L I a_star + 2 [ L rho_0 + exp(-32 n^2) ].

All operations are bounded poly(N) including the discarded
attempts. Only one program needs to be printed. As in Q75,
any fixed xi<gamma/2 is available for SC; the rest of the
array and outer handoff, including extra ordinary terms,
is unchanged. This means exact same-wire action on **every**
tape by the verified branch and common padding, and comparison
of complete positive NCT words, including both unequal sources
and polynomially many fresh calls. This last assertion is
conditional on implementing Section 3.

**Open.** Supply comparison and gain for the concrete quadratic
reader. The literal evaluation price does not suffice as a proof
of either publication comparison. In particular expanding every
product L[z,j,x]R[z,j,y] into individual point coefficients
and printing the results could cost a full M addresses.
