# Q170. Simultaneous changes at fixed width by a biased phase

21 December 2026 on 146675c with the direct drafts.
[Contract](plan.md), [price](discovery-resume/signed-powers.md),
[history rewrites](discovery-resume/history-rewrite.md),
[cut frames](history-frames.md), [phase sweep](
discovery-resume/phase-sweep.md). **Unconditional progress lemma
and polynomial search with a stopping test. The uniform gain
estimate needed for unrestricted B is not proved.**

There is a way to use the **joint first variation** of all the
sites even though the actual update contains mixed terms of
every degree. A deterministic step may lose the one true word at
second order. An unbiased complex step has no negative first-order
contribution to the average squared mass. Use a *biased* phase.
Its first-order effect on the correct description vanishes while
that on the full mass can be strictly negative. The higher terms
need only a norm bound on the whole diagram, not an absolute error
bound on a particular entry.

## 1. A one-variable inequality

Let p be any complex polynomial of degree at most d, d>=1.
For 1<=k<=d suppose either p(0)=0 or

    [z^k] log(p(z)/p(0)) = 0.                                 (170.1)

This is a formal coefficient, independent of any choice of
logarithm branch. For k=1 it just asks for p'(0)=0 when
p(0) is nonzero. Draw t on [0,1] with density

    1 - 2 lambda cos(2 pi k t),      0 <= lambda <= 1/(4d),
    Z = exp(2 pi i t).

Then for every floor f>0, with natural logs,

    E log max(f,|p(Z)|) >= log max(f,|p(0)|).                  (170.2)

The same holds for the log of the squared clipped magnitude.
Importantly **no** bound on the roots, the slopes away from
zero, or the higher Taylor coefficients is required.

**Proof.** If |p(0)|<=f use the floor. Otherwise factor p as
p(0) times factors (1-z/a), counting roots a with multiplicity.
For a root of modulus r and argument phi its contribution to
the unclipped mean relative to the center is

    log^+(1/r) + (lambda/k) min(r^k,r^(-k)) cos(k phi).         (170.3)

Indeed for r>1 expand the real part of log(1-z/a); for r<1
factor out -z/a on the unit circle. The limiting expression
at r=1 is valid too: after a rotation, the negative part of
log|1-u exp(i theta)| for 1/2<=u<=1 is bounded by a constant
plus |log|theta|| on [-pi,pi], by the squared distance
(1-u)^2+2u(1-cos theta). The isolated zeros are integrable.

If any r^k<=1/2, just that constant term gives at least
log(2)/k; the possible loss of all oscillating terms combined
is <=d lambda/k. Otherwise the real part of (170.1) implies
sum_a r^(-k) cos(k phi)=0. Subtract this zero, with coefficient
lambda/k, from the sum of (170.3). Only roots of modulus
less than one remain. At such a root put u=k log(1/r), so
0<u<log 2. Then exp(u)-exp(-u)<=3u, by integrating its
derivative on that interval. Thus each remaining term is at
least (1-3 lambda) log(1/r)>=0. Clipping can only increase
the result. This proof includes nonzero constants and handles
zero polynomials by the first case.

## 2. What is measured on the full array

Use the full positive-price search of signed powers. In the
n-wire model N=2^n, l letters including blank at each of
T=max(1,s(n)) slots in execution order, B=T ceil(log2 l).
Source words are positive NOT/CNOT/Toffoli with distinct wires,
rightmost gate first in product notation. P is the supplied
permutation table. Search is **from P**, not from a spelling.
A genuine word w satisfies Q_w=P, so z(w)=1 for the signed
price normalized by its positive mass mu. On a nonpositive
price round use the existing empty option. Otherwise the
required response is a word with

    |z(w)| >= theta = 2/K,   K=2^floor((1-3 eta)n/2),
    0<eta<=1/32 fixed.

The sign is selected afterwards; verify the actual word,
not a real-valued prediction. Use the existing small-size
rules before theta<=1/4.

Let A be the current complex amplitude on words, initially
one everywhere. Use counting norm, M=sum_w |A(w)|^2.
If M>0 and sum_w |A(w)|^2 z(w)^2 >= theta^2 M, extract by
maximizing the conditional ratio over the next letter as
in (R4). The signed price is real. If M=0 a trial may
stay at zero until the end of the attempt. All amplitudes
are stored by products of letter matrices with each bond
dimension at most a fixed polynomial D in N,s.

Consider a polynomial family of such products Y(z) in **one**
complex parameter, at the same width, with coefficient functions

    Y(z) = A + z A_1 + ... + z^d A_d,       A_0=A.

Here the variable z of the polynomial is not the price z(w).
Suppose (170.1) holds at each genuine word for a common k.
It is enough that A_1 through A_k vanish there; at k=1
all that is needed is the first variation. At each evaluation
of the parameter the entire list of slots is replaced at once.
For the phase of Section 1 the **exact** mass price is

    H = E ||Y(Z)||^2
      = sum_(j=0)^d ||A_j||^2
        - 2 lambda Re sum_(j=0)^(d-k) <A_j,A_(j+k)>.           (170.4)

This follows by integrating the finite Fourier sum, with
inner product conjugate-linear first. It can be computed
by contracting with the conjugate product at the same
letters, tracking both degrees. No enumeration of words
and no sampling are needed for this test. Use rational
real and imaginary site coefficients, rational lambda and
polynomial d, entry bit sizes and local degree bounds. A
nonzero lambda is essential to obtain H<M this way.

The plan passes if H<=(1-gamma)M for an inverse-polynomial
gamma>0. Section 4 justifies using this *expected* estimate.
Unlike Q169, this update has no later rank check: every
evaluated product has its original dimensions. Unlike a
single-site projection, only the indicated coefficient,
not the actual finite change, has to vanish on the
protected words. Unlike the independent phases of phase
sweep, no condition on how many suffixes are simultaneously
live in a slot is used.

## 3. Computing a first variation with quantitative control

Here is a specific algorithm with no search over polynomial
paths. Write the current product in the rational prefix
gauge of history rewrite Section 7, using conjugate inner
products. Namely, at each interior cut the columns of the
prefix product are pairwise orthogonal as functions of
prefixes, of norms in [1,2). Drop redundant columns. Keep
the initial scalar one. In the last site divide by a power
of two L with sqrt(M)<=L<2 sqrt(M), placing L outside the
chain. Denote the resulting matrices by B_t(a). We assume
M>0. All products **of consecutive unchanged sites**,
viewed as maps from the right bond to the left bond and
all intervening letters, have operator norm <=2. Indeed
composing on the left with the preceding prefix embeds
with smallest singular value >=1 and gives the later
prefix matrix, of norm <=2. At the final cut the normalized
whole amplitude has norm <=1. This argument bounds a long
unchanged run by 2, not by an exponential in its length.

For a complex correction array D_t(a) across **all** sites
write

    Y(z) = L product_t (B_t + r z D_t),      r>0 rational,
    G(D) = L sum_t B_1 ... B_(t-1) D_t B_(t+1) ... B_T.

The letter argument is implicit and the product here follows
slot order. Thus A_1=r G(D). Form the real vector space of
corrections satisfying

    G(D) in I,                                                   (170.5)

where I is any explicitly certified linear space vanishing on
genuine words. For example take the prefix/suffix identities,
interval identities and their products with the finite
menus of history rewrite, including A(1-z(w)). No re-reading
of a slot as a new independent letter is permitted. Compute
(170.5) by the kernel of the real Gram matrix of the derivative
columns together with the negated I columns and project the
solution space onto D. Use real and imaginary parts, with
real inner product Re <.,.>. There is no cost for the size
of the certificate coefficients in the following Euclidean
norm on the actual D coordinates.

Compute the Euclidean projection onto this space of the
gradient vector of the linear functional

    D |-> Re <A,G(D)> / M.

Let its norm be b. Gram elimination on independent columns
gives the projected vector exactly; compare b^2 rationally.
At a prescribed rational 0<beta<=1, if b>=2 beta, divide
the projected vector by a power of two in [b,2b) to obtain

    sum_t ||D_t||_F^2 <= 1,         Re <A,G(D)> >= beta M,       (170.6)

where the Frobenius norms include all the letters. If b<2 beta
this is a concrete stopping test: no unit correction in the
specified space has normalized gain >=2 beta. It does **not**
bound uncertified directions or other representations.

For d=T, k=1 set

    lambda=1/(4T),     x=lambda beta/(128 T),
    r=x/(2T),         gamma=lambda beta r.

A plan from (170.6) passes (170.4). Indeed a specified set
of j changed sites contributes norm at most
L 2^(j+1) r^j, by the unchanged-run bound and operator norm
<=1 of each correction, tensoring with identities on the
other letters. Therefore

    ||A_j|| <= 4 sqrt(M) x^j               (j>=1).

For x<=1/2, the sum of squares above j=0 is at most
(64/3)M x^2. The absolute cross term in (170.4) omitting
j=0 is at most (128/3) lambda M x^3. Together both costs
are <=32 M x^2. But 32 x^2 <= lambda beta r, so the first
cross term saves at least 2 lambda beta r M and leaves
the claimed margin. In particular selection can be done
by a polynomial Gram calculation **before** drawing any
phase. The rates have only polynomial losses in T and
1/beta. Increasing D does not insert a factor D^T.

## 4. A bounded algorithm, including resets and stopping

For clarity take 0<gamma<=1/4, fix a polynomial upper bound
d>=1 for the degrees, and put

    J = ceil(4(B+3)/gamma),        f=1/2.

Start at A=1. At each stage first try the price exit, then
the first-order plan of Section 3 and any certified additional
plans of Section 2 in a fixed polynomial menu. Stop with a
verified word or with a failed optimization if no plan passes.
Freeze stopped paths. On a passing plan sample the biased
phase and replace all tensors at once. Allow per-step errors
as follows for the actual rounded output A':

    E ||A'||^2 <= (1-gamma)M + gamma/1024,
    E log max(f,|A'(w*)|) >= log max(f,|A(w*)|) - 1/(64J)       (170.7)

for every fixed genuine word w*. The conditions apply given
the previous path but are not conditional on future success.
A zero amplitude may stay at zero, satisfying (170.7).

**Size and approximation.** For a passing plan the density is
at least 1/2. Hence sum_j ||A_j||^2<=2M and on the entire
circle ||Y||<=sqrt(2(d+1)M). An absolute rounding error
<=1 in counting norm suffices for the uniform size bound

    ||A|| <= R = 2^(B+2) [4(d+1)]^J

on all paths, by induction. Take a dyadic tolerance e0<1 with

    2 e0 <= 1/(64J),     (4(d+1) R+1) e0 <= gamma/1024.

Couple the actual output to within e0 in counting norm on
**every** draw of the ideal phase. Then (170.7) follows by
(170.2), (170.4), the squared norm difference bound and the
2-Lipschitz clipped log. Interpolating on the unit disk gives
||Y(z)-Y(z')|| <= d sqrt(2(d+1)) R |z-z'| there, by the
coefficient bound. Thus an e0/2 output error from phase
rounding requires only polynomially many fractional bits.

For example, couple a uniform real by its fair-bit prefix to
a dyadic midpoint. The CDF to invert is

    t - lambda sin(2 pi k t)/(pi k).

Its derivative is at least 1/2. Approximate bisection with
absolute evaluation tolerance 2^(-p) can stop at an ambiguous
sign: the midpoint then differs from the true ideal inverse
by at most 6*2^(-p) with p bits of the original uniform.
Otherwise p bisections suffice. Approximate the circle point
by rational real and imaginary parts and contract them by
1/(1+2^(-p)) when their vector error is <=2^(-p), to stay
inside the unit disk. The resulting complex error is at most
64*2^(-p). Choose p so this times d sqrt(2(d+1)) R is <=e0/2.
All required trigonometric approximations have bounded
polynomial bit algorithms: reduce the rational argument in
turns modulo one, use the alternating arctangent series at
1/5 and 1/239 in pi=16 atan(1/5)-4 atan(1/239) (twice the
tangent doubling identity and then subtraction), and Taylor
series with factorial remainder on [-7,7]. Compute with
sufficient guard precision, e.g. first pi and the sine/cosine
to p+20 bits on reduced turns, and use rational interval
endpoints for the tests. No exact real draw or equality oracle
is used.

The rational site evaluations have polynomial bit size before
reset. For the other e0/2 use the prefix gauge above on the
*new* product, leaving its last column unnormalized. Round
each real and imaginary part to a dyadic grid of step 2^(-p0)
with

    h0 = 2 D 2^(-p0) <= 1,
    2^B T h0 3^T (2(d+1)R+4) <= e0/2.

Indeed each fixed-letter matrix perturbation has operator norm
at most h0. Before rounding each interior site has norm <=2
and the last norm is <=sqrt(2(d+1))R. Telescope at a fixed
word and multiply by the square root of the number of words,
at most 2^B. If the function vanishes exactly, use zero.
The prefix bases can be built independently at each cut
with the Gram matrices of the evaluated list *before*
rounding, as in history rewrite Section 7. Bit costs are
polynomial in the reset size at the start of the step, not
an iterated bound on successive inversions. The selected
plans must themselves have polynomial-bit coefficients and
polynomial cost at this reset precision. The Section 3 plan
has these properties.

**Probability of a useful stop.** After J updates let E be
the event of a stop (word or failed optimization). The mass
expectation on paths not yet stopped, *without renormalizing*,
is at most

    (1-gamma)^J 2^B + 1/1024 < 1/256

by (170.7) and removal of nonnegative contributions. For one
fixed genuine w*, the expectation of the frozen clipped log
is at least -1/64. It is at most log R on stopped paths.
On other paths use

    log max(1/2,|A(w*)|) <= -log 2 + 2 ||A||^2,

since log(2x)<=2 x^2 for x>=1/2. Hence

    Pr[E] >= (log 2 - 1/64 - 2/256) / (log R + log 2)
           >= 1/(2 (1+ceil(log2 R))).                        (170.8)

Thus at most 2(1+ceil(log2 R))(n^2+1) independent attempts
miss **both** outcomes with probability <=2^(-n^2). This
is a lower bound for reaching a stop, not for the verified
price response alone. A stopped branch may exhibit b<2 beta.
Under a uniform sufficient-gain theorem on the reached
non-exit states one would get a verified response with the
same probability. As usual the compiler must verify every
response and use the stated exact fallback; the bound on
the probability matters for comparison of descriptions, not
permutation correctness. The small probability of no stop
does not excuse accepting an unverified response.

## 5. Scope and next obligation

A simple family shows why it is useful not to restrict each
site variation to vanish separately. Use two binary sites,
constant initial product 1, protected pairs 00 and 11. At
matching bits choose first derivatives a_x and -a_x at the
two sites respectively. The derivative vanishes on the
protected pairs, but a nonzero individual derivative there
is not itself legal. To get a nonzero mass slope, take the
initial left factor (2,1) and right factor (1,2), and
multiply them by (1+a_x z) and (1-a_y z). With a_0=1,
a_1=0 the derivative of the amplitude is nonzero only
off the diagonal, with entries 4 and -1 there. Its inner
product with the amplitude is 15. The true entries become
2(1-z^2) and 2, so a first-order certificate would **not**
authorize an unprotected deterministic step. On the other
hand any one-site derivative with these true entries fixed
is zero. This finite example concerns the update rule only.

What remains is to obtain a sufficiently large projection
in (170.5) on every failed exit, or a complementary update
when the projection is small. A zero gradient is possible
for the initial rank-one product if the available identities
are only coupled conditions. Q169, ordinary rank expansion
when a record fits, or the independent phase sweep are
different options. The present theorem does not show
sufficiency of this menu. It is an unconditional search
result for any fixed polynomial length bound, not a proof
of the full reversible description comparison.

## 6. Finite checks

Python 3.14.4, standard library, deterministic inputs from
the root of 146675c with the drafts:

    python3 -B experiments/20261219-xio-direct/check_biased_tangent.py

[Record](biased-tangent-results.json): 4,923 exact Laurent
coefficient calculations, 1,152 choices in the radius bounds
and the two-site example with lambda=1/8, radius=1/16 at
mass 406849/16384 < 25. Eight midpoint integrations at 8,192
points per circle are numerical consistency checks only. They
are not used as evidence for the integral inequality.

[Q171](mixed-tangent.md) permits a stronger certificate:
the first-order cancellation need only hold after **adding**
the variations from several different bounded layouts.
