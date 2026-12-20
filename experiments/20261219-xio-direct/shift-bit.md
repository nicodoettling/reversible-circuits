# Q29. A single high bit with short public weights

20 December 2026. **Proved reduction, missing algorithm.** For the full
[comparison B target](plan.md), the last private calculation can be a
fixed Boolean predicate of two bit strings. In contrast to Q9, neither
input needs a list of exceptions. The private string has polynomial
length in n and each public coefficient has just a+O(log n) bits for
2^a rows, even though the arithmetic that prepares them uses Theta(n^4)
bits. There are no approximate equalities in the required comparison.
This is a sufficient *construction task*, not a new security premise.

## 1. Target predicate and the exact missing step

Write p=2^L and T_p(z)=floor((z mod p)/(p/2)) on standard residues. For
X in {0,1}^r and Y in {0,1}^{r by L} consider

    T_p(sum_{t=0}^{L-1} 2^t sum_{u=1}^r X_u Y_{ut}).                (29.1)

Equivalently X chooses a subset of r public numbers and we read the
high bit of their sum mod p. All operands and both alternatives for X
can be given to the comparison test. No input-hiding for Y is needed.
Take h in [n/4,n-3], a=floor(h/2), b=h-a, I=2^a, J=2^b. All bounds
below are uniform over these h. Only r=poly(n), L=a+O(log n) are used.

One sufficient algorithm issues, in bounded poly(N) time and space and
using at most poly(N) fair coins, a fixed length list of five-state
instructions on the h address bits. Its whole product in A5 is the
fixed 5-cycle on a one and identity on a zero, with the rightmost
instruction acting first. An instruction reads at most one bit to
choose one of two even permutations. Given I inputs X_i and J public
queries Y_j, the list should implement (29.1) at (i,j) simultaneously,
with honest failure probability at most rho. It should have length at
most 2^((1-xi)h) with some constant xi>0. The comparison required is:

* Keep every Y_j and all X_k for k!=i fixed. Replace X_i by X'_i only
  if **all J bits** in (29.1) for i are exactly the same.
* The gap on the complete list for nonuniform poly(N)-size tests
  should be at most beta, negligible in N, as should rho. Always
  produce a bounded-format string even off the correctness event.

It suffices to realize the comparison on the tuples in Section 4.
Pointwise bounds for fixed tuples are convenient: no challenge coins,
auxiliary witness extraction, or probabilistic side condition on a
pair of experiments. Fresh coins of the issuer are drawn **after**
choosing the tuple. We do not assume the existence of this algorithm.

An alternative sufficient implementation would be ordinary selective
functional encryption for (29.1), with a single changing ciphertext,
I-1 ordinary additional encryptions under the same setup, and J function
keys. All messages and queries may be specified before setup. Other
encryptions must be available in the comparison (automatic for public
encryption). The predicate needs only its Boolean output, **not** the
residue. For example, a uniform fan-in-two Boolean decoder of o(n) depth
on one ciphertext, one key and public parameters suffices, with bounded
poly(N) generation and negligible-in-N aggregate correctness error and
comparison as above. Unfold it and look up each ciphertext bit by row,
each key bit by column. Test a single address by a balanced equality
tree and concatenate the mutually exclusive tests; the price is
poly(n)(I+J) per such lookup. Whole-product AND uses a commutator of
two suitable 5-cycles and NOT an inverse and a constant; see
[Q8](sparse-transfer.md). Thus the total is 2^(h/2+o(n)). Copies share
one publication. The decoder need not be shallow in the address bits
*after* including the lookups. A decoder of unrestricted polynomial
circuit size alone does not give this cost. No FE result is imported.

## 2. Source arithmetic

Use the provenance in [plan](plan.md). The additional prior file
publisher/endpoints-v1.md, P11 Sections 1-3 only, has SHA-256
5c5e235109ef59c0cd419f1e6c93df62d33fbaae8a0f5a4e8bee42bc4df6e72b.
Here are the parts used; the independent ordinary decision-LWE
comparison is specified in [array, Section 2](binary-route/array.md).
Use d=n^C, C>=3, ell=2 ceil(n^4/2), q=2^ell, Delta=q/2,
m=d ell, B=2^(n^2), H=2^(3n^2). An A-box is the uniform integers
[-A/2,A/2). Write E_t(M;A) for the ordinary comparison with a uniform
secret of t entries, M independent public columns and A-box noise,
modulo q. For A=B or H the bound E(M) of that section applies with
d replaced by t and B0 by A (the ambient q stays fixed); the proof
only translates new boxes. Use the ordinary primitive terms at both
t=d-1 and d. We require these terms negligible in N at each enlarged
poly(N) size, not merely negligible in n. No conclusion on the
hardness of any parameters is made here.

Take the scalar circuits in [array, Section 3](binary-route/array.md).
As in [Q9 Section 2](common-affine.md) use a complete fan-in-two common
tree with truth tables and input selectors as private bits. Include i
as fixed row bits and j as column bits. Convert to AND, NOT and constants;
the depth D is O(n/log^7(n+2)+sqrt(n) log^2(n+2)+log(n+2)).
The full topology and padding do not depend on either input description.

Let G=Id_d tensor (1,2,...,2^(ell-1)), and R be ordinary binary
decomposition down each coordinate, so G R(A)=A. With k=(1,k') a
row with uniform tail, a private bit x gets the public matrix

    C = (e-k' Q ; Q) + x G,

where the semicolon stacks rows, Q is a fresh uniform (d-1) by m
matrix and e consists of independent B-box entries. Public bits use
xG. NOT subtracts from G and AND uses C_u R(C_v). The invariant
k C_g = x_g k G + error follows by substitution. Multiplying the last
matrix by the bit decomposition of Delta times the first unit vector
gives y(j) with k y(j)=Delta f(i,j)+error, bounded by
ell (m+1)^D B. All y bits are functions of the published C and j, of
depth D'=O((D+1) log(n+2)): retain low bits, use carry-save reduction
and parallel carries for each matrix operation. No division is needed.

For each bit y_tb of coordinate t, position b (starting at zero),
unfold a separate formula of depth at most D'. Make each formula an
interval with common left endpoint, its own sink, AND as consecutive
intervals with a fresh midpoint, NOT as parallel constant-one minus
child. Each nonsink vertex has a fresh uniform d-row alpha_v, the
source called alpha_i, and the sink has k_t times the first unit row.
For each leaf with endpoints l,r issue

    a_leaf = alpha_l A_leaf + mu alpha_r G + e_leaf.

The uniform d by m matrices A_leaf are independent across leaves and
shared across all rows; errors are fresh B-box entries. Use mu equal
to the row bit for a row leaf, one for a public bit; in the latter
case scale both A and a by this public bit at evaluation. NOT is by
subtraction; for an AND with left value x_u use

    A_g=-A_u R(A_v),             a_g=-a_u R(A_v)+x_u a_v.

The middle secret cancels, leaving the intended bit times the right
secret times G and error at most (m+1)^D' B. A_g never uses a private
row bit. Sum the output entries a_tb in position b of the first block
and the corresponding columns of A_tb. This gives readings U_i(j) and
common columns v_j, with

    U_i(j) = alpha_i v_j + Delta f(i,j) + e_ij  mod q,
    |e_ij| <= E0 = (ell (m+1)^D + d ell (m+1)^D') B.                (29.2)

The publication consists of C, the leaf rows and public matrices,
**not** the secrets. Each reading costs O((D'+1)log(n+2))=o(n)
bounded-fan-in depth above the row and column data. E0/H is
2^(-2n^2+o(n^2)). There are only 2^o(n) bits per row and in the common
matrices. In particular a public calculation using the full table of
U for choosing shifts need not print that table.

For later use the complete publication without a separate reading of
alpha_i permits changing one row at cost

    delta0 = 2 E_{d-1}(M_in;B) + 2 sum_v E_d(M_v;B).                (29.3)

Here M_in=m times the number of private input encodings and M_v=m
times the number of leaf edges leaving nonsink v. First move through
the nonsinks in topological order, replacing all outgoing leaf rows
by uniform at one vertex per comparison. Each incoming row is already
uniform. The reductions know destination secrets and add their shifts
to the challenge; all other rows on the same matrices are regenerated.
With those labels uniform, change all inner encodings to uniform by
one concatenated ordinary comparison using secret -k'. Reverse on the
other description. This is P11's argument, with no external reader
present during (29.3).

## 3. Uniform choice of boundaries

Let r=2d ell+2, and take p the smallest power of two at least
64 I (r+2). Put g=q/p. Eventually p divides q and E0+H<g.
Draw independent uniform d-columns W_j and scalars V_j modulo q.
For each j choose the first s_j in {0,g,...,(p-1)g} such that

    dist(U_i(j)+s_j, Delta Z) > (r+2) g    for every i.             (29.4)

This is deterministic in the publication. For one i at most
2(2(r+2)+1) grid points fail, counting both boundary residues.
The union over I is strictly smaller than p. There is no union loss
over columns, no conditioning or unbounded rejection. The same
selection works even on arbitrary intermediate publication strings.

The public Y_j encodes, in order, the standard representatives of

    ( 2^t v_{uj} for all u,t ; 2^t W_{uj} for all u,t ; V_j ; s_j )

modulo q, each divided by g and rounded **down** to L bits. The honest
X_i is (bits(alpha_i), 0^(d ell), 0, 1). The alternate for one row
is (0^(d ell), bits(theta), 1, 1) with theta a d-row modulo q.
The powers use the little-endian bit positions 0 through ell-1.

Multiplying the rounded sum by g changes it on the circle by less
than r g. The desired ordinary sum before rounding is alpha_i v_j+s_j.
By (29.2) and (29.4), the output bit for that row is exactly

    T_q(U_i(j)+s_j) XOR f(i,j).                                     (29.5)

Indeed translating by Delta flips the high bit and preserves the
boundary set. It follows that one public high bit XOR one private bit
decodes f, even when U_i(j) itself is on a boundary. This choice uses
neither f nor an unpublished alpha_i. Only the J shifts are needed
at evaluation. The same proof gives (29.5) on the alternate row if

    V_j = alpha_i v_j - theta W_j + eta_j    mod q,                 (29.6)

for any H-box entries eta_j. All J outputs agree **exactly**, including
after separately rounding each coefficient. The inputs to (29.1)
have distance more than one p-unit from either boundary in both cases.
No additional low bits of the two operands are asserted equal.

## 4. Complete comparison and cost

Given equivalent scalar descriptions, change one row at a time. Generate
one set of common public matrices and use the issuer only as follows.

1. With the ordinary row representations, program all V by (29.6),
   drawing uniform theta and independent H-box eta. Cost E_d(J;H):
   use the independent ordinary challenge on W with secret -theta,
   adding the known alpha_i v_j. Neither theta nor eta is used by
   this reduction. Recompute the public operands and all issuance.
2. Now draw the programmed setting directly. Replace only X_i by the
   alternate representation. By Section 3 these are fixed admissible
   inputs conditional on all pre-issuer choices. Cost beta including
   the complete list, both public input circuits and surrounding data.
3. Translate the independent eta boxes so that the formula for V is now
   U_i(j)-Delta f(i,j)-theta W_j+eta_j. Cost at most J E0/H by (29.2)
   and the union bound. This translation changes the law of *all*
   derived data by at most that amount. No eta is separately released.
4. This experiment needs no alpha_i outside the P11 publication. The
   table f in this proof is the same on both sides. Compute it from
   one given description. Use (29.3), recomputing the shifts, V, Y and
   the issuer from the challenge. All other row inputs can be made
   using their own secrets. Reverse 3, 2, 1 on the opposite side.

No step retains coins for an earlier representation after it is
changed. The other rows are held fixed only at the issuer comparison;
in particular a shift may be recomputed at Step 4. No comparison for
a pair of distinguishable plaintext answers is required.

Combine the resulting instruction list with the public high bit in
(29.5). The latter uses row lookups, public matrices and a column shift
lookup, so its cost is 2^(h/2+o(n)) by Section 1. Verify the resulting
list on all inputs and all five states; on failure use the direct
unfolded private formula (length 2^o(n)). The probability of replacing
an ordinary endpoint is at most rho. Apply this charge at the *two
endpoints*, not to arbitrary hybrids. Eventually pad by identity
instructions to 2^floor((1-xi')h), where
0<xi'<min(xi,1/2) is fixed. Before the cutoff use a common direct
truth-table convention. The one-call scalar gap is at most

    2 rho + I [delta0 + 2 (E_d(J;H) + beta + J E0/H)].              (29.7)

All capacities, address computations, table scans, simulations,
verification and extra storage are poly(N). One common enlarged
nonuniform size covers an entire challenge context, including all
fresh calls; see [outer, final accounting](review-q9-q11/outer.md).
In particular no repeated squaring of sizes is required. The factors
in (29.7) and the number of fresh calls are polynomial in N.

**Conditional handoff.** With the ordinary gaps specified above and
the missing algorithm, (29.7) supplies SC of [array](binary-route/array.md).
Use its array proof separately, and the [shuffle](review-q9-q11/shuffle.md)
and [outer](review-q9-q11/outer.md) accounting, with xi' as the
final scalar saving. For example choose chi=xi'/4 there. The final
saving is xi'/[144(8+xi')], with arbitrary fixed polynomial input
bound, same wires, fixed gate count for sufficiently large n, all
tapes correct, both descriptions supplied, and polynomially many
fresh outputs. The finite one-wire length exception is as there.

**Still open.** Reading (29.1) given the operands is elementary.
Publishing the complete short list with the stated comparison is
not established. Giving the whole answer table would have comparison
gap zero but would not give the needed length bound. No part of this
note treats selective FE as an independent assumption or uses the
earlier excluded reader claim.
