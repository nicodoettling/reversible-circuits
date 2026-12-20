# Q98. One usable block among many: a direct computational amplification

20 December 2026. **Author proof of a quantitative transfer
for unrestricted input formulas.** [December B](plan.md),
[numerical issuer Q90](plain-pivot.md). The bound is for the
actual distribution of complete programs. The construction
does not yet prove that the one-block term has the required
value. It is not taken as an assumption.

There are two changes to Q90. Generate many independent small
numerical blocks, accumulating their row masks into **one**
common row field. The spelling comparison works when *any one*
of the blocks is generated in a particular way. Then a constant
one-block computational gap strictly below 1/2 suffices; no
statistical estimate on that block, no negligible one-block
estimate and no restriction on the input tables are needed.
The one-block comparison is on numbers drawn before seeing any
circuit or public evaluation matrix. A separate illustration
below has no zero-to-uniform tag switch either.

## 1. Independent signed records

Here all distributions have finite support in a public m-bit
space, m=poly(N). Tests are nonuniform. Write D f for the
sum of a function f against a signed record D, and ||D||_1
for its total absolute mass, **twice** variation for the
difference of two probability laws.

**Approximation lemma.** Let ||D||_1<=B, B a fixed constant
>=1. Fix a size s and 0<e<1. Suppose |D f|<=r for every
sign-valued circuit of size at most

    poly(s,m,B,1/e),     0<=r<=B,                                 (98.1)

with the enlargement specified below. There exists a signed
measure K, possibly inefficient and not positive, satisfying

    ||K||_1<=r,    |(D-K) f|<=e   for all size-s sign tests.      (98.2)

No algorithm will need K. Include complements in the class,
paying one final gate. If (98.2) fails, the finite minimax
theorem applied to the signed tests versus the convex hull of
the positive and negative point masses of weight r gives a
convex combination h of the tests with

    D h > r ||h||_infinity + e.

Indeed maximizing K h over this ball gives exactly the first
term on the right. For r=0 take the zero measure. Set
t0=e/(4B). With q0=ceil(4 (m+2)/t0^2) independent draws
from the combination, their mean g is uniformly within t0 of
h for some choice of the draws: apply the bounded-sign tail
2 exp(-q0 t0^2/2) and sum over 2^m strings. Therefore

    D g > r ||g||_infinity + e/2.

In particular g is not zero. The test g/||g||_infinity is a
convex combination of sign tests of the enlarged size: compute
the integer sum of the q0 signs and compare it with a fixed
threshold. If the largest absolute integer sum is L, uniform
thresholds from -L+1 through L and the rule "+1 iff sum >=
threshold" have expectation sum/L. L and the circuits may
be fixed nonuniformly. Size O(q0 (s+log(q0+2))) with ordinary
integer additions suffices. This contradicts (98.1); no
enumeration of m-bit records by the construction is involved.

**Tensor bound.** For t independent records the signed product
D^tensor t has absolute expectation at most

    r^t + e sum_(j=0)^(t-1) B^j r^(t-1-j)                         (98.3)

on any sign test whose one-coordinate restrictions have size
s. Replace each D by K and telescope, fixing all other records
and charging their absolute masses. This does not require
sampling even a single K. It applies also to randomized tests
by fixing their independent tapes. An acceptance test in [0,1]
can be used with the same bound, by taking a mixture of a sign
test and constant +1. One cannot take a t-th power of a stated
computational gap without the enlargement or a separate proof.

## 2. A union of successful comparisons

Let P_0,P_1 denote two experiments which first take k independent
blocks of a probability law mu. Everything after that, including
the other context and the requested test, is a bounded map from
the blocks and independent randomness, of size poly(N) at the
chosen budgets. Denote the two acceptance maps by f_0,f_1.
They may differ arbitrarily. Fix t<=k and a signed mixture

    V = sum_j a_j nu_j,     sum_j |a_j| <= W,     B=1+W,

of probability laws nu_j. The following is the property to
**prove** for a particular generation mechanism:

* For each ordinary product made from the first t blocks by
  using mu or a nu_j in each place, with at least one nu_j,
  and mu in the remaining k-t places, the absolute expectation
  of f_0-f_1 is at most alpha. The choice of the distinguished
  index and comparison pair is fixed before sampling. The
  nu_j's can depend on that index.

Take D=mu-V, and let r be an upper bound as in (98.1).
Then the original pair has gap at most

    (B^t-1) alpha
      + 2 r^t + 2 e sum_(j=0)^(t-1) B^j r^(t-1-j).               (98.4)

Indeed the expansion of D^tensor t contains mu^tensor t with
coefficient one. Each remaining term has at least one usable
block. The sum of their absolute coefficients is <=B^t-1.
Apply (98.3) to the two maps after averaging the unused blocks.
The actual sampler always uses mu; negative coefficients occur
only in this identity. In the simple case V=nu one can take
r=2 beta for the ordinary Boolean acceptance gap beta between
mu and nu. Testing just a marginal or just one address will
not do.

**Rates.** Set k=n^2 in the actual algorithm, N=2^n. Suppose
alpha is negligible in N at every enlarged poly(N) size, W
is bounded, and r<=r0<1 for a fixed constant r0 at each such
size eventually. For *each desired exponent* c>=1 in the
proof take t=ceil(C_c n)<=k with r0^t<=N^(-c-3), and a
dyadic e<=N^(-c-3)/(t B^t) with 1/e polynomial in N. The
enlargement in (98.1) is still polynomial in N (depending on
c), and B^t is polynomial in N. Equation (98.4) gives
negligibility. The issuer does **not** choose c or t. Expanding
all k blocks would cost B^(n^2) and would not justify this
conclusion. This proof differs from [Q14](vanishing-cover.md):
here every nonempty set of inserted blocks works, and the
small term is a computational product, not a variation norm
of the original blocks.

## 3. Application with a common plaintext row field

Use [Q90 Sections 1-2](plain-pivot.md), for n/4<=h<=n-3,
I=2^floor(h/2), J=2^ceil(h/2), and **all** its raw scalar
formulas. Fix Q=p^4, p=2^ell, ell=2 ceil(n^4/2), M=F=p^3,
D0=p^2, B0=2^(n^2), H=2^(4n^2), E0=2^(2n^2), d=n^C for the
fixed sufficiently large exponent there. Boxes of width W
are uniform on [-W/2,W/2) in integers. Use canonical residues
for the inner modulus p and write

    T_i(j) = X_i A_j + (p/2) f(i,j) + e_ij mod p,  |e_ij|<=E0.

T,A are evaluated from the raw record P, X_i a d-row used
only in generation. The proof uses the raw one-row comparison
b_raw under Q29's ordinary dyadic inputs with **no** other use
of the selected coins, the other rows regenerated on the
supplied matrices. It is at the enlarged nonuniform sizes.
No part of a later comparison is assumed here.

A block is (Z,L) of sizes I by w and w by J over Z/Q,
w=(d+1)4ell. It must be possible to draw the honest law mu
before P and independently of it. Sample k=n^2 blocks and
independent uniform w by d matrices S_b. Issue P, each Z_b,
one common row field R and the k column fields C_b:

    R_i = M X_i - sum_b Z_b[i,:] S_b + D_i,
    C_b[:,j] = S_b A_j + L_b[:,j],                               (98.5)

where D_i are independent d-rows of D0-boxes. No L_b, S_b or
private error coordinates are separately transmitted. Read
one on [Q/4,3Q/4) in the standard residue of

    M T_i(j) - R_i A_j - sum_b Z_b[i,:] C_b[:,j]
      = (Q/2) f(i,j) + M e_ij - D_i A_j - sum_b (Z_b L_b)_ij.    (98.6)

Require |lift (Z L)_ij|<=Q/(16 k) on every honest tape.
Then (98.6) is correct everywhere eventually, since
M E0 + d D0 p = o(Q). In particular all zeros on the tapes
are allowed. This is a fixed-shape five-state program of
length <=2^(h/2+o(n)) as in Q90: the additional poly(n)
terms are summed in balanced integer arithmetic at depth
O(log^2 n) above address lookups, retaining the low bits.
Unfold the shallow circuit with Q93's whole-product rule,
rightmost first. Nonpublic row choices are evaluated by
disjoint row scans; likewise for the columns. The length
can be padded to a public fixed budget. Generation, including
the other context and exhaustive product checks, is poly(N)
for all the explicit laws below. This is the general scalar
stage, not by itself the physical permutation compiler.

Here is a class of **usable** blocks nu_a for a selected
row a. Before any raw fields draw a numerical pair (Z,u),
u a w-column, with arbitrary side randomness independent of
the raw generation. Suppose

    Z_i u = M 1[i=a] - eta_i mod Q,      |lift eta_i|<=B0.        (98.7)

Generate independent H-boxes h_j and D0-boxes l_j and set

    L[:,j] = L0[:,j] + u (h_j+p l_j),                            (98.8)

where L0 is arbitrary given the earlier block coins, without
the boxes. This law concerns the block (Z,L) alone. Neither
the proof direction u nor L0 need be supplied to a block test.
The truth table is not involved. Use efficiently generated
distributions with common public sizes for every law in the
expansion. The claims also hold with all numerical tapes of
the other blocks fixed, when they are independent.

**One usable block is enough.** In any product from Section 2
pick one such occurrence b and replace only S_b by S'_b+u X_a.
This is an exact reindexing of an independent uniform matrix.
In R the contribution M X_a cancels on row a and the extras
on all rows are eta_i X_a. Remove these by translating the
fresh D_i boxes, costing <=I d B0 p/D0. In C_b the remaining
use of X_a is u (X_a A_j+h_j+p l_j). Write

    T_a(j)-(p/2) f(a,j)-X_a A_j = e_aj + p c_j,

where |c_j|<=d p+3. Translate the h,l boxes to replace X_a A_j
by T_a(j)-(p/2) f(a,j), costing <=J(E0/H+(d p+3)/D0).
These are joint costs before release. In particular the
kernel producing C_b uses the *translated* boxes; it must
not also emit the old L_b. All other C fields, including other
usable blocks, can be computed using P and independent coins.
The modified record uses only P, the common row of f, the
other rows' generation, and independent auxiliary coins.
Apply the raw comparison and undo on the other spelling.
Thus every required product has

    alpha = b_raw + 2 I d B0 p/D0 + 2 J(E0/H+(d p+3)/D0).        (98.9)

No alpha is charged per additional usable block. This argument
does not work with separately issued R fields containing one
copy of M X per block. It is exactly the common sum in (98.5)
that lets a single change of variables remove the selected row.

For (98.3) the sign tests operate on *one* numerical block:
hardwire the others, choose one spelling, and run (98.5) and
the entire requested test. Use standard fixed-length numeric
decoding on every bit string, even off support, and a public
default for malformed input. Fix all independent coins. This
does not give out L in the spelling switch. There, first
take expectations over all ordinary products in the signed
expansion. The conditioning in the product bound is not used
to justify (98.9).

## 4. A single residual term with no raw input

Here are explicit zero and active block laws for the above
inequality. G is the (d+1)-coordinate binary gadget at Q.
Sample t a uniform d-column, a_i independent uniform d-rows
and eta_i independent B0-boxes. For a fixed c=0 or 1 set

    y_i = a_i t + eta_i - c M 1[i=a],
    Z_i = bits(a_i,y_i),                 u = G^T (t;-1),
    L_j = F_j + u (h_j + p l_j).                                 (98.10)

Use (98.8)'s boxes and independent columns F_j of F-boxes.
The law at c=0 is mu; it does not depend on a. The law at
c=1 is nu_a. Direct multiplication gives Z_i u=c M 1[i=a]-eta_i.
Uniformly on every tape, using M p=Q, the lift of any entry
of Z L is bounded by

    w F + M H + B0(H+p D0) = o(Q/n^2).

Thus (98.5) is a working general bit issuer and both block
types satisfy the same reading margin. No scalar comparison
has been invoked for this assertion.

The only difference between the two block laws is the
translation of one y by -M, **keeping L exactly as generated**.
By permutation of the iid row slots it suffices to bound the
Boolean gap beta for a=1. The test receives just (Z,L) in
either case. It does not receive a circuit, raw data, either
secret, or either set of boxes; it can hardwire any independent
context at the specified sizes. No column table A appears
in this term. There is also no change to the law of L and
no t to be generated from a supplied noisy response.

Use r=2 beta, W=1 in (98.4). Telescope the resulting bound
over I input-row changes and over the specified poly(N)
fresh calls at their actual enlarged sizes. Consequently
a **proved** bound beta<=1/2-c0 for any fixed c0>0 would
suffice for negligible scalar comparison, via Section 2.
In particular the numerical inequality makes sense even
without such a bound. One may use different active laws for
different a, or a bounded signed combination from Section 2,
subject to the same usable-block check. The argument does not
replace this term by an assumption of security with auxiliary
information.

**Checks on what is proved.** Without L the comparison of
Z alone is bounded by twice b_sel in Q90 Section 1 via the
common uniform labels, with the extra modulus-Q ordinary
input there. On deleting the response coordinates the laws
of the remaining a_i and L are identical. These observations
do not combine to a bound on beta. In the actual publication
L affects all printed columns and cannot be dropped. Q90's
L_a to L_a^+ comparison is not used. Neither (98.10) nor a
different efficiently generated family of usable blocks has
been proved to meet the requisite joint bound here. The
separate array and endpoint obligations remain. Thus this is
a proof of amplification and exact bit functionality, **not**
a full comparison B sampler or a new permissible premise.
