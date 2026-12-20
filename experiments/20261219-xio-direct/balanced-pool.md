# Q21. One balanced parity task, one target wire, one random query

20 December 2026. **Author reduction, conditional on an open program
construction.** For [comparison B](plan.md), here is a separate route
from Q9-Q20. It needs no cryptographic premise for the outer compiler.
It builds on [PS](review-q9-q11/pooled-slices.md), notably the adaptive
contraction in Section 2, and the random-subspace averaging idea of
[the second note](binary-route/pooling.md), Section 3. It uses neither
the old scalar proof nor the array/shuffle step.

Three changes matter. Every call asks for exactly the same shape: one
output bit of an involution, XORed over exactly half the varying input
bits. One percent of the affine injections suffice, with no promise on
which ones. The issuer may use an actual short spelling if it supplies
a comparison of the *entire candidate* on a single uniform injection.
We will not require a comparison conditioned on good slices, successful
compilation, favorable checks or any particular private tape.

## 1. Sufficient construction problem

Use h=floor(n/3), fixed rational 0<xi<=1/4,

    a=h+ceil(xi h/4),     delta=xi/256,     N=2^n.

Consider a positive NCT spelling on 6a bits of a permutation which
fixes all coordinates except its last. The last coordinate changes by
a bit depending only on the rest. No canonical spelling is available.
Use a uniform affine **injection** J from 2a to 6a bits. The ideal
binary table on a bits is

    H_J(z) = XOR_{w in F2^a} [last output bit at J(z,w)].          (21.1)

A call gets the spelling, parameters and J. It may read the entire
truth table. Require bounded poly(2^a) generation of a candidate
five-state program (constants or one-bit A5 choices, rightmost acts
first) of length at most 2^((1-xi)a) or failure. Publicly check length,
format, whole products and error using (21.1). On a passing candidate
require identity for zero, a prescribed 5-cycle for one on all five
states, and at most fraction 2^(-200) disagreements with (21.1).
Equivalently normalize a fixed group test by Q7 Section 4 with
constant overhead. The two obligations are:

* On >=1/100 of uniform J, probability >=2^(-c a) to pass for a fixed
  constant c, for each allowed input. No common set of good J.
* For every equivalent pair in this class, given both spellings,
  compare (J, full candidate) for **one uniform J**, with gap beta
  negligible in 2^a at all enlarged nonuniform polynomial sizes.
  Include failure, all instructions and all auxiliary public fields.
  No claim about uniformity of words in a fiber. A rule using only
  the common table, dimensions, J and coins has beta=0.

These are tasks to achieve, **not** assumptions. All bounds are
uniform over the relevant polynomial source bounds. In fact only
the explicit involutions in Section 2 are needed. They have a fixed
polynomial length bound for every fixed original s(n). The separate
restriction on intermediate query inputs does not restrict the
original equivalence pairs, their lengths, or their endpoints.

**Claim.** Solving these tasks suffices for arbitrary original
positive NOT/CNOT/Toffoli words of length <=s(n). The final output
uses the original n wires, has exact functionality on every tape,
and eventually has public length 2^floor((1-chi/200)n) gates where
chi=delta/2. Generation is bounded poly(N,s). For q0 fresh calls the
gap on complete words is at most

    q0 [ P(N,s) beta + exp(-Omega(n^2)) ]                          (21.2)

with some fixed polynomial P and the stipulated size enlargements.
Only the direct construction of the candidate is missing in this
route. In particular approximate evaluation on random inputs by a
program exposing the spelling is not a solution.

## 2. Padding and a change of probability space

Fix one bit F of either the forward or inverse permutation on n
bits. The compiler knows these tables by enumeration. Use

    t0=192,    t_(i+1)=floor(3 t_i/2),     j=min{i:t_i>=delta h},
    k_i=t_i-20,   r=10,     u=r+sum_{i in I} k_i
                                  for I subset {0,...,j-1}.

Use sufficiently large n throughout. As in PS, sum_{i<j} t_i<4 delta h
since the growth ratio exceeds 47/32 and t_j<1.5 delta h. In
particular r<=u<=5 delta h. For each u use an auxiliary toggle

    (x,d,b,z*) -> (x,d,b, z* + F(x) product_i d_i),              (21.3)

with x of length n, d of length a-u, b unused, and z* a single
bit, total 6a. There is ample space for a borrowed bit. To give its
spelling, compute the chosen orientation on x, apply a controlled
toggle on the designated result bit and all selectors d, then undo
the orientation. Both orientations are available by reversal. A
toggle on l>=3 controls splits them in halves S,T with |S|>=2.
Toggle a borrowed bit on S, toggle the actual target on T and
the borrowed bit, and repeat these two operations. The two target
contributions cancel the initial borrowed value. Each smaller call
can borrow the other target or an unused control, restoring it.
Sizes <=ceil(l/2)+1 for l>=4, strictly smaller also at l=3 with
the larger half in S; hence this takes polynomially many gates by
balanced recursion down to ordinary letters. These are only inputs
to the candidate generator. No such added wires occur in the output.

Write J on (z,w) with z the address. Condition on the following
public event E.

1. Its d component has full row rank on w. The solutions of d=1
   are (z,w0(z)+K l), l in F2^u, with a fixed affine section and
   kernel basis computed by elimination.
2. On these solutions its x component is an affine injection U on
   (z,l), of dimension a+u into n.

For a uniformly random affine map before testing injectivity, the
two failure charges are <=2^(-u) and <=2^(a+u-n) by summing over
nonzero binary dependencies. Conditional on the first test, the
restriction of the independent x map to the solution flat is a
uniform affine map: restriction is surjective with constant fibers.
The two tests together force injectivity of J because a direction
in its kernel must lie in the selector kernel and be killed by x.
Thus for the **injection** draw, Pr(E)>=1-2^(-u)-2^(a+u-n).
The affine bit z* sums to zero over all w since a>=2. Consequently
on E,

    H_J(z) = XOR_l F(U(z,l)).                                       (21.4)

Conditional on E, U is a uniform injection. Write S for its affine
image and D for the u-dimensional direction represented by l. These
are uniform nested objects. Each address represents one coset in
S/D. Given S,D we can sample the original J exactly in the ideal
model: choose a uniform parameterization U with the required flag
by choosing a uniform ordered basis for D, a uniform ordered basis
of the quotient direction, independent uniform lifts of those
quotient vectors, and a uniform origin in S. Take the selector
map conditioned on its rank, extend the given x restriction
uniformly to the remaining coordinates of the source, and draw
the unused maps uniformly. All extensions are by
plain basis arithmetic. Conversely all completions were equally
likely. Conditioning on E retains a fraction >=1/128 of good J,
since 1/100-2^(-10)>1/128 and the other loss tends to zero.

## 3. A typical original slice

Let B be a uniform affine h-flat of the original n-space. We seek
programs for

    F_D(x+D) = XOR_{v in D} F(x+v),       x in B,   D <= dir(B).

For each u, use the following level-zero trial on a u-direction D.
Choose a uniform affine (a+u)-flat S extending B, and then J as
in Section 2 given S,D. Round c up to a nonnegative integer if
necessary. Run a^2 2^(c a) independent candidate
attempts at this J and use the first passing the **full** test.
If none passes fail. Restrict its address to the images of B/D in
S/D by an affine injection. Check against the actual F_D on B/D;
require error <=2^(-192), failing otherwise. Restricting costs only
poly(n) per instruction by the linear parity rule.

For each required u except with probability
O(2^(-(a-h))+2^(-(h-u))) over B, at least fraction 2^(-10) of
its u-directions have probability >=2^(-10) of a successful
level-zero trial. Here and below a fixed spelling is used throughout
each utility proof. To verify the bound:

* In the flag law let m(D) be the conditional probability of good J
  over S and parameterization. Its average is >=1/128; hence at
  least fraction 1/256 of all u-directions have m>=1/256. Except with
  probability O(2^(-(h-u))), at least 1/512 of the u-directions in B
  qualify. Use the variance bound in Section 3 of the second note
  on the direction space of B.
* For fixed D, quotient by it. A uniform B with this direction
  extends uniformly to S by a dimension increase a+u-h. Apply the
  affine estimate there to the function on S giving conditional good
  probability. For m>=1/256, the probability of falling below 1/512
  after averaging over extensions of B is O(2^(-(a+u-h))). By nested
  uniformity and Markov, except with this order of probability over
  B, the fraction of directions lost is at most 1/4096.
* In the joint draw B,D,S,J one may first draw S,D,J and then B
  inside S containing direction D. Thus B/D is a uniform affine
  (h-u)-flat of S/D, even fixing the full candidate chosen *before*
  restriction. On good J, exhaustion costs <=exp(-a^2). The error
  fraction on this subflat has mean <=2^(-200) and variance
  <=2^(-(h-u)): two distinct sample points have the uniform ordered
  distinct-pair law, hence nonpositive covariance for their error
  indicators. Chebyshev gives probability O(2^(-(h-u))) of exceeding
  2^(-192). By Markov, except with that order of probability over
  B, at most 1/4096 of directions have probability >1/1024 of
  good J followed by either kind of failure.

The variance inputs also follow from the adjacent subspace averaging
operator: its squared norm on centered functions is <=1/2 by the
stay-probability recurrence of the second note. Compose these bounds
for a dimension gap d to get 2^(-d). Homogenizing affine flats and
setting a centered function to zero at infinity costs at most a
factor two. The constants above leave more than 1/1024 of the
directions, each with success probability at least 1/1024.
No claim of uniformity of the error set after fixing B was used.
Union over the O(h) distinct u values. Call such a B regular.

## 4. Correcting errors on a positive fraction of directions

Here are details since PS as initially stated used good children on
every direction. Work on one regular B. At u=r+sum_{i in I} k_i
a level i problem is needed only for I a subset of {i,...,j-1};
at level j we start at u=r. A direction is viable at level zero
if its trial success probability is >=2^(-10). Recursively, require
for viability at level i+1 that it be viable at i and that fraction
>=2^(-12) of its extensions by k_i dimensions inside dir(B) be
viable at i. These definitions are for analysis, not oracle calls.

At every required dimension at least fraction 2^(-11) are viable.
Indeed, for the indicator of viable larger directions the variance
of the extension average is <=2^(-k_i) by the adjoint subspace
bound. If the mean is >=2^(-11), the fraction of smaller directions
lost at this step is at most 2^(24-k_i). These charges sum to less
than 2^(-12) because k_0=172 and the increments grow by at least
one. Take the worst loss at a level, not a sum over its nodes.

A viable direction at level i has a bounded procedure succeeding
with probability 1-exp(-Omega(n^2)) in giving error <=2^(-t_i).
At level zero use n^2 independent trials and keep the first verified
success. Here is the contraction step at level i+1. Write t=t_i,
e=2^(-t), b=h-u, V=2^b, K=2^(t-20), R=V/K and m=2^64 e^2 V.
We have 2t<b throughout. Use a level i answer g at this same
direction. In a round take a uniform extension by k_i; this
partitions B/D into R cosets of K points, with projection H.
A child answer g_H predicts the true parity on those buckets.
As in PS the candidate at x is

    g_H(Hx) XOR (XOR_{y != x, Hy=Hx} g(y)).                        (21.5)

For any probability weights p on the V addresses with max p<=1/m,
compute C_H, their mass colliding with an error of g at some other
point, and q_H, their pushforward by H. A certificate bounding
the weighted error for **every** accepted child is

    C_H + e + sqrt(e R sum_z (q_H(z)-1/R)^2).

The last terms bound the mass of any <=e R buckets by
Cauchy-Schwarz. The collision probability of each pair is
(K-1)/(V-1)<=1/R. Thus E C_H<=e K, and expanding the sum of
squares bounds its mean by sum p(x)^2<=1/m. The certificate
mean is <=2^(-20)+e+2^(-22)<2^(-19), so the probability of
exceeding 1/8 is <2^(-16). With probability >=2^(-13) the
extension both passes and is viable. Generate n^2 choices, calling
the child on passing extensions, and take the first verified child
success. Neither test calls a viability predicate. All comparisons
of square roots use rational arithmetic after checking signs.

Use PS's 8t rounds: weights start at one; before each round retire
points of weight greater than the active total divided by m, one
at a time, and normalize the rest. Double the active weights missed
by the selected candidate, using the known true table. Each round
increases total by at most 9/8. After d retirements total is at most
V (9/8)^(8t) exp(-d/m). Until half have retired it is at least V/2.
So at most m(8t+1)+1 retire, fewer than half, and active errors
of the final majority have weight >=2^(4t) each. Including all
retirements as errors gives fraction at most

    (2^64 (8t+1)+2) 2^(-2t) <= 2^(-floor(3t/2))       (t>=192).

This proves the claimed contraction. Verify every output and fail
on exhaustion. At viable nodes the probability of missing a viable
certified extension in a round is <=exp(-2^(-13)n^2). The bound
holds given all earlier rounds since unopened choices are fresh.
Allowing all possible recursive attempts, not just one child per
round, gives only 2^O(log^2 n) nodes, before the independent
full-table repetitions. The sum of the failure charges at viable
nodes remains exp(-Omega(n^2)). There is no need to classify the
unusable nodes or bound their success. A verified output at such
a node is equally usable.

At level j append a list correcting every remaining wrong address
by equality and XOR. The length before repair is at most

    2^((1-xi)a + 4 delta h + O(log^2 n)).

Indeed each level costs at most poly(n) 2^t copies by PS Section 3:
translations of g, linear substitutions for the child, linear-cost
parity and majority of polynomially many candidates via log-depth
Boolean gates above the five-state products. Rejected trials are
not printed. The first exponent saves at least xi h * 3/4 - O(1)
relative to h, before the 4 delta h term. Repair costs at most
poly(n) 2^(h-r-delta h). Thus every viable r-direction yields an
exact quotient program of length <=2^(h-delta h+o(h)) with the
stated probability. All false answers can be detected publicly.

## 5. Integrating a constant-dimensional pool

We need **no** higher-order derivative interpolation here. Fix
a smaller direction D0 of dimension l<=r, and call it usable if
at least fraction p_l=2^(-11-l) of its r-extensions are viable,
including itself at l=r. Direction zero is usable. At least
p_l/2 of the one-dimensional extensions of a usable direction
are usable: choose one such extension and then a uniform
r-extension of that extension. The result is a uniform r-extension
of D0. If the fraction qualifying at the first step were less
than p_l/2 the average would be below p_l.

Try n^2 uniform nonzero directions independently in B/D0, recursively
obtaining exact verified programs for the one-dimensional extensions.
Keep a maximal independent subset of the successful directions. Except
with probability exp(-Omega(n^2)) they span a subspace of codimension
<=32. Until this rank is reached, the already spanned fraction is
<=2^(-32), while the usable fraction is at least 2^(-21). Conditional
on preceding trials there is therefore constant probability of a new
usable direction. To justify the tail, on the event of fewer than h
increments before reaching the target, specify their indices in at
most (n^2+1)^h ways and charge the other >=n^2-h trials the constant
miss probability. Charge failure of any recursive usable call
separately. There are at most (n^2+1)^r such nodes per slice, r=10.
For small quotients requiring no increments use their entire table.

At most 2^32 anchors are needed, one point per coset of this span,
in fixed complement coordinates. Record the true F_D0 at these
anchors. To reach any address x, follow the ordered basis directions
whose coordinates in x are one. A step v from y changes the value by

    F_D0(y) + F_D0(y+v) = F_(D0+<v>)(y+(D0+<v>)).                    (21.6)

The intermediate addresses are affine in x in the fixed coordinates.
Use each selected child once up to poly(n) copies, controlled by
the appropriate coordinate. Sum the increments and anchor by XOR.
This works for any exact children, including constant F, and keeps
the total length <=2^(h-delta h+o(h)) because r is constant.
Verify the result on B. Failure on a regular B costs exp(-Omega(n^2)).
This proves the required slice compiler with saving chi=delta/2
and marginal failure <=2^(-(a-h)+o(h))+2^(-h+5 delta h+o(h)).

## 6. Routing and full-publication comparison

Use PS Sections 5-6 with these h,chi. The only previous-campaign
ingredient here is the P7 routing construction pinned there, not
an earlier security argument. The two affine charts are uniform
independent before tests. Every requested h-flat B on the chosen
side has the uniform marginal. At every stage and coordinate put
a full lookup in place of each failed slice. The expected failed
fraction is bounded by the previous display. By Markov and union,
except with probability o(1) all such fractions are <=2^(-chi h).
This preserves the stage price poly(n) 2^(n-chi h). No success
independence between slices is used. The chart discrepancy and
forbidden tuple tests of PS pass jointly with probability at least
3/4-o(1). Use n^2 independent batches and verify the full output.
The tag sweeps, parity repair and two reserves of P7 as costed in
PS then give the claimed length and no workspace. For n>=4 every
NCT letter is even; pad with NOT pairs and the five-letter identity
for surplus >=6. Use the same public finite convention as Q2:
enumerate canonical spellings at the finitely many exceptional
sizes for fixed s, use a public length >=s(n)+6 before the eventual
formula, and use the parity exception for n=1 (the two endpoints
cannot have one common length). On batch exhaustion substitute the
given word padded to that length. Charge this last event separately.

For a table-only generator all selection and all candidate failures
are coupled on equal inputs. Here is the more general comparison,
including spellings. Work first with ideal uniform choices. Index
**every possible base call** by batch, stage, side, coordinate, fixed
slice positions, successive edges down the integration and contraction
trees, trial and repetition indices. Preallocate all these addresses
and random choices independently of which checks pass. Use a fixed
quotient basis rule. Each potential ancestral path has its own
descendants, including every trial of every round. Future rounds
at a node do not need a different set of descendants for each earlier
winner: their input subspace is specified by the ancestral edge
indices, not by the current weights. A node always requests a true
quotient table of F, not a derivative of a preceding approximation.
All directions are sampled in quotient coordinates by the subspace
rule, independently of the decisions to use them. Fix the routing
side and variable positions at each stage by index, preparing all
needed bit programs before any chart tests. The total number of
potential calls, including the first-success repetitions, is a fixed
polynomial in N. Unused calls may be ignored.

For each fixed potential call, B is uniform, D inside it is uniform
at its dimension by symmetry of successive random extensions, and
S is a uniform extension of B. Hence J has precisely its injection
law conditioned on E. A hybrid changing this one entire candidate
can be simulated on a uniform J challenge. Return zero outside E;
inside, read S,D from J. Draw B uniformly among h-flats in S with
direction containing D, and the ancestor directions as a uniform
flag inside D at the prescribed dimensions. This is the reverse
of uniform nested sampling by counting flags. On the routing side
choose a uniform chart carrying the prescribed coordinate flat to
B: sample an affine basis there and extend its linear part by a
uniform complementary basis. Use the inverse convention if the
chart is stored in the other direction. Fill all siblings and other
choices from their original conditional laws, retaining J at all
repetitions using it. In particular no rerolling of a shared J is
allowed. All other candidates can be computed given the two original
spellings as nonuniform advice, in their current hybrid modes.
Use the known common tables to run all checks, adaptive choices,
lookups and routing. No challenged issuer coins are needed.

Thus the full change costs at most beta/Pr(E)<=2 beta for this
index. This division is only by a public event of constant mass.
No comparison conditioned on a particular injection or on whether
the candidate was selected is invoked. Use a common dummy in the
comparison on total batch exhaustion and charge both real fallback
probabilities. All uniform bases, extensions and ranks in the proof
or the algorithm can use sequential uniform outside-span choices.
For the selector draw in particular choose the rows on w this
way, with unrestricted independent offsets and coefficients on z.
At each extension at least half the vectors qualify; take at most
n^2 trials per vector, exact fair bits for offsets, and a total
failure rule. Against ideal sampling this costs exp(-Omega(n^2))
even for all polynomially many calls and all hybrid simulations.
All work is bounded polynomially in N,s, including enumerating tables,
producing the padded toggles, and the complete hypothetical trees.
Telescoping fresh words gives (21.2).

**First open step.** Construct the program for (21.1), at the stated
density, error, length and complete-comparison guarantees, for at
least the toggles (21.3). This note does not show that a short
spelling yields such a program. In particular the 6a-bit operation
is a proof input and is never substituted for the required n-wire
description.
