# Q1: a canonical representative after smudging

Direct fork, 2026-12-19. Author proof, **conditional application**. This
is a statement about constructing representations of known public data.
It does not assume a comparison between two encryption experiments.
Notation refers to the previous campaign in [plan.md](plan.md).

## 1. Exact quotient calculation

Let q=2^ell, ell>=2. All vectors are rows over Z/q unless stated otherwise.
A short table code consists of a public b-by-J matrix T. At address j a
reader uses its j-th column. Given a b-vector x define

    Q_T(x) = can_T(x T),

where can_T maps each element of the row module of T to a deterministic
coefficient vector producing that element. It need not be additive. On
inconsistent right sides let the function report failure.

One implementation uses only arithmetic on the given data. In the
unprocessed rectangular block choose the first entry of smallest 2-adic
valuation among the nonzeros. Exchange its row and column into the pivot
position, and multiply that row by the inverse of the odd part. The pivot
is now 2^v. Every other entry in the block is an integer multiple of 2^v,
so elementary additions clear its column and row. Recurse on the remaining
block. This gives U T V = D diagonal with U,V invertible. To represent y
solve z D = y V. At a pivot 2^v require divisibility, then take the
standard integer quotient by 2^v, with no free high bits. A nonpivot
column must be zero on the right, and unused z entries are zero. Return
z U. This is deterministic and polynomial in b,J,ell, also for empty or
singular blocks. No division by a nonunit in the ring is used. Only the
compiler uses these dense operations.

Given **any** b-vector x, draw F with independent entries uniform on
[-H/2,H/2), H an even power of two, and publish Q_T(x+F). Then:

1. At all addresses simultaneously the reading is x T + F T, exactly in
   the ring. If T has integer column one-norms at most M, the error has
   integer lifts bounded by HM/2. Canonicalization need not preserve
   smallness of coefficients themselves.
2. Suppose x and x' obey

       (x'-x) T = d T         and        ||d||_1 <= A                 (Q1)

   for some integer vector d. The **entire** two publication laws have
   variation distance at most min(1,A/H). Indeed x' and x+d have the
   same image, including after any common F. Translate the independent
   integer boxes by d and telescope; reducing mod q and the deterministic
   maps cannot increase variation. Conditional on all other data the
   same argument applies when F is still independent. Existence of d,
   not an algorithm for finding d, suffices.

In contrast to D16, the remainder x'-x-d may be an arbitrary modular
kernel element. No bounded generating set, decomposition, or additional
decision comparison is needed for it. In contrast to D17, it is the
image that needs a small representative, not the original difference.
The bound concerns a single simultaneous lift. A different d for each
column does not suffice.

## 2. Replacement point in the constructive proof

Consider the scalar step of the old proof with h in [n/4,n], a+b'=h,
I=2^a, J=2^b', q=2^ell, ell=2 ceil(n^4/2), Delta=q/2.
Use P11's shifted labels. Write p for the complete public label collection,
v_j for the shared d-coordinate column and s_i for row i's internal secret:

    U_i(p,j) = s_i v_j + Delta f_i(j) + e_ij,   |e_ij| <= e_*.

Use P11's comparison *without a second reading*, with the other row tapes
known, denoting its loss by eps_shift. This is a separate positive lemma
to verify in an integration; no D12 security implication is invoked.

Draw independent uniform d-columns W_j and independent uniform scalars
V_j, and publish them. In each row i let public data determine T_i and
a (2d+1)-by-b matrix G_i such that

    G_i T_i[:,j] = (v_j,V_j,-W_j)^t.

Here the right side denotes vertical concatenation of the d-vector,
scalar and negated d-vector. Permit dependence on p,W,V,i but never on
private tapes. Take fixed b=2^o(n) at least (2d+1)ell, padding as needed.
Require column one-norms <= M=2^(n^2). Dense construction and verification
at the compiler are permitted in poly(N) time. To make the algorithm
total one can always use the binary expansion of the right side with
the powers-of-two gadget as G_i. **This fallback gives no (Q1) guarantee.**
The reader must have a shallow local implementation of the chosen T_i
including flags. It is not permissible to print an arbitrary i,j table
or an arbitrary bitmap of failed choices.

For u_i=(s_i,0,0_d) publish Q_{T_i}(u_i G_i + F_i) with independent rows
F_i of width H_R=2^(5 n^2). The j-th column gives a second reading of
s_i v_j. Subtract it from U_i and decode by the nearest of 0,Delta.
Every tape with e_*+H_R M/2 < q/4 is correct. The pre-existing whole
five-state product verifier and direct fallback can be used if any other
piece is fallible; the total endpoint failure probability must be charged.

### Complete comparison for one row

Fix an equivalent pair and the other rows in any intermediate layout.
For the selected i use the same programming as D12 (12.3):

    V_j = s_i v_j + theta W_j + e'_j + r_j.

Here theta is uniform, e' has the ordinary decision comparison's B-box
law, B=2^(n^2), and r has independent H_0-box entries, H_0=2^(3n^2).
Ordinary decision LWE in the previous proof's expanded form gives the
first change with loss eps_W: the reduction uses the entire challenge
row and W, adds the known s_i v_j and r_j, then regenerates every other
dependent field. At this step no issued vector needs theta.

**Open representation condition.** On this programmed distribution, for
u'=(0_d,1,theta), require (Q1) with x=u_i G_i, x'=u' G_i, T=T_i,
A=2^(4n^2), outside probability zeta uniformly for the actual inputs.
The left side of (Q1) is precisely the row e'+r. This is an algebraic
condition on the chosen generation algorithm, not a proposed new
security assumption.

Conditional on these operands Q1 switches i alone to u' at cost
zeta+A/H_R. All other published data are held fixed; the noise of i is
fresh even given them. Now replace the first term s_i v_j in V_j by
U_i(p,j) - Delta f_i(j). Translation of r costs at most J e_*/H_0
plus any P11 error-event probability. Regenerate all dependent fields.
The result uses only p, the selected row's common truth table, independent
new coins and other rows' private data. It requires no selected secret.
Apply eps_shift and reverse. With deterministic bounds on the P11 errors,
the one-sample scalar comparison costs at most

    2 eta_check + I (2 (eps_W + zeta + A/H_R + J e_*/H_0) + eps_shift).

All tests include the entire publication. Enlarge each primitive test by
the bit cost of generating its entire remaining context including all
canonicalizations. This is polynomial in N and the containing test size.
Telescope independent calls, charging a factor of the number of calls.
To get negligible error even after polynomially many other replacements,
zeta would need to be negligible in N or a further amplification proved.

### Costs

For balanced a,b', if each bit of T_i[:,j] is computed by a public circuit
of fan-in two AND/NOT depth o(n) above a fixed collection of row or
column lookups and shared bits, the dot product, subtraction and comparison
also cost o(n) depth. Integer products modulo 2^ell use parallel partial
products and carry-save summation followed by carry lookahead. Their
depth is O(log(b+2)+log(ell+2)); no input to the decoder has variable
width. Unfolding via the whole-product construction in I2 gives length
at most 2^(ceil(h/2)+o(n)), eventually less than 2^floor(4h/5).
In particular can_T is never run by the decoder. Larger fixed positive
exponents for b must be budgeted separately. Under this specific
row-local condition one need not allocate an I-fold width to each
decoder. Different rows may use entirely different codes.

## 3. What the formula itself supplies

P11's outer formula error always has a simultaneous small lift under
a public row-dependent dictionary. For every scalar leaf-noise coordinate,
take the coefficient of that coordinate in the linear evaluation,
treating the clear evaluated Boolean values as given. At a column-bit
leaf this includes the column bit. NOT subtracts the two child coefficient
lists. At AND the left coefficients are postmultiplied by minus the
public binary expansion of the right matrix and the right coefficients
are multiplied by the **clear outer** left bit. This is exactly the error
recursion since each fresh noise enters linearly. Apply the same terminal
unit-column selections and sums. With m_0=d ell, the sum of absolute
coefficients for one output column is <= d ell (m_0+1)^D' by induction,
and the lift coefficients are the original B-box draws, of total one-norm
at most B times the number of leaf coordinates. All these coefficients
can be computed in parallel in the same asymptotic depth as the outer
formula arithmetic. The number of leaf coordinates is 2^o(n) at the
old depth schedule.

This does **not** solve (Q1). In particular the inner left bits are not
public outer bits. And e'+r from the buffer is a separate noise row,
not P11's outer error. Appending the outer dictionary by itself cannot
justify either step. The next question is how to change the construction
of the buffer or eliminate it, not to assume its lift.
