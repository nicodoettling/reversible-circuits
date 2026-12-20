# Q89. Isolating one shifted formula with two column tables

20 December 2026. **Author proof of a conditional encoded
construction. Not a scalar bit publisher.** [December B](plan.md).
The comparison is for entire messages and includes auxiliary
circuits of the full size. It uses no implication between
security games. The output type is the distinction between
this checkpoint and the goal.

The main calculation uses the [two-row construction](review-q9-q11/group-tags.md)
Sections 4-5 of the independent [Q88](encoded-batch.md)
review. There is no need for the extra columns V,W in D12,
for a separate programmed linear equation, for a group-encoded
correction per private coordinate, or for independent source
secrets across the honest rows. Make those secrets correlated
on purpose. A change at one entry of a rank-one group table
makes just the selected source secret fresh. Its noisy linear
contribution can then be moved into the two published tables
without the secret itself.

## 1. Statement

Use N=2^n, n/4<=h<=n, I=2^floor(h/2), J=2^ceil(h/2).
Consider a Boolean f(i,j) given by one of the shallow scalar
descriptions of the previous proof: specialize the first
floor(h/2) variables separately per row, retaining an AND/NOT
topology independent of the description. Allow constants,
arbitrary private bits and arbitrary public column bits.
Take depth D=O(n/log^6(n+2)), size 2^o(n), with fixed public
bounds. A full padded formula with gate truth-table selectors
and one-hot leaf selectors adds only a constant factor to depth
and O(log n) for column selectors. Fix all lengths including
the private bit slots before issuing. This is the intermediate
scalar specification, not a depth restriction on the original
two reversible inputs.

Use the Q88 prime-order group with ell=ceil(log2 p)=poly(n),
log2 p>=16 n^2. Write Delta=floor(p/2) and

    L=2^(2 n^2),       B=2^(n^2),       H=2^(6 n^2).

There is a bounded poly(N) issuer of records of bit length
(I+J) 2^o(n) and an evaluator on the group which, at every
address on every tape, yields

    [ Delta f(i,j) + w(i,j) ],     |w(i,j)| <= 2^(11 n^2)        (89.1)

eventually. The bound is on an integer lift before encoding.
For descriptions agreeing at every address, compare the
**whole records** given both descriptions. With b_tag from
Section 3 and b_shift from Section 2, the single-record
comparison cost is at most

    I (2 b_tag + 2 J (1+L) e_max/H + b_shift) + tau_draw.         (89.2)

Independently generated records telescope with the number
of calls. Use the same polynomially enlarged nonuniform
sizes throughout, including full public parameters. For
the stated quantitative premises all terms are negligible
in N. There is no security or distribution claim for
nonequivalent inputs.

### Inputs to the proof

Take precisely Q88's G-SEI and ordinary DDH terms, and
ordinary decision LWE at dimensions d-1 and d with
d=n^C for a sufficiently large fixed integer C. In detail,
use the A8 Section 2 modulus family with q=p, **uniformly
for public primes in the group support**, errors of mass
proportional to exp(-pi z^2/d^2) on integers and the
nonuniform negligible-in-N gap at enlarged poly(N) sizes.
Use (k+1)ell+4n^2 samples at dimension k in {d-1,d}.
Choose C so that log2 p fits the indicated modulus range
of that premise. No cross-distribution implication is being
made; fix public group metadata for the ordinary matrix
changes. This is conditional on the three independent terms
with the same parameter choices. There is no invocation of
any result about solving the underlying problems.

The public formula identities used here are P11 Sections 1-3
and A8 Sections 1-3 of the prior worktree in [plan.md](plan.md),
uncommitted campaign/xio-pairing-free-20261219 base 1172f72.
They are **not separately listed in freeze-v2**. The versions
read here have SHA-256 digests:

    5c5e235109ef59c0cd419f1e6c93df62d33fbaae8a0f5a4e8bee42bc4df6e72b  publisher/endpoints-v1.md
    7cc07eaaee44f100de806cc16655856d4cfa1286156e455d5096e354bad86506  arithmetic/shift-v1.md

The relevant calculations are repeated below. No authority,
setup implication, or post-experiment of D12 is used.

## 2. Shifted labels, before group encoding

Set m=d ell, and G the d by m block binary powers matrix.
Let R(M) be columnwise bit decomposition, so G R(M)=M.
All arithmetic is modulo p. A private inner bit x receives
the matrix with first row e-k' Q and lower rows Q, plus xG;
Q uniform, e iid centered B-box, k=(1,k') common to this
row with independent uniform k'. Thus k times that matrix
is x k G+e. Public x uses xG. NOT subtracts from G and AND
uses C_left R(C_right). Induction gives the same identity
with error at most (m+1)^D B per coordinate. Multiply by
the bit expansion of Delta in the first block to obtain a
column y(j) with

    k y(j)=Delta f(i,j)+e_inner,   |e_inner|<=ell (m+1)^D B.

The bits of y(j) are ordinary formulas on the inner ciphertext
bits (row data) and j. Depth D'=O((D+1)log^2(m+2)) suffices:
the products with a decomposition sum m selected residues,
use carry-save and final addition, then compare the sum in
parallel with multiples 0,...,m of p and select the reduced
value. The final Delta selection and unary subtraction obey
the same bound. Unfolding these formulas retains 2^o(n) size.

Label each outer output-bit formula as in P11 with a common
source vector alpha and sinks k_t times the first coordinate
vector for bits of y_t. Give each AND a fresh middle vertex;
the two children are consecutive intervals. NOT uses parallel
intervals for a constant one and the child. At a leaf L->R
place one shared uniform matrix A_g and row label

    a_g=alpha_L A_g + mu alpha_R G + e_g,

where mu is the actual row bit, or 1 for a public leaf. Take
independent uniform internal vertex secrets and iid B-box
errors. Multiply both leaf fields by the public bit at public
leaves. For NOT subtract the child from the constant. At AND
combine consecutive pairs by

    A=-A_left R(A_right),
    a=-a_left R(A_right)+b_left a_right,

with the left **actual** Boolean value computed on the inner
ciphertext bits and j. The middle terms cancel. Thus the
root pair satisfies the leaf equation with the gate's actual
bit and error at most (m+1)^D' B. Sum the first-block position
b of the roots for all bit positions (t,b) of y. This gives
a scalar U_i(j) and a d-column v(j), common across rows:

    U_i(j) = alpha v(j)+Delta f(i,j)+e_i(j),
    |e_i(j)| <= e_max = ell (m+1)^D B + d ell (m+1)^D' B
                   <= 2^(2 n^2) eventually.

The root matrices, hence v, use only public matrices and j;
row bits never rescale the public matrices. The row computation
is linear in all outer leaf labels given public matrices,
inner ciphertext bits and j. In particular supplying the leaf
labels only in the group still permits computation of [U_i(j)]
by known powers and products. No scalar value of a group
encoding is needed by the evaluator.

**Comparison with a fresh source.** When alpha is uniform
independent, in the unencoded experiment replace the outgoing
labels of each nonsink vertex by uniform in topological order.
All incoming uses have then disappeared. One ordinary comparison
on the concatenation of outgoing matrices suffices, adding the
known destination terms. At the end no outer label needs k,
so replace all private inner matrices with uniform by one
ordinary comparison on Q, adding the xG shifts. Reverse on
the second description. Additional rows can be generated with
any supplied independent private data and the shared matrices,
provided they need no hidden value of the selected row.

For explicit accounting let M_v be m times the outgoing
leaf count at vertex v and M_in the number of columns in
the concatenated inner matrices. For dimension k put
m0=(k+1)ell+4n^2, and use

    E_k(M)=eps_k + M 2^(-2n^2) + Pr[max |e|>d n^2]
                           + M m0 d n^2/B,
    b_shift=2 E_(d-1)(M_in) + 2 sum_v E_d(M_v).

Here eps_k is the ordinary input gap and the tail concerns
m0 primitive errors. It is negligible by summing a geometric
upper bound on each Gaussian tail, at most
2 m0 exp(-pi n^4)/(1-exp(-2 pi n^2/d)). For the bound E_k,
multiply the supplied matrix and vector by m0 by M fresh
binary columns on the right, adding B-box errors to the
vector. In the uniform branch use the collision estimate
of Q88 with k+1 stacked rows and telescope over M columns.
In the real branch omit the narrow projected errors by
the last two charges, then use the collision estimate
on k rows, independent of the secret. This gives the two
half-contributions to M 2^(-2n^2). No simultaneous
independence of other labels is inferred from this step.

## 3. Honest correlated setup and the one-entry change

Take independent uniform d-rows P,Q, independent integers
t,b_1,...,b_I uniform in [0,L), and use in Section 2

    alpha_i = b_i P + t b_i Q.

Issue all public matrices, inner ciphertext bits, all outer
leaf labels in the group, the tag pairs [b_i],[t b_i], and
just two extra plaintext columns

    C_0(j)=P v(j) + F_0(j),         C_1(j)=Q v(j) + F_1(j),

with independent fresh H-boxes per entry. Do not release
P,Q,t,b_i or the F's separately. All fields are fixed
width and the formula operation schedule is public.

At i,j output [U_i(j)] times the powers of the two tags
with exponents -C_0(j),-C_1(j). Equation (89.1) follows:
the signed lift is

    e_i(j)-b_i F_0(j)-t b_i F_1(j),

of magnitude at most e_max+H(L+L^2). Matrix and formula
blocks cost (I+1)2^o(n) bits and the new table and tags
O((I+J)poly(n)). These are bounds on **record bits**.
The address operation is a specified group circuit, not
yet a five-state Boolean program returning f.

At a fixed row a, change the second tag exponent there
to t b_a+1, and change alpha_a accordingly (add Q).
Use no validity checks on this intermediate distribution.
The cost is at most

    b_tag = 4 sigma + 2 eta.

Indeed for either fixed offset 0 or 1, first change t to
uniform in the field using [t] and known b_i. Next change
b_a to uniform using [b_a] and a known independently
sampled t. With the DDH input [t],[b_a],[z], take [z]
times the fixed offset factor for the second tag at a,
and [t]^(b_i) for every other second tag. An independent
uniform [z] erases the offset, so reverse at the other
offset. All public matrices, P,Q and both columns can
be generated directly. For the source leaf labels of
**every** row, use the two supplied tags raised to the
entries of P A_g and Q A_g respectively and multiply by
the encodings of the known remainder. All other leaves
use known secrets. This generates the whole context without
using any unprovided scalar, even at a zero tag.

## 4. Simulating both columns without the selected secret

In the changed distribution put W=P+t Q. Conditional on
the short coefficients, W and Q are independent uniform
d-rows. The other sources use b_i W. The source of a is

    alpha_a=b_a W+Q.

Thus W and alpha_a are themselves independent uniform.
The other rows can be generated given W, the tag coefficients,
the public matrices and their own data. No division by b_a
is used. Importantly, the columns still use Q, so this
independence alone does not permit the Section 2 comparison.

For the proof use the **unencoded** leaf transcript of a
before the public group postprocessing. Compute

    qhat(j) = U_a(j) - Delta f(a,j) - b_a W v(j)
            = Q v(j) + e_a(j).

Replace both columns by

    C'_0(j)= W v(j) - t qhat(j) + F_0(j),
    C'_1(j)= qhat(j) + F_1(j).

Conditional on the full construction except F_0,F_1 this
translates two independent boxes by -t e_a(j) and e_a(j).
The cost is <=J(1+L)e_max/H. The modified procedure
requires neither Q nor alpha_a. In particular it uses
the known **common function** at a, not the original
source's spelling for either column. Now use Section 2's
unencoded b_shift to change that spelling, regenerating
the other rows with their fixed spellings and the supplied
public matrices. Recompute the two columns from the
received transcript, then apply group postprocessing.
The formulas for qhat make sense on arbitrary intermediate
transcripts, including inconsistent leaf labels. The
translation cost was used only on the two actual shifted
laws with genuine Section 2 error bounds.

Undo both changes, including the tag change, with the
new spelling. Telescope over all a. This proves (89.2)
in the ideal laws without any premise involving the
auxiliary columns. For bounded fair tapes, reduce ell+2n^2
bits per field draw and use exact power-of-two boxes.
The total tau_draw is at most the number of such draws
over all ideal-to-bounded couplings times 2^(-2n^2).
Use a common bound on test size including all regenerated
context, unencoded intermediate records, transcript and
output lengths, both hardwired descriptions, the test,
and a polynomial simulation of the bounded work across
one change, including the other fresh records. These
are poly(N) at any fixed requested degree. All subgroup
and parameter choices are made independently of the
private spelling. No field reduction changes the honest
algebraic identities.

## 5. First open step

There is now a **particular** distribution on encoded data
for which the remaining issue is on the honest side. A
sufficient further construction would give a bounded public
map from the record alone (independent fresh coins allowed)
to a five-state program of length <=2^((1-xi)h) for some
fixed xi>0. It must compute the entire correct bit table
with negligible-in-N failure for each honest source.
The map need not produce correct answers on the distributions
inside Section 4. The record comparison then transfers
automatically by applying this map to the supplied record.
Verification and the direct common-length fallback of the
old scalar interface cost at most twice the honest failure.
The other array, same-wire and physical handoffs would still
need their own checks. Even a useful change of output type
must include the **cost** of such a map.

In particular, (89.1) is **not** a bit recovery claim.
The error bound here is much too large for the explicit
short-list gate test of A22 Section 3. This proof proposes
no conversion on arbitrary group elements. A constructive
alternative is to change the issued fields themselves,
with a new joint proof, so that the reader handles an
exact public relation rather than a noisy encoded phase.
Neither approach has yet supplied the required scalar
program. No ordinary group theorem about a hidden value
is used as a substitute for this missing functionality.
