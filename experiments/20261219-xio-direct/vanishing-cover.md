# Q14. A vanishing statistical discrepancy per square suffices

19 December 2026. **Author reduction, conditional on an open algorithm.**
[Q12](square-switch.md) asks for negligible-in-N computational gap in
(12.3). This alternative requires only o(1) total variation there,
but for a specified family of bit tasks built below. This includes,
for example, variation 1/log log n for sufficiently large n. Total
variation is a stronger type of comparison. The statements are not
ordered by generality. No bound of either type is assumed as a
cryptographic premise. In particular this is **not** a construction
of the missing covers.

The idea of truncating a signed expansion comes from the earlier
campaign's direct/amplification-v1.md, D11 in the worktree identified
by [plan](plan.md), not one of the files certified by freeze-v2.
Here a polynomial sharing of the *seed* lets a linear fraction of
parties be exposed. Only Q9's two independent premises are used.
There is no recursive appeal to a private compiler, no requirement
for a constant number of calls, and no loss exponential in n log n.
This note proves the argument directly.

## 1. Target and weak publication

Use [Q9](common-affine.md)'s scalar task and whole five-state
convention (rightmost acts first). Fix n, N=2^n, h in [n/4,n],
a=floor(h/2), b=h-a, I=2^a. A scalar input is a Boolean circuit
with a public depth bound o(n) as there, and an equivalent pair can
use different descriptions. The target is exact compilation on all
tapes and all addresses, comparing the entire padded lists on any
equivalent pair, not uniformity on lists or identity bridges.
Everything is generated in bounded poly(N) time.

Use Q9's original d from the local generator at seed length
2^floor(b/2), and **then** choose

    m=floor(b/(512(d+1))),  k=2^(8m), u=2^m,
    Q=2^floor(m/2), B=Q^2, J=I/B, P=n.

Letters B and J count rows in a square and squares respectively.
P is the number of parties. Work on the large-n branch; all constants
in this note are fixed before n grows.

We will request one independent weak issuer per party p in [P] on
a table of I rows and M=2^(b+o(n)) columns. It accepts a vector of
private bits per row and a **public** family of bit templates indexed
by column. Private bit indices for each column can differ; the
templates and the indices are fixed before the input vectors. Each
party's output is one whole-product list for the bit table, with a
fixed padded length saving a constant in the exponent of IM.
Write eta for the probability of *any* incorrect entry or whole
product of an honest list, uniformly on the required inputs. Hidden
failure decisions are not transmitted.

For any selected square and fixed inputs, let the laws on complete
party publications be R (honest), B0, C0 and S. The first three
are procedures given the input descriptions. S is a bounded simulator
given only the true bit tables on the selected square, the remaining
rows' descriptions and public parameters. No selected private
descriptions can be required by S. For enlarged nonuniform tests
as in Section 5 require

    R to B0: computational gap alpha,
    B0 to C0: total variation <= delta,
    C0 to S: computational gap beta.                                (14.1)

These are positive probability laws, efficient at poly(N), and gaps
are uniform over fixed inputs at each party and square, not over
the issuer's random coins. Auxiliary data independent of those
coins can be fixed. The weak target is

    alpha, beta, eta negligible in N,      delta=o(1).

Section 5 constructs the changes surrounding the one missing cover
step using the earlier independent premises. Section 4 will use the
fact that separate parties run with fresh independent coins conditional
on their inputs. Sharing the dictionaries of different parties is
not part of this construction.

## 2. Sharing the local computation

First form Q9 Section 3's fixed public universal formula and actual
garbling, but use a different local generator for its coins. For
each row i the private bits z_i include the row address. A column here
includes the original b-bit address and a within-garbling position.
Use M columns with uniform public padding large enough for both all
records and all raw coins. A fresh uniform u-bit seed s_i per row is
expanded to the raw coins by the same Boolean local generator premise
as Q9. Compose a fixed number of times, independent of n, enough
to exceed 2^(2b) outputs (e.g. choose the final stretch exponent
strictly greater than 2048(d+1)); truncate at the end. Denote the
sum of the single-stage gaps by eps_u. This also supplies any fresh
M-bit masks below. All intermediate lengths and N are polynomially
bounded in each other, with fixed possibly very large degrees.

Let t1 be the resulting constant locality and put d1=7 max(1,t1).
For every column j there is a known multilinear binary polynomial

    F_j(z_i,s_i)                  of degree <= d1.

Indeed a record uses at most seven inputs before this expansion.
Trace all dependency wires, not just the selected branches, and
expand the constant-size truth table. Circuit truth selectors are
private inputs of the universal formula, not private wiring.
Padded zero columns use zero polynomials. The vector F is an actual
encoding for every assignment, even when its coins are not uniform.
Its final decoding circuit above these entries has depth o(n).
The possibly very large d1 is **not** used to set m.

Take a binary extension field K with 2^l elements, l=ceil(log2(P+1)),
and P distinct nonzero public points a_p. A polynomial basis can
be chosen by the trial construction in the binary line proof. Let
pi be the linear functional selecting the coefficient of 1 in that
basis, so pi(1)=1. Put

    t=floor((P-1)/d1).

Independently for every coordinate v of (z_i,s_i) choose a polynomial
q_iv over K with that bit as constant term and t independent uniform
remaining coefficients. Party p gets its values q_iv(a_p) in bits.
Write q_i for the vector. Lift each F_j by the same monomials to K,
and let

    c_p = product_{r!=p} (-a_r)/(a_p-a_r).

The polynomial F_j(q_i(X)) has degree at most d1 t <= P-1.
The difference from its Lagrange interpolant at all P points has
P roots and smaller degree, hence is zero. Consequently

    XOR_p pi(c_p F_j(q_i(a_p))) = F_j(z_i,s_i).                    (14.2)

Independently per row and unordered pair of parties choose a fresh
u-bit seed for an M-bit mask as above. Give the seed to both endpoints.
The actual party output bit Y_ipj is the summand in (14.2) XOR
all its incident mask bits at j. The masks cancel exactly, even on
exceptional tapes. The full private description of p is just its
polynomial evaluations and incident seeds; no unused originals or
randomness for unrelated pairs. Its length per row is at most
l (|z_i|+u)+(P-1)u < k eventually, since |z_i|=2^o(n).
The actual output of the final compiler uses the XOR of all P
lists at each address, followed by the garbling decoder.

For each fixed j the computation of Y_ipj uses only a constant number
of field operations on l-bit inputs and an XOR of P-1 local mask
bits. Field multiplication over a polynomial basis is bilinear with
public structure constants; each output coordinate is the parity
of at most l^2 pairwise ANDs. The mask bits are public local truth
tables on fixed inputs at that column. The full template thus has
depth O(log(n+2)) in AND/NOT gates by balanced parities, including
the final pi. It is not necessary to select a private coordinate
of a u-bit string by a depth-log(u) multiplexer. The compiler fixes
the indices in **each column template**; Section 5 explains where
this addressing cost goes.

## 3. Exposing a subset of parties

Fix any subset U of at most t parties. Consider the joint law of
all selected-square party outputs Y, plus all private descriptions
of the parties in U there. Between the two equivalent scalar inputs
this has computational gap at most

    gamma = 2 B P eps_u.                                            (14.3)

Equivalence is needed on every address of each selected row. The
other squares can have arbitrary unchanged inputs. This is a joint
statement about whole bit arrays, not a single coordinate.

For each coordinate, at any t or fewer nonzero distinct points
the shares are uniform and independent of the constant term. Indeed
the first |U| nonconstant powers give a Vandermonde matrix with
nonzero determinant after division of each row by its point.
Thus even conditional on s_i, exposed shares are independent uniform.
The incident edge seeds of U are also independent of the constants.

In each selected row replace the masks on a spanning tree among
unexposed parties by independent uniform M-bit strings. For each
edge use a single full-generator comparison: its seed is in neither
exposed description, and every other item is computable without the
seed once this edge string is supplied. The XOR incidence image
of a tree on H vertices consists of every H-tuple with sum zero:
assign the incident edge at a leaf to give its desired value, remove
the leaf and adjust its neighbor. Thus the hidden outputs become
uniform subject only to their prescribed XOR. The formula includes
the case H=1. The exposed outputs are functions of their given
descriptions. Generate the hidden outputs now just from those and
the true F vector, no hidden shares required.

Hence we may replace the u-bit generator's *output coin array* in
F by independent uniform bits. In this comparison we sample exposed
shares independently of the seed, evaluate the original garbling on
the supplied coins and z_i, and sample the uniform XOR split.
With uniform coins Q9 Section 3 gives identical full garbling laws
for the equivalent descriptions, for each input column and hence
jointly. Reverse. There were at most P-1 edge changes and one
garbling coin change per row on each side. All exposed and hidden
data of unselected squares are independent of these fresh coins
and can be generated by the test. This proves (14.3).

## 4. One linear-size signed expansion

For one selected square condition first on all P input descriptions
to (14.1), including their private bits but not weak issuer tapes.
Use powers of 2 for the base of exponential rates except in exp().
Define

    A_t = sum_{j=0}^t binom(P,j) 2^j <= 3^P,
    D_t = sum_{j=t+1}^P binom(P,j) (2 delta)^j.

The one-square comparison of the whole real transcript has gap at most

    2 P alpha + 2 D_t + A_t (2 P beta + gamma).                     (14.4)

First change all independent R factors to B0, keeping every output,
at cost P alpha. Expand their product as a signed sum over subsets U,
using B0-C0 at indices in U and C0 elsewhere. The mass norm of each
difference is at most 2 delta on these fixed inputs. For |U|>t,
the mass norm of the product is at most (2 delta)^|U|, so the total
contribution to any test in [0,1] is bounded by D_t. This step uses
statistical distance of **complete** publications.

For the other terms, expand each difference into two actual probability
laws with signs. There are A_t terms counting multiplicities. In each
ordinary product change C0 to S only outside U, by (14.1), at cost
at most P beta. Average over descriptions. This product is now
efficient postprocessing of precisely the data of Section 3: generate
the exposed B0 or C0 on the actual exposed inputs, all other S with
their output tables, and all unselected inputs as needed. Its gap
across the change of square is at most gamma. Undo those steps on
the other side, restore the discarded terms, and undo the first
computational changes. This proves (14.4). The signed sum is not
a sampling algorithm, and no power of a computational advantage
was used.

For delta=o(1), eventually 2 delta<=1 and

    D_t <= 2^P (2 delta)^(t+1) <= 2^n (2 delta)^(n/d1).

The last inequality uses t+1=ceil(P/d1). The right side is
2^(-omega(n)) (zero if delta=0), negligible in N. The computational
loss 3^n is polynomial in N. This is the reason for using P=n and
allowing a *linear* fraction of exposed parties. The calculation
does not justify taking constant delta or a merely computational
gap in the middle transition.

## 5. Realizing the weak task, except for one step

Apply the inner Q9 formula garbling to the public column templates
for Y_ipj, including fresh inner coins. For fixed j its leaves use
specific bits of the party description. Public truth tables and
locations may depend on j. Pad these depth-O(log(n+2)) templates to
one bound with fresh copies per occurrence. Each uses poly(n) raw
coins and record bits per column. There are M'=M poly(n)=2^(b+o(n))
columns after a public power-of-two offset padding. Inner decoding
requires the same fixed operations on every column. For example
fill unused leaves by a repeated private bit x and gates computing
x AND NOT x when a constant is needed, or use public constant leaves.
The root mask and active records are decoded by Q9 without knowing
the leaf indices or the truth tables. The direct garbling law is
simulatable given the true Y bits, even for these different columns,
by the same independent-pad argument.

Use Q9's original local generator with input length 2^floor(b/2)
and enough stretch for M'<=2^(2b), and *the original d*, at this
inner stage. The coefficient expansion in Q9 uses as variables
the party input bits, the heavy seeds and k linear secret bits.
The first count is <k, the second <d k^(1/4), so the total is <3k.
Substitution at the actual leaf indices, known from j, still has
degree <=d per record. These indices affect **public precomputed
columns of H0**, not a lookup inside a Boolean formula. The complete
H0 cost is covered in Q12; its height is O_d(k^d). This avoids a
self-referential selection of m versus the locality d1. The Q12
load and read-count proofs still apply because they use the inner
record dependencies and M', not the outer number of hidden seeds.

Run Q12 per party independently at these dimensions. On honest
uniform pads use Cover0 and the common output map. This is R after
inner decoding, with eta <= J f0 for a per-square honest failure
bound f0. Program all B pads for the selected square as in (12.2),
still using Cover0; this is B0 and alpha <= B eps_L. Change that
one call to Cover1; this is C0. The **missing task** is to obtain
total variation delta=o(1) in (12.3), for the new inputs and active
dimensions just specified, while keeping f0 negligible. The
displayed auxiliary data A0,W,V,G must be retained. Uniformity here
is over fixed party descriptions and square, averaged over the
fresh Q12 coins. One can instead show this variation directly on
B0,C0 with all their issued lists. Cover1 must still be total given
the true inner garbled G and pad tapes, without the original party
description of the selected square.

Change each selected inner seed to uniform, then its generator
array to uniform as in Q12. Use the actual party output bits Y
to simulate the selected inner garbled strings now, sample new
programming witnesses and compute V from these strings. Keep the
common A0 and all other square generations. This gives S with
beta <= B (eps_L+eps_G), where eps_G is for the inner generator.
No old list flags or secret-dependent fallback appear. Inconsistency
in the common map can give a dummy. Only R needs correctness.
Thus this argument uses ordinary binary decision LPN with M'
samples and the stated rate, and the same Boolean local generator
premise for two different fixed stretch compositions.

## 6. Full scalar price and status

For q0 fresh calls the final gap, after verification and padding,
is at most

    q0 [ 2 P eta + J (2 P alpha + 2 D_t + A_t (2 P beta + gamma)) ].

Indeed the outer sharing and garbling are always correct, and by a
union bound only weak-issuer failures can trigger verification
failure at honest endpoints. First remove that branch in the proof.
Change one square of original rows at a time; the remaining rows'
party descriptions have the same distribution and can be coupled.
Telescope fresh calls. Nonuniform tests include both spellings,
the full issued lists and any later postprocessing. Use one size
bound for all comparisons, including generation of all remaining
tables and calls, as in Q9. Each ordinary comparison is at a fixed
polynomial in N and hence in its growing primitive dimension. None
of the signed terms requires advice indexed by all possible tapes.

The line lookup cost is Q12's with M' in place of M. Every actual
party list already includes the inner decoder on its offset
specializations, costing poly(n) copies. Compute the XOR of the
P resulting bits by balanced Boolean gates, then decode the root
garbling with its public offset specializations. Depth above the
lists is o(n), so 4^depth and all directly instantiated offsets
cost 2^o(n). Only P independent party lists are issued, regardless
of how often copied. For xi=1/(8192(d+1)) from Q12 the total is
<=2^((1-xi)h+o(n)). Check every address and all five states by
enumeration and on failure substitute the direct 2^o(n) program
for the input. Pad all outputs to 2^floor((1-xi/2)h) eventually;
use canonical scalar truth tables on the finite prefix. No hidden
wire or auxiliary setup is needed in the actual lists.

**Verdict.** This reduces the *rate* needed in the one statistical
step while keeping all other losses polynomial. Neither the needed
vanishing discrepancy nor a full same-wire compiler follows from
the length and overflow bounds alone. In particular the cover in
Q13 is exact only at its restricted scope. No recursive iteration
or extrapolation to a constant statistical discrepancy is claimed.
