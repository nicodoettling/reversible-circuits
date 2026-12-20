# Q67 audit and arbitrary inverse-power success

20 December 2026. **Keep, conditional reduction.** [Checkpoint](slices-checkpoint.md),
[December B](../plan.md), N=2^n, original positive NCT conventions,
rightmost first. No additional premise. The proposal in
[Q67](../random-slices.md) is still missing.

## 1. Audit of Q67

**No blocking issue found.** Sections 3-5 work as written.

* The point operator has diagonal 2^(-z), constant off-diagonal,
  hence the claimed centered eigenvalue. The two ordered-pair
  direction laws agree on conditioning on zero intersection.
  Their exceptional masses sum to <=4*2^(2z-l) eventually.
  In fact multiply both variance bounds by mu: the first uses
  Var(g)<=mu; in the second, conditional on either intersection
  event the first direction is still uniform, so each product
  mean is at most h(x). This checks the relative-variance idea.
* Conditional on S, the hit probability is 2^(z-n)h(x,S).
  Count original successes, not later decoder outcomes. The
  missed-point test, overlap parities and exact exception lookups
  give the stated (32.1): each membership/value pair is printed
  in only one coset list, with polynomially many parity copies.
  A first hit can be selected in logarithmic depth by parallel
  prefix tests. Empty lists require just the default and repairs.
* A switched draw includes the ordered F even on blank. Given F
  its offset does not bias S; its direction determines the uniform
  extension law. No posterior conditioning on the winning S or
  rejected attempts is needed. The other preallocated draws use
  the two known sources in hybrid order. Canonical bases, bounded
  frame attempts and common dummy before fallback are important.
  The 2 n^3 L count, separate endpoint failures and polynomial
  fresh-call loss are valid. [Q32](../fixed-subcubes.md) Sections
  2-4 are common postprocessing of the **joint** transcript, not
  an application of Q32 Section 5 to a conditioned marginal.
* Specify A5 letters as in Q29 for lines 110-112. If allowing
  S5 letters, write each as an even letter times a fixed swap to
  its sign bit. Push the swaps right, conjugating each even letter
  by the preceding swap parity. This parity is affine on address
  bits, so compile both alternatives with poly(n) overhead and
  include the final parity in the output test. Q47 Section 3
  normalizes the even product. The price remains 2^o(n).

## 2. A different extension

**Claim.** In Q67 Section 1 allow p=2^(-ceil(C n)) for **any
fixed positive rational C**, independently of gamma. Require
the task at linearly larger widths with the polynomial source
bound enlarged as below. Keep its one ordinary random injection
comparison, including the blank. This works for either the exact
or coded version. The cost is a larger fixed polynomial in N
for generation, not a factor 1/p on printed length.

Put d=floor(gamma n/256), m=ceil(log2 n), r=m+2d,
v=n+r, Z=floor(v/8), l=floor(3n/8), p_v=2^(-ceil(C v)).
Use sufficiently large n. For each orientation separately lift
the source to v bits (x,j,t), where x has n bits, j has m and
t=(a,b) has 2d. The record projection is

    pi(x,j,t) = (x,j) + G(a,b).

For G take the first n+m binary coordinates of the concatenation
of a b^(2^i) for i=0,...,h in the binary field of size 2^d,
h=ceil((n+m)/d)-1=O_gamma(1). Use a fixed basis; field data
can be obtained by exhaustive irreducibility checks in poly(N).
Each coordinate is bilinear. Add G to (x,j) by O(n^3) Toffolis.
Apply the oriented source to the new x, then use the new j to
exchange the designated output bit with the first bit (default
first for extra indices). Controlled swaps decompose into
controlled additions with an unused x wire, by Q21 Section 2.
This is a full polynomial-size positive word; equivalent inputs
give equivalent lifted permutations on **all** v bits. The extra
wires belong only to the proposal input, never to the final word.

For every subset A of the N 2^m record labels, f=1_A composed
with pi has mean |A|/(N 2^m) and every nonconstant normalized
Walsh coefficient <=2^(h-d) in absolute value. Indeed averaging
over x,j gives the corresponding coefficient of 1_A times the
sign of that linear combination of G. At zero x,j frequency
all other nonconstant coefficients vanish. Otherwise write the
combination as L(a sum_i c_i b^(2^i)) for a fixed nonzero binary
linear functional L and some nonzero coefficient vector. This
uses the bijection c -> L(c times -), by injectivity and counting.
Averaging over a including its Fourier sign forces the polynomial
in b to equal one fixed value. There are at most 2^h solutions.

## 3. The joint flat law

Choose S a uniform l-space of the original x-space X. For each
trial independently given S, sample k with the law of the rank
of the projection of a uniform Z-direction onto the r tag bits
(j,t), by a fresh frame. Then draw a uniform affine Z-flat B
of that rank whose pure x direction D=dir(B) intersect X lies
in S. Parameterize it uniformly to get F. In detail:

1. Choose a uniform affine k-flat E of tags and an independent
   uniform affine map E -> X/S. Let W be its graph with the
   S coordinates left free, of dimension l+k.
2. Take a uniform affine Z-flat in W projecting onto E. A
   uniform frame in W succeeds in this projection test with
   probability >=1/4 eventually (Z-r grows linearly).

Every eligible B determines E and the map uniquely. The number
of choices at step 2 is constant given k by affine changes of
coordinates. After forgetting S, every rank-k B is equally
likely since dim D=Z-k. Thus F has exactly the required marginal.
Conversely given F, choose S uniformly containing D, by quotient
extension. No other trial uses E or W. In particular do **not**
require a surjective tag projection on the initial uniform F:
the rank-deficient event could be larger than p_v.

**Short implementation.** Keep the r by Z tag matrix of a
fresh uniform full frame, not its x rows. On a canonical basis
of its kernel choose the x map as a uniform independent frame
in S; on a fixed complementary basis choose independent uniform
x images in X. Restore the original column order and add a full
uniform offset. Indeed for any rank-k tag matrix, injectivity
requires precisely independence on its kernel. The number of
allowed completions depends only on k, both before and after the
S constraint, so this gives the joint law above. The intermediate
graph is needed only for the concentration proof.

## 4. Concentration for a fixed S

For any fixed S and any fixed set A as above, the mean of f
on B differs from its global mean by <=2^(-d/64) except with
probability 2^(-Omega_gamma(n^2)). No simultaneous bound over
A is asserted. Here is a proof.

The probability k<r/2 is 2^(-Omega_gamma(n^2)): for an iid
binary r by Z matrix use <=2^(r^2) candidate subspaces of
dimension floor(r/2), each containing all columns with
probability <=2^(-r Z/2), then condition on the full v-frame
having rank Z at cost <=4. Now fix k>=r/2. Produce E by
successive random tag hyperplanes. Next impose n-l affine
equations defining the graph modulo S: at each step take a
uniform normal annihilating S but nonzero on the remaining
pure X directions modulo S, and a fair offset. In current
coordinates with i pure quotient bits left there are
(2^i-1)2^k normals: choose a nonzero quotient row and arbitrary
tag coefficients. This gives a uniform graph since the quotient
rows form a basis and the right sides are uniform affine
functions of E in that basis. Finally cut W by uniform affine
hyperplanes down to Z dimensions, conditioning on surjection
only at the end for a factor <=4. In all stages the conditional
normal is uniform on at least 2^d possibilities on the current
space, before the final conditioning.

On restricting by a normal w, Fourier coefficients pair at
frequencies differing by w and add with possible signs, by
expanding in characters. The mean changes by at most the old
largest nonconstant magnitude. Set a threshold u=2^(-d/16).
By Parseval at most u^(-2) coefficients exceed u in magnitude,
including the constant if large. The chance of **any** pair
above threshold being joined is <=u^(-4)2^(-d), conditional on
the past. Otherwise the nonconstant maximum grows by at most
u; even on a collision it at most doubles (the old constant
only contributes to the new constant). By a union bound over
sets of steps, >=d/32 collisions among <=v steps have probability
<=2^v (u^(-4)2^(-d))^ceil(d/32). Outside this event the total
mean change is <=v 2^(d/32)(2^(h-d)+v u)<=2^(-d/64) eventually.

## 5. Selecting, printing and comparing

Let mu_S be the success probability of one trial given S.
Its average is >=p_v; thus at least p_v/2 of S have
mu_S>=p_v/2. For each such S, the distribution of pi of
a uniform point of a successful B is within TV

    e <= 2^(-d/64) + 2^(-Omega_gamma(n^2)) / (p_v/2)

of the uniform record law. Indeed apply Section 4 to each
fixed A and average subject to success, then take the supremum
of the resulting **expectation** bounds. This permits success
depending arbitrarily on parameterization and coins. At most
2e N 2^m labels have mass below 1/(2 N 2^m). Each other label
is present on a successful flat with probability at least
2^(Z-r)/(2 N 2^m), since fixing the r tags leaves at most
one preimage of that label.

Preallocate ceil(16 v^2/p_v) independent choices of S and,
per S,

    L0=ceil(16 v^2 N 2^m 2^(r-Z)),    L=ceil(4 L0/p_v)

trials (L proposals, retain only the first L0 successes).
At a good S the mean count is >=2 L0, so the binomial lower
tail is <=exp(-L0/4). Given enough hits the retained samples
are iid from the success law, by conditioning on the flags.
Each nondeficient label is missed with probability <=exp(-8v^2).
Take the first S with enough hits and <=N 2^(-d/128) missed
labels, counting only valid output indices. The deficient bound
fits eventually. Union and independent repetition give negligible
failure. The single lifted output supplies **all bits** in that
orientation, so one does not intersect rare good-S events.

Decode retained proposals as in Q67 Section 2. Pin each of
the <=2^r tag settings on B separately. Its projected x records
form an affine (Z-k)-flat in one S-coset with a fixed output
index and an affine inverse to the parameters of B there.
Use Q67's membership, value, parity and exception procedure
on these branches, ignoring invalid indices. Repeated labels
always give the same true answer. Thus (32.1) costs at most

    2^o(n) [ L0 2^r 2^((1-gamma)Z) + N 2^(-d/128) + 2^(n-l) ].

The first exponent is n+m+2r-gamma Z+o(n); eta=gamma/65536
works for Q32 including the dimension bound. No list of rejected
trials or larger-register word is printed.

Finally switch the entire preallocated array one draw at a time
using Section 3's posterior S sampler, the known lifted sources
and the other independent coins. Keep just F and the masked
proposal, with canonical coordinates for subsequent work. Rank,
frame and projection rejections can all be bounded by v^2 full
attempts per draw at negligible total loss. The total trials
are poly(N) for fixed C, and 2^v is polynomial in N. The
original joint comparison therefore pays only a polynomial
multiplier, **without** conditioning it on any selected success.
Use Q67 Section 5's dummy, endpoint verification, padding, finite
rules and repeated-call argument unchanged. This improves the
required success density, not the missing proposal itself.
