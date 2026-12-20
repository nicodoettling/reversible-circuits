# Binary route: joint line parities and sparse erasures

2026-12-19, base 55749c98b892df5026e5db3920b08ad8f8d033fa plus
the uncommitted [Q9](../common-affine.md). Independent author proof,
not reviewed. [Checkpoint](halfway.md). **Verdict: keep, partial.**

* **Proved:** a short, exact joint publication for Q9 with identical
  full laws on equal tables if both inputs have at most 63 exceptions
  per square of rows per column. A more general sufficient condition
  is in Section 3. No computational premise is used for this result.
* **Proved:** on arbitrary capped inputs the same price buys correctness
  with an explicit sparse residual. Under a one-row switch, only a
  tie among 126 other line tests can change that residual. The changed
  row's own residual never changes.
* **Conditional reduction:** for unrestricted loads it suffices to
  publish a short **superset of the intersection of 64 given lists**,
  under the particular comparison in Section 5. No evaluator is
  requested of this subroutine. Its private construction is **unresolved**.
  The Q9 estimates do not establish the fixed load restriction.

## 1. Target and parameters

This is the scalar publication in Section 5 Step 2 of Q9, under
[December comparison B](../plan.md), not the November uniform bridge.
N = 2^n, n/4 <= h <= n, b = ceil(h/2), a = h-b, c = b+o(n),
I = 2^a, M = 2^c. In F2 the given operands are H of shape r by M,
rows u_i of length r and exception sets L_i of size <= s. Write

    E_ij = 1[j in L_i],     H_j = H[:,j],     B_ij = u_i H_j + E_ij.

The product on address (i,j) must act as a specified 5-cycle on one,
identity on zero, on all five states. Instructions are constants or
one-bit choices in A5; rightmost acts first. The comparison includes
all instructions, all public tables, other rows and public parameters.
Use Q9's fixed locality d, m = floor(b/(512(d+1))), k = 2^(8m),
s <= 3 M 2^(-m), and its actual height r <= (3k+1)^d+k+1.
We use the last bound, not just the looser 2^(b/32).

Let D be a fixed power of two, R = 2D-1. Below take D = 64 (not
Q9's circuit depth). For Q = 2^t, Q >= R, 2t <= a, partition rows
by their high a-2t bits into squares of A = Q^2 rows. Use
t = floor(m/2) unless stated otherwise. Within a square identify
the remaining bits with (x,y) in F_Q x F_Q.
Use R distinct fixed slopes v; the line index is y+vx. Each line
has Q rows. Two lines through i of different slopes have only i in
common by subtraction. Multiplication by a fixed slope is binary
linear. A field basis can be fixed uniformly by enumerating monic
binary polynomials of degree t and testing irreducibility by trial
division up to degree floor(t/2), polynomial in Q. Existence also
follows by taking the Q distinct roots of X^Q-X in a splitting field:
they form a field, and for t>1 the union of proper subfields has
size at most sum_{l=1}^{floor(t/2)} 2^l < Q (a subfield of order
2^l consists of roots of X^(2^l)-X). Degree one is immediate.

## 2. A joint publication

For square g, slope v, line l and column j, publish the bit

    C[g,v,l,j] = sum_{i on this line} B_ij.

For row i abbreviate its R incident entries by C_iv(j).
The following quantities are compiler intermediates, not separate
public fields:

    a_iv = sum_{w on this line} u_w,
    P_iv(j) = C_iv(j) + a_iv H_j = sum_{w on this line} E_wj,
    Z_iv(j) = P_iv(j) + E_ij = sum_{w on this line, w != i} E_wj.

Write Maj for majority on R bits. If w bits are one, the degree-D
elementary symmetric polynomial on them has value binom(w,D) mod 2.
This equals 1[w>=D] for 0 <= w < 2D: the coefficient of X^D in
(1+X)^w is zero below D, and above or at D use
(1+X)^D = 1+X^D and w-D < D. Thus Maj has degree D. Complementing
every input complements Maj. In particular

    F_i(j) = Maj_v Z_iv(j),
    T_i(j) = u_i H_j + Maj_v P_iv(j) = B_ij + F_i(j).             (1)

The residual F_i depends only on other rows' flags. If at most D-1
rows in the square are marked in column j, then F_i(j)=0 for every
i since the other points on the incident lines are disjoint.

Here is how to publish T with a law independent of the expansion
among those with the same readings on the retained columns.
Allow an optional public set K_g of erased columns per square (empty
for now). For each row form the public feature table Phi_i whose rows
are indexed by pairs S subset of slopes, J subset of [r], with
|S|+|J| <= D. On column j the entry is

    product_{v in S} C_iv(j) times product_{l in J} H_lj.

Empty products are one. Expand the **given** formula for T_i in (1),
substituting C_iv + a_iv H into Maj. Reduce powers of bits to first
powers, obtaining a coefficient vector w_i. By construction
w_i Phi_i = T_i. Print instead

    wbar_i = w_i + uniform element of
             {z : z Phi_i[:, outside K_g] = 0}.                    (2)

The compiler computes a basis of this homogeneous public nullspace
by elimination and uses independent fair bits on the basis, fresh
per row. This is bounded polynomial work in N. It uses no unknown
representation, inhomogeneous fitting or comparison witness. Do not
print separate fields for the original coefficients, line sums of
u, nullspace coins or intermediate values. The reader evaluates
wbar_i Phi_i; see Section 4 for the order of operations.

With K empty, XOR the result with a sparse list of the true positions
of F_i in increasing order, padded to a public cap. This always gives
B_ij. For each such position at least D other rows among the R(Q-1)
neighbors have marks. Counting incidences gives the deterministic cap

    |supp F_i| <= min(M, floor(R(Q-1)s/D)).                         (3)

With erasures, require K_g to contain all j where some row of g
has F_i(j)=1. Then omit the residual completely, store the actual
bits B_ij at j in K_g, and select these on membership. Outside K_g
equations (1) and (2) give B_ij. Inside K_g the polynomial reading is
ignored. It suffices to erase every column of square load >= D.

## 3. Full comparison and its boundary

**Proved.** Fix H and any two inputs with equal B, even if they differ
on several rows. C is identical. If K is empty and F agrees, both
coefficient vectors at row i have the same image B_i+F_i and hence
define the very same coset in (2). The residual lists are identical.
The conditional law is the product of those uniform cosets across
rows. Therefore the entire publication, including every deterministic
instruction compiled from it, is identically distributed. This proves
zero gap, including with both operands given and arbitrarily many
independently generated copies. The load <= 63 claim follows from
F=0. For a common erasure set covering both inputs, the same proof
applies with image B_i restricted to the unerased columns, and the
stored exceptional values agree too. No independence of line tables
across slopes or columns was used.

For the specific one-row change at row w, put
delta_j = (u_w + u'_w) H_j = E_wj + E'_wj. The residual of w is fixed.
For i != w there is no change unless i,w share a selected line v in a
square. If they do, this line is unique; the exact difference is

    F'_i(j) + F_i(j)
      = delta_j * 1[sum_{v' != v} Z_iv'(j) = D-1].                  (4)

The sum inside brackets is an integer. Only the v input to majority
can toggle. Thus the proof works at any load where these ties are
absent on changed positions, even if some residuals are nonzero.

For scale, in Q9's ordinary row generation at fixed j conditional on
the common seed matrix, different rows' raw flags are independent
and each is at most d k^(-1/2) in probability: a flag requires a
light perturbation in a public dependency set. This statement is
before capping, and does not condition on the programmed pad.
For the other R-1 lines in (4) the relevant sets of rows are disjoint
and exclude w. Write rho = min(1,(Q-1)d k^(-1/2)). A union bound
over D-1 lines bounds a tie by binom(R-1,D-1) rho^(D-1).
Conditional on the seed matrix these other rows are independent
of the changed row's original flags and fresh pad noise. A bound on
the probability of **any** residual change in this switch is therefore

    min(1, R(Q-1) M (d+1) k^(-1/2) binom(R-1,D-1) rho^(D-1)).       (5)

This uses raw flags and charges Q9's cap events separately. Even
without a tie estimate, (4) restricts the changed rows to R(Q-1)
neighbors. Equation (5) does **not** give the needed negligible
bound at these parameters. In particular M has exponent about
512(d+1)m in base two, whereas for t=floor(m/2) the rho power
contributes only about -3.5(D-1)m. No amplification is inferred.

Boundary checks: with no marks, P and F vanish. With one mark it
appears on all R lines at that row and at most one at any other
row, giving exact readings for D>=2. At the load boundary, choose
one other marked point on each of D distinct incident lines of an
unmarked i. Then F_i=1, while deleting the last point gives F_i=0.
This checks the strict threshold and tie formula. Zero or repeated
H columns, zero-dimensional kernels and erasing all columns cause no
algebraic exception: (2) may simply return w_i if unique. No small-n claim
uses more directions than exist; before the parameters fit use a
canonical complete bit table with common finite padding as in Q9.

## 4. Count after five-state expansion

The number of entries of a coefficient row is

    L = sum_{j=0}^D binom(r+R,j) <= O_D((r+1)^D).

Evaluate the polynomial as

    XOR over S of
      (product_{v in S} C_iv(j)) AND
      (XOR over J of wbar_i[S,J] * product_{l in J} H_lj).         (6)

The second parenthesis uses row lookups of arity a and column lookups
of arity c. One may precompute each displayed H monomial table. For a
fixed slope the C lookup uses a-t+c address bits (square, line index,
column). The line index is a fixed binary linear map of the low row
bits. The first parenthesis is used only once per S up to constant
factors, **not once per J**. The number of S is bounded by 2^R,
independent of n. No table of all row-specific feature values is
printed.

For clarity, a bit lookup uses a concatenation of equality programs
for its true addresses since at most one fires. With balanced ANDs,
negations and the linear address maps, each address costs poly(n).
An AND uses the commutator of true cycles renamed (01234),(02431),
giving (03241) on true/true and identity otherwise. NOT uses inversion
and a constant. Renaming is conjugation of the choices, so preserves
even instructions. For linear-cost XORs turn a true cycle into the
involution p=(01)(23) using two copies: a=(02134) and a^(-1)p are
both 5-cycles. Concatenate the resulting programs so the output is p
on odd parity only. Multiply two copies of that whole product, the
second conjugated to use (02)(14) instead of p; their product on odd
parity is a 5-cycle, renamed back as needed. This counts actual copies
and inverses and works on every initial state.

Thus for T slots per row, either for the sparse residual or the
erased positions and their values, total program length is at most

    poly_D(n) [ (I+M)L + IM/Q + I(T+1) ].                           (7)

A slot uses a live flag, c offset bits and, if needed, a value bit
looked up by row. Compare each live offset with the column using
balanced equality, then use parity to combine mutually exclusive
matches for the membership flag and value. Select the override with
constant extra depth. The bound also covers the raw public tables,
labels and fixed padding. No cap-dependent length leaks are needed:
use a common upper bound and identity instructions. All enumeration,
matrix operations, sampling, compilation and verification are bounded
by poly(N) for fixed d,D; in particular dense Phi_i is compiler-only.

For D=64, L <= O_d(2^(512dm)) <= O_d(2^(b d/(d+1))).
With t=floor(m/2), (3) gives T=O(M 2^(-m/2)), using a fixed cap
from the parameters. Since min(a,c)=b+o(n) and b=Theta(n), (7)
is at most 2^((1-xi)(a+c)) eventually, for example with
xi = 1/(8192(d+1)). On the restricted domain the residual may be
omitted. For r only bounded by 2^(b/32), one can instead take D=16
and assert load <=15. Taking D to grow with n is not justified by
(7): both the rank power and the slope constants were budgeted.

## 5. A sufficient local cover task

**First open step, not an assumption.** Keep D=64 but use
t=floor(m/512) in this section. Take a fixed set U of D rows in
one square. Seek an algorithm with bounded poly(N) work and fresh
coins, given H, these row indices and just their supplied (u_i,L_i),
returning a set K_U with

    intersection_{i in U} L_i  subset of  K_U,
    |K_U| <= T0 = ceil(M 2^(-m/2)).                                (8)

It may overcover by any positions and need not give bits at those
positions or compute a five-state program. Require (8) on capped
inputs. T0 >= s eventually. If necessary a compiler can verify (8)
and on failure substitute the exact intersection, charging the
failure probability on each endpoint of a local comparison.

The desired comparison is only for the programmed Q9 Section 5
Step 2 distribution with changed row w in U. In that proof both
sets of operands are given. Compare the output set K_U in the two
calls using **one** representation apiece, jointly with the common
context, including both supplied tuples of operands, the other rows
and both descriptions. Only K_U is generated differently. Require
gap at most nu at surrounding nonuniform poly(N) test sizes, uniformly
in the descriptions, contexts of the Q9 hybrid and indices. This is
an averaged requirement over the specified Q9 draws; give a common
dummy in this comparison if either full tuple is over cap. This
convention is for bounding the good-pair contribution, not an
instruction to the issuer to consult the other tuple. No call gets
the other representation or the programmed witness from a primitive
challenge. No security property of a cover algorithm is assumed here.

**Proved reduction.** Call this algorithm independently on each
D-subset in each square. Erase the union K_g of their sets in square
g. Any column of load at least D is covered by the call on some D
marked rows. Hence Section 2's erasure mode is exact. The union has
size at most

    T = binom(A,D) T0 <= 2^(128t) T0 <= 2 M 2^(-m/4).

The raw calls can be discarded after deduplication and sorting.
Equation (7) still gives a fixed saving, e.g.
xi = 1/(2^21 (d+1)), since the slowest saving in base-two log
length is now t up to lower-order terms. Each algorithm calls at
most (I/A) binom(A,D) local routines, polynomial in N.

Here are details for the **joint** law. Keep the common dummy on
over-cap pairs throughout this proof, without conditioning on cap
success. Compare the entire ordered array of local covers, changing one
affected call at a time. At most binom(A-1,D-1) calls contain w.
The comparison context supplies both tuples, so the surrounding test
can generate every other call in its designated mode using fresh
coins, including calls with overlapping rows. The cover array has
gap at most binom(A-1,D-1) nu with that context. There is a common
efficient postprocessing on this enlarged context: form each union,
choose the first of the two supplied full tuples for which all
residuals outside the unions vanish, and apply (2) in erasure mode
to that tuple. Use a dummy if neither passes. On either endpoint
its own tuple passes. If both pass, Section 3 gives identical laws
for their entire outputs given the covers. Thus this postprocessing
has exactly the required endpoint laws, even though a union drawn
on one side need not cover the other side. The two-tuple choice
is used only in the proof. A mixed array need not cover either
tuple. The test size includes all these operations.

Consequently for a construction proving (8) and the stated comparison,
the contributions to Q9 (9.4) are

    eta = 0 on capped honest inputs,
    beta <= binom(A-1,D-1) nu

before the list overflows already charged there. Use the same
endpoint cap convention as Q9, with no old cap information retained
in Step 3. In particular there is no factor exponential in the
number of possible lists. For q0 independent scalar outputs the
additional cover term there is at most 2 q0 I binom(A-1,D-1) nu.
All remaining Q9 premises and steps, including the outer NCT
integration, would need their own checks. This is a sufficient
construction task, not a necessity claim.

One can take K_U to be the exact intersection for functionality
alone. No small nu is proved for that choice. Alternatively the
same argument with subset size 2 in (8) covers every load >=2
and uses only A-1 affected calls; this requests a cover of a larger
intersection. The 64-list version is intended to leave the issuer
more freedom. Neither variant is asserted private.

## 6. Scope

The proved portion uses the given Q9 algebra and size bounds,
finite-field arithmetic, and the explicit five-state identities
above. It concerns a fixed scalar table and equal representations,
not security of unrelated tables, a sampler for a uniform fiber,
or a full same-wire compiler. Only (5) uses the ordinary Q9 flag
generation. The construction and conditional reduction involve no
new hardness premise, recovery procedure, security experiment or
external compiler. No computational runs or sampler code changes.
