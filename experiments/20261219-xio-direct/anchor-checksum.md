# Q209. A single address, two free bits per step and checksum recovery

21 December, 146675c with direct drafts. [Contract](plan.md),
[trace reset](discovery-resume/trace-reset.md), [Q208](batch-deflation.md).
**Unconditional normal form and recovery algorithm.** The
checksum supply is an open search task, not a new assumption.
The input here is the full permutation table. This route does
not need simultaneous progress in a sequence of fitted residuals,
the capped sum in Q208, or a particular probability assigned to
a true spelling by a law on entire programs.

## 1. Fixed Toffolis and translations suffice

Use any fixed polynomial public source bound h>=1 for positive
distinct-wire NOT/CNOT/Toffoli words (controls unordered) on
n wires, N=2^n, rightmost gate first. For n>=4 we give a
single list C_1,...,C_m of **fixed, mandatory** positive
Toffolis in execution order. It depends only on n,h, not on
P. Every source permutation P has a representation

    tau_0, C_1, tau_1, C_2, ..., C_m, tau_m                      (209.1)

in execution order, where each tau is translation by an n-bit
vector, i.e. NOTs. Conversely every such setting is a literal
word with at most m+(m+1)n gates. Here m=O(h n^3).

For every original slot visit the entire gate alphabet in a
fixed order, enabling at most one gate in the proof. A NOT
only needs a translation. For an optional CNOT with control
a, target t and spare d use two copies of Toffoli(a,d;t)
with a translation toggling d by the enable bit between
them and another identical translation afterwards. The two
target increments add to the enable bit times a. For an
optional Toffoli(a,b;t) take another wire c and use

    optional CNOT(a;c), Toffoli(c,b;t),
    optional CNOT(a;c), Toffoli(c,b;t).

Use the same enable bit twice. The c increments cancel, and
the net change to t is exactly the enabled product ab. The
optional CNOTs may use b as their spare since it is restored
immediately. No initial values are assumed. Collapse adjacent
translations by XOR and use zero translations in gaps. This
proves the claim including internal blanks and the empty word.
Neither the enable-bit equalities nor the at-most-one rule
are imposed on the search. Enlarging the spelling space in
this way is harmless because every extracted assignment is
printed and checked as its **actual** word.

## 2. Exact one-track coordinates

Fix any x and prescribe the endpoint y=P(x). Write z_i for
the state of x just before C_i. **Every** sequence of m
arbitrary n-bit states occurs exactly once among (209.1)
with this prescribed endpoint. The translation vectors are

    x + z_1,   C_i(z_i) + z_(i+1) for i<m,   C_m(z_m) + y.      (209.2)

Here and below + is XOR on bits. Thus no random isolation
event, no cost for rejection, and no guessing of a second
trajectory is involved in this parametrization.

Track any other input x+d via its difference d from the
reference. If C_i has controls a,b and target c, one step
on the difference adds to coordinate c

    d_a d_b + u_i d_b + v_i d_a,        (u_i,v_i)=(z_ia,z_ib).  (209.3)

Indeed the translation cancels and the product at z_i is
subtracted from that at z_i+d. The other coordinates are
unchanged. Denote the resulting permutation by D_i(u_i,v_i);
it is one mandatory Toffoli and up to two CNOTs and fixes
zero. Thus the exact new target is

    D_m(u_m,v_m) ... D_1(u_1,v_1) = P_x,
    P_x(d)=P(x+d)+P(x).                                        (209.4)

Every setting of the **2m independent bits** is allowed.
All other (n-2)m coordinates of the trace are redundant,
even for *simultaneous* behavior on the entire domain.
Each control string has exactly 2^((n-2)m) original
translation assignments given the prescribed endpoint;
different control strings need not give different actions.
All (209.4) solutions yield a word for P by putting
translation x before the product and P(x) afterwards. Its
length is <=3m+2n. They can also be lifted by (209.2)
setting unused z bits to zero.

With x=0 there is one deterministic target. One may instead
try **all** N choices. Given one word for (209.4), changing
reference to x'=x+d replaces its control pair at slot i
by the pair plus the two control bits of the current
difference, propagated by (209.3). This invertible triangular
change uses only one n-bit running state. It has an inverse
by applying the same reference change in reverse roles
(the two tracked states have the same XOR difference).
It transforms a solution at x into a solution at x' and
acts on arbitrary control strings as well, normalizing the
resulting endpoint at the new origin. Thus tests of the
**same** assignment in different such coordinates do not
require independent assignments. A fixed number of joint
coordinate reads costs only a fixed number of n-bit states.

This reduction uses one trajectory differently from the
trace-reset algorithm. A transcript of the 2m bits specifies
a complete candidate, but it is not given. In particular
there is no claim that guessing one independent pair after
another has adequate probability.

## 3. Short queries and optional isolation

Put l=2m and identify a control string b with the polynomial

    F_b(X)=sum_(j=0 to l-1) b_j X^j

over a binary field K of size q, with b_j in {0,1}. One
query t in K asks about **one value** F_b(t), not the word.
This value has an accumulator of q states in our matrix
products: weight bit j by t^j and add it if present. In
particular restricting to a candidate field value adds
only one polynomial-width factor when q=poly(N). Conditional
on a reference change in Section 2, the sum is still
computable in width <=N q (up to constant factors).

If desired isolate a unique answer before asking any queries.
Draw independent integer weights w_j in {1,...,R} with R
the least power of two >=2l. Try every cost c=0,...,Rl,
using only assignments with sum_j w_j b_j=c. Keeping this
sum together with the field value costs <=(Rl+1)q states.
For any nonempty family of solutions of (209.4) the
minimum cost is unique with probability >=1/2. Indeed,
after the other weights are fixed, equality of the two
minima with b_j respectively zero and one is possible at
most at one weight w_j (ignore an empty side). Any tie
at the global minimum gives such an equality at some
differing bit. Sum l/R. No oracle for testing uniqueness or
for computing the correct cost is used. **Isolation is
not required in the next lemma.** It only supplies one
way to define which solution to look for.

## 4. A list at a small fraction of field arguments suffices

Let L>=1 be a polynomial-in-N integer and p>0 an inverse
polynomial in N, p<=1, with bounded polynomial-time rational
descriptions. Choose q the least power of two >=64 l L / p^2.
Use a polynomial basis, found for example by enumerating monic
binary polynomials of degree log2 q and testing factors of
degree <=half that degree. This works in polynomial time in
q. Take a fixed table of arbitrary lists A_t in K, |A_t|<=L.
Suppose that for **one** solution b of (209.4),

    |{t in K : F_b(t) in A_t}| >= p q.                           (209.5)

There is a deterministic bounded poly(N) recovery algorithm
from the table, with no advice on b or the good t. Test every
returned candidate against the entire permutation, not just
the listed data.

Proof. Let D=floor(p q/2). Find a nonzero polynomial
Q(X,Z) with monomials of weighted degree i+l j<=D, vanishing
at every (t,z) for z in A_t. There are >qL unknowns:
the rectangle 0<=i<=floor(D/2), 0<=j<=floor(D/(2l))
alone gives >D^2/(4l), and D>=p q/3 suffices. Ordinary
field elimination works. By (209.5), Q(X,F_b(X)) has
degree <=D and more than D roots, so is identically zero.

Here are explicit polynomial-time root-list details. Divide
out the largest common X power from Q's coefficients in Z.
For each root a of Q(0,Z), substitute Z=a+X Z' and again
remove the common X power. Continue with the new polynomial
for l levels, recording the successive coefficients. Keep
only a in {0,1}. A polynomial solution survives this process.
At a node the nonzero reduction Q(0,Z) has some degree d;
if a has multiplicity s, the new reduction has degree <=s.
Indeed writing Q(X,a+U) in powers of U, the coefficient
at U^s has nonzero constant term. After U=X Z' it gives
order s, while all powers above s have strictly higher
order. Different Z' powers do not cancel. Thus the sum of
degrees at the next level is <=d and the number of children
is <=d. No branching explosion is hidden. Polynomial degrees
throughout are bounded by D+l deg_Z Q. A final list
member need not be a polynomial root; testing (209.4)
suffices. This proves the claim.

## 5. Soft information: one bit or even an unsigned subspace

Here is a version that charges the **mean squared size** of
all proposed responses. These parameters replace the choices
in Section 4. Let A(t,z)>=0 be rational scores, or square
roots of nonnegative rationals. For the algorithm use rational B
and rational input responses (including g below), all effective
with polynomial bit lengths. The inequalities themselves also
make sense for real responses. Require

    sum_(t,z) A(t,z)^2 <= q B,       B>=1.
    E_t A(t,F_b(t)) >= rho                                     (209.6)

for one exact b, rho in (0,1] inverse polynomial in N and
rational. Take q the least power of two >=128 l B/rho^2,
with B polynomial in N. Use multiplicity

    M(t,z)=floor(2 A(t,z)/rho).

This uses exact squared comparisons, including ties. Require
all coefficients of U^i V^j with i+j<M(t,z) in the formal
expansion of Q(t+U,z+V) to vanish. These are homogeneous
linear conditions. Do not divide derivatives by factorials.
The total count is <=sum M(t,z)^2<=4 q B/rho^2. The same
weighted monomials now through degree q-1 suffice, since
(q-1)^2/(4l)>4 q B/rho^2. Substitution Z=F_b(X) gives
a polynomial of degree <q with root order >=M(t,F_b(t))
at each t. These orders sum to at least q by (209.6).
It vanishes identically; use Section 4's root algorithm.
This is the weighted interpolation argument specialized to
our controls. All arrays, degrees, constraints and work are
bounded polynomially in N.

**One bit.** Write <a,z> for the binary dot product in the
chosen field basis. An arbitrary table-only answer g(t,a)
in [-1,1] to the question (-1)^<a,F_b(t)> suffices if

    E_t | E_a g(t,a) (-1)^<a,F_b(t)> | >= rho.                  (209.7)

Use the absolute binary Fourier coefficients as A(t,z).
Orthogonality gives B=1. The orientation may be different
at each t, and the good b need not be specified. Each answer
only requires a public O(log N)-bit question. Even in the
streaming computation the requested parity is a **single
bit**: XOR the current bit b_j when <a,t^j>=1. The total
number of questions is polynomial in N. This is not a
request for a small circuit that predicts its own spelling.

**Unknown linear choice at each t.** Supply rational feature
vectors indexed by a, possibly completely different at every
t, spanning spaces V_t with mean dimension <= B. No bound on
their condition numbers is needed beyond polynomial bit
descriptions. Let chi_z be the vector a -> (-1)^<a,z>.
Use

    A(t,z)^2 = ||P_(V_t) chi_z||^2 / q.                           (209.8)

Compute by independent Gram bases. The characters divided by
sqrt(q) are orthonormal, hence the squares sum to dim V_t at
each t. Thus it suffices that on average over t, some
nonzero real combination, possibly chosen *using the true
answer* for the proof, has absolute correlation >=rho with
the desired bit after normalizing to mean square one
(use zero for an empty space). This is (209.6) because the
best normalized response is exactly the projection length.
No search for the coefficients or public choice of them is
needed. The entire question table is internal; no such
coefficients are emitted. B must be budgeted independently
of q, or the actual inequality q>=128 l B/rho^2 checked.

## 6. A concrete bank and implications

Here is a search rule, not a proof of (209.7) or (209.8)
coverage. For each x (or just x=0), with or without the
isolation restriction, use the four letters in (209.3).
Try unweighted control strings. Let Z be the indicator of
the chosen cost level (one without isolation), let R_b
denote the action of (209.3) on the differences, and set

    H(b)=sum_d [R_b(d)=P_x(d)].

Choose e.g. a fixed positive integer k and include, for
0<=j<=k, the following scalar tests f of b:

    H(b)^j,    H(b)^j [R_b(d)=e]  for all d,e.

One may include any fixed polynomial-size list of further
compact tests, for example responses arising during a
Q206-type projection on the full table. For each f, t
and a take the feature

    g_f(t,a)=sum_b Z(b) f(b) (-1)^<a,F_b(t)> .                   (209.9)

Allow feature-specific linear combinations, not products
over all features. The displayed menu has B<=(k+1)(1+N^2).
Use it without the constant character if centering is
desired, by subtracting each feature's mean over a before
fitting. Equivalently Fourier-transform the features, then
project coordinate vectors onto the span of the resulting
checksum histograms. Use (209.8) and the decoder. Also try
answers such as signs of individual (209.9) in (209.7)
as separate banks, where their rescaling is not linear.

These values are computed without enumerating strings:
one point-state permutation matrix per slot computes a
trajectory, a direct sum over d computes H, tensoring on
the same control pair computes a fixed power. Multiply by
the local sign and track the running cost if used. Sum the
four letter matrices at each slot before taking their
ordered product. Bit lengths for the displayed choices
are polynomial by counting terms, and the usual common
denominator and minor bounds apply to rational choices.
For fixed activation bounds there are only polynomially
many t,a,c,x and feature indices. Actual raw votes in
this bank concern the whole control string; the signed
sums are not claims about individual genuine trajectories.

**Transfer.** If the procedure yields (209.5) or (209.6)
for some solution with inverse-polynomial-in-N probability,
independent repetitions times n^2 divided by that probability
bound give negligible exhaustion in N. For an isolated
version it suffices that this rate hold on average over
successful isolation choices at their unique minimum level;
the algorithm simply tries every level. For deterministic
full coverage no repetitions are needed. The implication is
also valid for other polynomial-time banks with the indicated
size and coverage. No error allowance is used in verifying
a recovered candidate. On n>=4 translate before and after
(209.3), verify the full table, and pad to the public maximum
of floor(sqrt(N)) and 3m+2n+h+6. Use identity lengths 2 and
5 as in [Q32](fixed-subcubes.md); every required gap >=6
is representable. On exhaustion use padded source. For the
finite n<4 use Q32's canonical finite conventions, including
the one-wire parity exception and empty word at n=0.
Asymptotically the length is Theta(N^(1/2)); no arity or
activation information appears separately. Equal endpoints
have identical transcripts under the same coins until the
padded-source fallback. This bounds the gap of full words
even given both descriptions of different lengths against
nonuniform poly(N) tests, and a union bound suffices for
polynomially many fresh calls. Every tape is correct.

**First open step.** Obtain the indicated average checksum
signal for one common exact control string from the table
alone. A successful response for a different solution at
each t need not qualify. Likewise an isolated minimum
among true programs need not be an unusual cost among all
assignments. Neither the alphabet reduction nor the
small state cost of querying a parity supplies the signal.
No unrestricted comparison claim follows yet.

## 7. Exact finite checks

[Reference](check_anchor_checksum.py), [results](anchor-checksum-results.json).
From 146675c with direct drafts, Python 3.14.4, standard
library, deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_anchor_checksum.py

On four wires use all individual gates and blank, plus one
mixed word. The fixed schedule has 96 mandatory layers per
slot. Check the original and expanded endpoints and the
control changes on 7,680 ordered pairs of reference inputs.

Separately use three fixed Toffolis and all 64 possible
control strings on four wires. Choose a target by one
string, and compute the histogram of H on every checksum
by sums of one-track transitions. Compare all 4,096 bins
over GF(64) to enumeration. Use a finite soft list with
multiplicity two at a leading bin and one at the runner-up,
checking the **actual** number of interpolation constraints
and agreement rather than the conservative asymptotic
parameters. The true answer gets multiplicity 126 against
weighted degree 52 with 256 vanishing constraints. The
decoder recovers the unique verified answer, both for the
interpolant and for its square, where simple-root lifting
would be insufficient. This tiny family can also be searched
directly. It tests the algebra, not the general supply or
likelihood of accurate queries.
