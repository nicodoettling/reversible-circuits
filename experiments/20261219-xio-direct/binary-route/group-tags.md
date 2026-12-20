# Exact cancellations with group tags

20 December 2026. [Checkpoint](group-tags-checkpoint.md).
[December B](../plan.md), N=2^n, rightmost first. **Keep, partial.**
I have an exact cancellation with a second short group tag,
and a rectangular variant for a structured affine-plus-correction
table. Both compare the whole publication. They require a
restriction on the corrections. I do not have a general reader
of a large smudged exponent or the unrestricted transfer.

Use the ordinary prime-order group and sized DDH comparison of
[Q62 Section 1](../grid-translation.md), gap eta at all required
enlarged nonuniform poly(N) sizes, p>=2^(n^2) with poly(n)-bit
syntax. Write [x]=g^x entrywise. Arithmetic below is over F_p,
not binary. Every online exponent product has a plaintext
factor. The argument does not require the proposed short-exponent
comparison: in the exact variant I can use full uniform scalars.
All setup randomness is internal to one publication. Public
parameters, both supplied inputs, other columns and all honest
postprocessing are included. Private issuer coins are not.

## 1. Direct switch with a correction tag

Let A be J by d. Let P be a fixed public J by h dictionary.
Given X of size d by I, suppose the issuer also has, or can
compute from its own data, an h by I array C. Target the
group table

    [T] = [A X + P C].                                         (1)

In particular one can supply C with a minus sign to remove
a nuisance term in a known integer lift. The exact requirement
on the comparison is

    X' = X + delta e_i^T,       C' = C + epsilon e_i^T,
    A delta + P epsilon = 0.                                  (2)

The issuer does not receive i or the differences. No restriction
on the magnitudes or the distribution of the inputs in (2).
The small shift in the question is permitted, but the
correction must represent it exactly. A bit can be specified
by T=0 versus T=1, or zero versus any nonzero value if the
**full T**, not just the zero predicate, is common in (2).

Take l=d+2. Draw independent uniform S (d by l), U (h by l),
V (l by I). Issue only

    Y=X-S V,       K=A S+P U,       [V],       [Z]=[C-U V].    (3)

Use the product indicated by the exponent

    A Y + K V + P Z = A X + P C.                              (4)

In particular E=P U and [Z] cancels its contribution even
when U V has arbitrary size in the field. The reader needs
neither E nor U. The actual bit in the example is the
nonidentity test of the product. Equality here and below is
an ordinary comparison of canonical group strings with the
identity. There is no step interpreting an unknown group
element as a scalar.

**Whole comparison.** Program a fresh hidden nonzero t uniform
in F_p^l, then V uniform subject to t^T V=e_i^T. Section 2
proves that this changes (3) by at most I eta+O(1/p).
With this programming take

    S' = S + delta t^T,      U' = U + epsilon t^T.

At fixed t,V this is a bijection of independent uniform tapes.
Y is unchanged by the constraint on V, K by (2), and
C'-U'V=C-U V exactly. Hence every field agrees, not just
the product of the fields. Undo the programming on the other
side. The ideal comparison gap is <=2 I eta+O(1/p). Uniform
coins on the field can be replaced by reduction of
ceil(log2 p)+2n^2 independent bits, with total error bounded
by poly(N) 2^(-2n^2). A sequence of polynomially many changes
uses the corresponding telescope. This uses fresh private
tapes per publication, not one setup with unproved reuse.

**What changed from a smudge.** In (3) it is the public
dictionary times a fresh uniform matrix that replaces
entrywise narrow E. The **whole** nuisance together with
the input's correction is carried on the second axis at
cost h I group elements, not J I. There is no need to
bound a computed EV or take its rounded high bits. This is
useful only for a suitable representation of the corrections.
The variant is elementary enough that when all dictionaries
are fixed one can also mask (X,C) directly by independent
uniform vectors in the homogeneous kernel of [A | P].
The new tag identity is not a claim that DDH is needed for
that fixed-space case.

## 2. Forward programming with a plaintext projection

Here is the programming used above. One may even give the
reduction S,U,X,C and expose S V in the auxiliary experiment.
This strengthening concerns **only** the programming hybrids;
S and U are not exposed across the reindexing in Section 1.
Use any fixed or independently drawn S with at least two
more columns than rows. Complete an independent subset of
its rows to an invertible matrix R, with all rows of S in
the span of the first l-2 rows of R. This is public basis
extension in the reduction. Write

    R V = (G; b; z),           R^(-T) t = (a; u; w),

where b,z are single rows. At fixed S the rightmost vector
is uniform nonzero. Except at cost <=1/p it has w nonzero.
Then G,b are free uniform and

    z = w^(-1) e_i^T - (a/w)^T G - (u/w) b.

Here w is uniform nonzero, a/w and u/w independent uniform
and independent of G,b. Sample w and a/w. Given [b] and
the products of that row with a common independent uniform
scalar in group form, one can issue [z] by the displayed
formula. Replacing the product entries by independent uniform
group elements costs I eta: in one ordinary DDH call use
the supplied first factor for the common scalar, the second
for the selected b coordinate, and the third for that product.
Generate other b coordinates from known fresh scalars, using
the first factor for their unmodified products. The final
[z] is then independent uniform. In both cases S V uses
G alone. Compute [V] by the known inverse matrix, [Z] by
known U,C, and K,Y by scalar arithmetic. This proves the
claim including arbitrary dependencies among the outputs
of this forward computation. It gives no extra plaintext
projections through the two reserved coordinates.

All exceptional finite sampling can be bounded: choose a
uniform nonzero field scalar by indexing 1,...,p-1 to the
same precision as the field draws; a nonzero vector, if
needed, can be indexed by the nonzero base-p strings. This
also covers a zero S or dependent rows. An empty change may
use the identical law on both sides.

## 3. A rectangular use with a different dictionary per query

This second construction directly targets the kind of
representation change in [Q9 Section 1](../common-affine.md).
It uses a transposed tag: the short matrix of two columns
is in group form; the address-dependent control matrix is
plaintext. Unlike a single global low-rank correction,
the horizontal dictionaries can vary arbitrarily with
the query. The total answer table need not have low rank
between the original two sets of addresses.

Split a row bucket of size m l into (s,t) in [m] x [l].
The letter l here is the horizontal width, not the tag
length in Section 1. For j in [J] fix public H_aj and
an h by l dictionary W_j. A supplied description consists
of m by l tables M_a, a in [r], and m by h coefficients
F_j. The desired exponent at j is

    B_j = sum_a H_aj M_a + F_j W_j.                            (5)

All public dictionaries must be common between descriptions.
They may be deterministically obtained from common public data.
The comparison allows arbitrary replacements of all the
coefficients preserving every B_j. No special relationship
between the F_j across j is required. In particular W_j may
contain a different menu of horizontal point indicators at
every j; no common menu of size h over all j is required.

**Construction.** Generate a uniform m by 2 matrix G. Issue
[G], not G. Use fresh independent uniform T_a of size 2 by l
and D_j of size 2 by h. Print

    [Y_a]=[M_a+G T_a],      [R_j]=[F_j+G D_j],
    Z_j=sum_a H_aj T_a + D_j W_j                  (plaintext).

The group product with exponent

    sum_a H_aj Y_a + R_j W_j - G Z_j                           (6)

is exactly [B_j]. Thus even the residual tag in the online
correction is now a group column with known powers, and no
cross product of two group exponents is needed.

**Full proof.** Change the m rows sequentially between the
two given tables, with all a,j updated together in each
row. Each intermediate (5) is identical, by row locality.
For row s program G v=e_s with uniform nonzero v in F_p^2.
This is the transpose of Section 2 with no S rows, at
cost m eta+O(1/p). All printed fields are computable from
[G] alone and independent known scalars. Let the differences
at this row be row vectors b_a and d_j of lengths l and h.
They satisfy sum_a H_aj b_a+d_j W_j=0. Translate

    T'_a=T_a-v b_a,       D'_j=D_j-v d_j.

The two group arrays and every Z_j are unchanged. Uniformity
of the private tapes conditional on G,v is preserved by
translation. Reverse the programming. Over all rows the
gap is at most 2 m^2 eta+O(m/p) plus finite-tape costs.
The same group parameters can be used in other buckets with
independently generated banks, by generating these from their
own scalars around the challenge. The supplied descriptions
may be included in the comparison. As in Section 1, for
fixed W_j this special case also admits homogeneous masking
on the joint linear map (5). The point of (6) is the
explicit exact group interface and the single shared tag
across all the different dictionaries.

**Price.** Per bucket count O(m+r m l+J(m h+l)) printed
field or group elements, and O(J(r+h l)) public controls
when W_j are stored literally. At an address, (6) uses
r+h+2 group powers, after ordinary selections by the
indicated indices. Charge actual bit lookups, not one gate
per field operation. For example take I and J comparable
up to subpower factors, m,l both order I^(1/2), r,h
polynomial in n. Assume a representation with poly(n)-bit
syntax where products of poly(n) selected elements and
the identity test have bounded fan-in Boolean depth o(n).
Precompute the powers of two of **each printed group
entry**, at a poly(n) cost, and use the selected plaintext
exponent digits as controls. Then the preceding representation
condition suffices without an online sequential exponentiation.
The fixed whole-product conversion and the address scans of
Q9 Section 6 give I^(3/2+o(1)) letters in this example.
In particular this is a statement with a reader hypothesis,
not a deduction of small Boolean depth from polynomial-time
group operations. In a modular-residue representation with
poly(n)-bit public modulus, parallel partial products,
carry-save addition, and a final parallel adder give O(log n)
depth per multiplication. On a product bounded by 2^b,
use floor(2^b/modulus) to approximate the quotient by high
bits and correct the remainder by at most one subtraction.
A tree over poly(n) selected factors then has O(log^2 n)
depth. This is only public arithmetic, not an assertion
about the security of any such representation.

For (4) the analogous storage is O(d I+J(d+l+h)+(l+h)I)
including A,P. The per-address number of powers is d+l+h.
The same depth argument gives (I+J) 2^o(n) letters when
these widths are polynomial in n. Both prices include
uniform schedules, inverse copies and permitted control
options. Generation is bounded poly(N) for the stated
polynomial dimensions. Any later scalar handoff still
requires the correctness, price and comparison on its
actual input laws and the original verification and fallback.

### A restricted binary instance

There is a way to use (6) even for a binary target (9.1)
without equating an integer sum to its parity. For a common
binary H of r0 rows suppose every column has weight at most
a fixed w and r0=poly(n). In F_p use

    parity(u H_j) =
        sum_(1<=|D|<=w) (-2)^(|D|-1) prod_(a in D) u_a H_aj.

This is the expansion of (1-product_a(1-2 u_a H_aj))/2
on 0/1 data. Separate row products from column products to
make the first part of (5). At a flag the integer correction
is 1-2 parity(u H_j), and elsewhere zero. If all allowed
flag positions in a bucket at j project horizontally into
a common public set of <=h coordinates, store the signed
correction using their indicators W_j. The exact exponent
is then the required bit; equal binary tables give identical
exponents on both sides. The empty column and empty flag
menu work with zero sums. Neither the support restriction
nor the polynomial expansion price is established for
Q9's unrestricted H and lists.

## 4. A two-sided algebraic switch, not a joint programming proof

For the unrestricted point direction I get the following
additional exact identity, using the notation of the
checkpoint. Let A be m by d, W be e by l, and T,U be d by l
and m by e. Use point vectors p0,q0 (column and row) or
zero vectors. Target [A T + U W + p0 q0]. Generate uniform
x of size d, y a row of size e and C of size d by e. Give
the reader [A],[W] and

    [r]=[A x+p0],       h=y W+q0,
    Z=T-x h+C W,        D=U-p0 y-A C                           (7)

with h,Z,D plaintext. Then A Z+D W+r h=A T+U W+p0 q0
by distributivity. The cross terms cancel before the
identity test. Storage for the slot is O(m+l+d l+m e)
and the per-entry program has d+e+1 selected powers.

More generally change p0 by A v and q0 by w W. Let

    T'=T-v(q0+w W),        U'=U-p0 w.

Use x'=x-v, y'=y-w, C'=C-v(y-w). The coupling is triangular
and invertible. Direct substitution leaves r,h,Z,D all
fixed, including when either old point vector is zero.
This proves equality of full records given the two exact
relations, even with both input shares and the relations
disclosed to the test. It does not disclose x,y,C.

**Qualification.** For example inserting a point from two
zero vectors uses A v=p0_new and w W=q0_new. DDH programming
of [A] or [W] on its own does not supply the plaintext A C,
y W and C W needed by (7). The free projections of Section 2
are useful only with sufficient common spare coordinates;
independent C,y at many slots have not been treated by
that argument. In contrast (6) only needs one group bank,
with no plaintext projections of it. I have no joint
programming proof for (7) across the actual slots.

**Verdict.** Exact signal and nuisance cancellation, with
whole-batch comparison, are proved in Sections 1-3 on the
stated representations. The first open step for the direct
smudged proposal is to supply a short matching correction
on the unrestricted changes, not merely a bound on EV.
For (7) there is the separate joint-programming obligation,
and even its solution would still need an exact prime-field
representation within price for the binary switches. None
of these is invoked as an assumption. No general December B
compiler follows here.
