# Exact selectors and an exact two-opening batch

20 December 2026. [Checkpoint](selector-checkpoint.md).
[December B](../plan.md), [Q76 Section 1](../independent-batches.md),
N=2^n, rightmost first. **Keep, partial.** Binary arithmetic.
Use only Q8's ordinary binary decision comparison and Q9's
ordinary local Boolean generator as in [shares](shares.md).
No comparison with a revealed decision-sample key is used.

* The empty/singleton selector can be **exact** with two factors,
  negligible public gap and no length or correctness exception.
  There is also an exact majority version on a much longer array.
* Apply that version to the entire seed matrix and the marker
  together. It replaces both axes of shares Sections 2-3 by one
  small common key. All cells are now exact, and the only batch
  control table is U. Even the mask matrices are row data. The
  public share alone compares by ordinary black-box changes.
* More strongly, the two full programs, **including** their private
  shares, can be transferred up to a single switch on identical
  public data. At that switch two independent uniform candidate
  keys give exactly equal whole answers at every row and address.
  The only extra mode bit selects one public column of row masks.
  There is no exceptional set of incorrect equations to absorb.
* Section 5 eliminates the private share by an actual homogeneous
  mask when the result has sufficiently small degree in these
  short keys. The bound is not established for Q76's generator.
  **No full Q76 issuer.**

## 1. Zero noise on a previous small set

Let k be a power of four, growing as a fixed power of M. Write
p=k^(-1/2). Use the ordinary comparison of [Q8 Section 1](../sparse-transfer.md)
at dimension k, rate p and up to L samples, gap eps at every
enlarged nonuniform poly(N) size. In this note L=poly(k).
For a fixed set D of <=k/2 among L positions, take a fresh
uniform L by 2k matrix A and an independent uniform 2k-vector x.
Sample e equal to zero on D and iid rate p elsewhere. Then

    (A, A x + e)    versus    (A, uniform)

has gap <=eps+2^(-k/2). This also holds with D and auxiliary
data fixed before this draw, and any translation determined by
those data. The statement exposes neither x nor e.

**Proof.** Write A[D]=[P|Q] with k columns in each part. Except
with probability <=(2^|D|-1)2^(-k), Q has full row rank, by
the union bound over nonzero linear combinations of its rows.
On this event form a right inverse J of the freshly drawn Q.
Take independent uniform y on D and z uniform on Q z=y (use
J y plus a uniform kernel element). With a formal uniform k-bit
first component x0, set

    x=(x0, z + J P x0).

At fixed P,Q,x0, z is uniform when y is averaged; hence this
is the required secret law and A[D] x=y. On the complement take
the ordinary challenge (W,b) and fresh uniform B, and set

    A[out]=[W + B J P | B],         response[out]=b + B z.

The matrix is uniform there by translation. The two J P terms
cancel for b=W x0+noise; for independent b the entire response
is uniform given A. Put y at D in both cases. This construction
uses only forward sampling and public linear changes of variables
on its own generated matrices. The bad-rank case costs its
probability, not an unbounded rejection loop. D empty uses the
ordinary comparison directly with the spare coordinates.

## 2. Two factors for one exact slot

Take L=r, k of order r^(3/4), rounded to a power of four.
Let h be zero or the unit vector at t. For j=1,2 take fresh
A_j,x_j as in Section 1 and publish

    A_j,    c_j=A_j x_j + h + e_j.

Use the following private schedule. Force e_1=0 on supp h,
otherwise independent rate p. For e_2 force zeros on
supp h union supp e_1, otherwise independent rate p. If that
set is larger than k/2, just use e_2=0 everywhere. Then

    (c_1 + A_1 x_1) (c_2 + A_2 x_2) = h                         (10)

coordinatewise on **every** tape. Conditional on the first
draw, replace the second public response first by Section 1,
then forget e_1 and replace the first response. For the cap,
the expected count of first errors is <=r/sqrt(k)=o(k);
the probability of at least k/2-1 is <=exp(-Omega(k)) by
the binomial subset bound. Thus for either h the public data
have gap <=2(eps+2^(-k/2))+exp(-Omega(k)) to independent uniform
arrays. This is not a switch revealing the two x_j. Conditioning
the second noise on the first is essential in (10).

The product can be computed before one final AND with U_m.
Even its formal expansion has only (2k+1)^2 row terms.
There is **not** a U column per coefficient. This already
avoids paying an inverse-power comparison error for the
selector. Below the same idea covers all the seed positions.

## 3. Exact inner share for every seed and slot

For general L and an integer t0>=1 with

    L k^(-t0/2) = o(k),

put q=2 t0+1, fixed. For any message s in F2^L take q independent
matrices and keys as above; use responses

    C_j = A_j x_j + s + e_j,             j=1,...,q.             (11)

Before draw j force zero noise on the positions already hit
t0 times. If there are >k/2 such positions, set the whole new
error vector to zero. Else draw iid rate p outside the forced
set. The majority of the q corrected responses is exactly s
everywhere, since each position can have at most t0 errors.

For analysis predraw independent errors and only delete proposed
hits. The number of positions ever reaching t0 is bounded by the
number having >=t0 hits among the original q independent draws.
The latter count is binomial with mean
mu<=L binom(q,t0) k^(-t0/2)=o(k). The probability of exceeding
k/2 is <=(2 exp(1) mu/k)^(k/2) for large k. Denote this bound
by zeta. Replace whole responses in **decreasing** order of j:
the later ones are already uniform, the earlier noises can be
drawn by the reduction, and the comparison at j knows the forced
set before drawing A_j. Thus the public array for the zero
message has gap

    e0 = q (eps + 2^(-k/2) + zeta)                              (12)

to uniform, also after any independent translation known in
the reduction. This is a joint proof, not a claim about a
generator given any of its secret outputs.

**Sizes for the actual batch.** Use delta=1/2 and

    r=2^floor(b/32),   w=2^floor(b/64),   l=4w,
    k=2^(2 floor(b/256)),   L=r(l+1),   t0=15,   q=31.

Thus L=O(k^6), k=M^(1/128+o(1)), and L k^(-15/2)=o(1).
The degree-saving
variant of Section 5 uses the same dimensions. All asymptotic
claims take b sufficiently large. Use independent w-bit seeds
and a fixed number of compositions of Q9's local generator
to M bits. As in shares, write F(s)=H(s) for the Q76 table
on l bits. It has constant local arity D depending on the
fixed composition. For uniform d, F(d) compares to uniform
at cost eta_R by the last independent additive stream.

For the real batch let s concatenate (S_i,0) across the r
input tuples. Use a fresh uniform M-bit table U. For the
simulated batch use s' in which only (S_t,0) is replaced by
(d,1) for an independent uniform tuple d; set U=Y_t+F(d).
This works for any supplied column Y_t. Generate (11) on
the indicated message. The reader first corrects by the
common private vector x=(x_1,...,x_q), recovering the tuple
and flag at its row. Its answer at m is

    F_m(recovered tuple) + recovered flag * U_m.               (13)

The real and simulated answers are exact, even on a capped
tape. The whole public first share, including the coefficients
and all q response arrays, compares at gap <=2 e0+eta_R:
replace (11) on both sides, then d is used only via F(d).
No coefficient bank, array of sparse corrections or separate
private selector key is used here. Both the message and the
flag are read with the same 2kq secret bits.

## 4. A single exact switch, with all other steps implemented

Here is the stronger comparison obtained by adding q public
columns of row bits. In this section the private data in a
reader are x and one bit a **common to the batch**. It is
convenient to use two public arrays C^0,C^1; they can
equivalently be stored as C^0 and one difference column per
repetition. Use one common A_j per repetition.

* Real: generate C^0 by (11) for s with keys x^0. Sample C^1
  uniformly independently. Take a=0, x=x^0 and U uniform.
* Sim: generate C^1 by (11) for s' with keys x^1. Sample C^0
  uniformly independently. Take a=1, x=x^1 and U=Y_t+F(d).

The private reader uses C^0+a(C^0+C^1) in place of C.
The **entire public setup** is

    P = (A_1,...,A_q, C^0, C^1, U).

No separate public program field says which branch was used.
The internal calculation at this stage is not a publishable
choice of private syntax.

Consider any bounded procedure J(P;a,x) for producing the final
programs. Even a procedure that takes the indicated key in the
clear can be handled in **all but the following one step**:

    Sample both copies of (11) on the same A, for s and s',
    with independent x^0,x^1 and independent private noises.
    Put U=F(S_t)+F(d). Compare

        J(P;0,x^0)               and             J(P;1,x^1).    (14)

For a sufficient guarantee, include P, s, s', t, both complete
keys and the noise draws in this comparison. The algorithms
themselves receive just their displayed inputs. Demand negligible
gap beta at the Q76 sizes, averaged over the specified iid inputs,
uniform t and all draws. The correctness requirement is on the
real law, not on this intermediate law. No such general J is
assumed. This is a joint randomization obligation for **two
explicit exact openings**, not a demand to compute one from
the other.

**Transfer.** Start on the real side. Replace U by F(S_t)+F(d)
at cost eta_R; d occurs nowhere in the rest of the real law.
Install C^1 by reversing (12) with translation s'. The C^0
keys and errors can be independently drawn on the challenge
matrices, including the particular A_j being replaced. The
error-cap rule uses only earlier noises of its own branch.
J only needs key zero's data. Thus this step costs e0. Make
(14). At each row, on every tape, the two unrandomized readers
have the same answers by the exact majority identity: outside
t they read S_i and flag zero, and at t the two bits are
F_m(S_t) and F_m(d)+U_m. Now replace C^0 by an independent
uniform array at cost e0, generating the full C^1 context as
before. This is exactly Sim. The total comparison charge is

    eta_R + 2 e0 + beta.                                       (15)

In particular there is no product of the number of row bits
and a per-bit error or disclosure probability. Equation (14)
is the only place where a *chosen private key* must change in
an already printed calculation. None of the ordinary comparisons
needs the keys of the branch being installed or removed.

**Price of the exact reader.** Use Q76's definition of a global
option (including the two constants). Each corrected bit is
the majority of 31 parities, each on at most 2k+2 selected
terms. The products with coefficients of A are row-only, so
O(k) global choices suffice per recovered bit. Use the fixed
double-transposition parity and whole-product conversions of
[shares Section 6](shares.md). For each of the D requested
positions scan all l row bits against the global address tests
for J_m. The local truth table is a constant number of further
global functions. This costs O_D(l k) global options, up to
poly(n), with fixed schedule and worst-case padding. Compute
the recovered flag separately, then AND the **whole** flag
with U_m and XOR at the end. This costs O(1) batch options,
not O(k) or O(l k). Equivalently a per-row supplied key could
be substituted offline before printing, at no larger price,
but that operation is not justified for comparison.

The raw price thus fits lambda=1/32, alpha=0, omega=1/2.
The private share has 1+62k bits. The memory of all r sets of
row data is O(r l k) plus U, and all arithmetic including
the homogeneous masking below takes bounded poly(N) work.
Small finite parameters can use direct tables outside the
asymptotic price claim.

## 5. Removing the key when the lift fits

Here is a concrete implementation of (14) up to a degree
threshold. It also shows precisely which growth the row-only
price does and does not remove. This is an algebraic statement
on the two given openings, with **no** decision premise.

Say each f_m on the D local variables has binary degree <=d.
Write z=(a,x) for the private variables of the reader. Each
corrected bit *before* majority is affine in z at one row.
Majority of 31 bits is the elementary symmetric polynomial
of degree 16: at weight w' it is the coefficient of X^16 in
(1+X)^w', the high bit for 0<=w'<=31 by repeated squaring.
Consequently (13) has degree <=16 max(1,d) in z, and the
only coefficient multiplying U_m has degree <=16 and depends
on i alone. This is a degree in the **common key**, not in all
r l original input bits.

Let Phi(z) be all squarefree monomials through this degree
including the constant, with length

    R <= (2+62 k)^(16 max(1,d)).

For fixed P define the public binary matrix D_P by expanding
the r M readings in this formal basis. The functional table
is D_P Phi(z). Generate in polynomial time at the compiler;
never print the full matrix. Print just

    w = Phi(z) + uniform element of ker D_P.                    (16)

The kernel is homogeneous on known public functions; sample
by elimination and independent fair bits on a basis. Do not
print the separate Phi(z), mask or a. Whenever the two given
programs agree everywhere, the two cosets are identical.
This proves (14) with **zero** gap even conditional on all
the auxiliary data. It also proves exact evaluation for all
coins. There is no need to identify the other opening.

**Unrolled implementation.** For a fixed output monomial of z,
compute its coefficient in the non-U part of (13) as follows.
Expand each of the constantly many local ANF terms. For each
factor choose a set of 16 of its 31 affine bits and in each bit
choose either the constant or a variable from the fixed output
monomial; keep just tuples with the prescribed union. This is
bounded by a constant depending on D,d since the prescribed
set has bounded size. Each requested affine coefficient costs
O(l) global options by the same position scan as in Section 4;
its dependence on C^0,C^1,A is solely through row constants.
The coefficient of the flag part needs no scan over m. Multiply
by the corresponding w bit and sum using whole-product parity.
Sum the flag coefficients separately and multiply by U_m once
at the end. Hence global cost <=poly_{D,d}(n) l R and batch
cost O_{D,d}(1). These counts charge actual choices and copies,
not just the length of the printed vector. The resulting programs
use a prescribed five-cycle on one and identity on zero.

For example d<=7 gives log-price exponent <=1/64+7/8<1
in b, even if the lift is much wider than r. Thus this removes
the private share for that exact two-opening identity. It is
**not** a choice of generator satisfying the whole proof: the
available local generator at the required stretch has only an
unspecified constant locality bound. No claim that it fits this
degree threshold is used. Nor does paying once for U bound
the remaining non-U monomials at arbitrary degree.

**Verdict.** The forced-set sampler, exact one-table setup and
transfer (15) apply to the unrestricted Q76 operands. They
remove selector errors and all other setup comparisons, not
the private calculation in (14). A short implementation of that
step for the actual D (or one not paying the entire lift) is
the first unproved statement. There is no full issuer or SC
claim here.
