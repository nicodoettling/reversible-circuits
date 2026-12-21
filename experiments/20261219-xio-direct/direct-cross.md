# Q167. Direct scalar route from one rectangular matrix comparison

21 December 2026 on 146675c with the direct drafts.
[Q166](cross-masks.md), [tracks](constructive-resume/tracks.md)
Sections 1-2, [array](binary-route/array.md) Sections 1-3 and 8,
[outer](review-q9-q11/outer.md), [contract](plan.md).
**New direct construction, one outstanding quantitative estimate.**
This is an alternative application of the algebra in Q166. It
bypasses every private batch amplifier, the four streams, the
local generator, the binary decision inputs, the tile laws,
the helper and the single-error public dictionary problem. In
exchange, it needs a **negligible** matrix gap, not the constant
in (166.2). No matrix gap is taken as a hypothesis. Below is a
bound in terms of actual experiments and a statement of what
is not proved about that bound.

## 1. Target and inputs actually needed

Use the full December B contract: for each fixed polynomial source
bound on n wires, positive distinct-wire NOT, CNOT and Toffoli,
rightmost gate first, N=2^n, bounded poly(N) generation, same
permutation on all tapes and inputs, same wires, public length
Theta(N^(1-eps)) at some constant eps>0. Given both equivalent
descriptions even if lengths differ, require negligible-in-N
gap on complete words for nonuniform poly(N) tests and poly(N)
fresh calls. This is not a PRP comparison on function evaluations.

Target the **actual** scalar entry interface of array Section 3.
Let n/4<=h<=n-3 and l=ceil(log2(n+2)), and use common Boolean
depth D=floor(n/l^6), or a fixed constant multiple with rounding.
What matters here is (D+log n) log n=o(n); arbitrary o(n) need
not suffice. The array entry descriptions, including fixed
punctures and threshold splices, have the stated stronger
depth bound by that section. The promise concerns scalar
circuits that agree as functions, not as descriptions.
Use the dimensions

    t=floor(h/7),    T=2^t,    M=2^(h-t),    T^6<=M<128 T^6.

The first t bits of the argument are the row i, all remaining
bits the address m. Use exactly the q,Z,S,B,J,Jhi,Jn,a,b'
of Q166 at the original n, a=b'=d0 l0 with d0=n^c for fixed
c>=3. Denote by beta_h the gap of (166.1) at these **new**
T,M and enlarged test size. Only the single designated entry
in column 1 of C is shifted; do not sum over M. The other
ordinary term Ebox is exactly that of tracks (1), reducing
from the same decision input at Z as in the direct array.
No scalar theorem from the earlier campaign is invoked.

## 2. Two fixed tracks at every row

Expand the public depth bound as a full binary tree. Fill all
positions in fixed order; at a shorter branch propagate the
required child by a projection gate. Duplicate repeated uses.
A leaf has a fixed one-hot selector on 0,1 and the h input
bits. An internal vertex has four table bits. Thus one fixed
Boolean circuit with address bits, row bits and a description
of u=O((h+2)2^(D+1)) bits evaluates any requested function.
Use an OR of selected inputs at a leaf, and a four-entry
multiplexer at a node, over AND/NOT. Its depth is
d1=O(D+log n); its public syntax depends only on the common
bounds. A missing slot never gives a different track shape.
For a row, hardwire the t row bits **as public constants**,
leaving an evaluator on the M addresses and the description.
There is no encrypted index lookup. Zero-depth and constant
circuits are covered by the same layout.

At each row choose an independent private fair active position
among two tracks. Use the same supplied description at all
rows but fresh keys and fresh arrays. Write d2=d0+1,
m0=d2 ell and Gamma for the d2 by m0 block powers of two
mod q. One active track has one uniform secret k' of length
d0 over this ring. For each description bit x use an
independent uniform d0 by m0 matrix G and independent B-box
row e; its published array is

    C_x = [ e - k' G ; G ] + x Gamma  mod q.

An inactive track consists solely of independent uniform arrays.
Everything has a fixed deterministic order. Evaluate the
public tree at each row and address on its two tracks by
constant bits times Gamma, NOT from Gamma by subtraction and
AND by C_left Bits(C_right) using canonical binary digits.

For k=(1,k'), one active array satisfies k C_x=x k Gamma+e.
Under AND the new error is

    e_left Bits(C_right) + bit_left e_right

and under NOT the error changes sign. Therefore choosing the
last column of the first gadget block as y_ij(m) on track j
of row i gives, for any populated track,

    k y_ij(m) = (q/2) f(i,m) + g_ij(m)   mod q,
    |g_ij(m)| <= B(m0+1)^d1 <= 2^(2 n^2)                       (167.1)

eventually on **every** tape. The factor bound follows from
d1 log(m0+1)=o(n), even with constants depending on c.
No property is needed of a dummy evaluation.

The public Y has M rows and w=2 T d2 columns. At address m
concatenate y_ij(m)^tr for **every** row and track, taking
the canonical lifts. In the private T by w array H, place
each active k on its own row and block and zeros elsewhere.
A complete run prints the public tracks as needed in the
deterministic program and uses (166.3), with no separate
answer column, no helper and no auxiliary basis. V,C,O,L,K
are as there. H and the active positions are not printed.
All operations that use only the public data can instead
be applied before emission.

## 3. Utility and whole publication

The leading term of (166.4) has signal Z/2 times the answer
and absolute error <=S 2^(2 n^2). The remaining error bound
is exactly

    w q^5 + b' B(J+q Jhi) + a Jn.

Their sum is <Z/8 eventually. Thus testing the open interval
(Z/4,3Z/4) is exact, with no row overflow, postselection or
probability of a bad tape.

For two equivalent descriptions use a row-by-row hybrid. Keep
both descriptions given. At the changed row use a fair private
permutation assigning tracks to the two descriptions. Install
the second on the unused track, switch H to it, then erase
the first. Installation and erasure cost in total

    2 Ebox(u m0,B).

Each uses a *single* ordinary comparison at modulus q for
the whole row's array before adding the known x Gamma
terms. The bottom blocks and translated tops have the
correct law. Everything else uses the actual public arrays;
H uses no key of the challenged track. This reasoning retains
the program and all other fields. There is no need to change
all repetitions of a gate label in a common challenge, or to
claim that the two propagated errors agree.

In the fully populated middle let v be the centered difference
of the proposed and old coefficient rows modulo q. By (167.1),

    Y v = g_new - g_old   mod q

at all M addresses. Indeed both evaluations use the same
fixed row and compute the same bit there. The small lift has
magnitude <=2^(2 n^2+1). The proof of Q166 Section 3 applies
literally with this vector of errors, w as here and the new
T,M. Its only requirements were a public Y, the two known
coefficient rows in this step and the bounded congruence.
In particular the error does not have to factor. For a
single scalar the resulting complete public gap is at most

    T [ 2 Ebox(u m0,B) + 2 beta_h
       + M 2^(3 n^2)/J + M(w q+1)/Jhi + T w B q/q^4 ].         (167.2)

The use of a fair position ensures the final endpoint has the
genuine distribution, not a row with a fixed side marker.
All tests and postprocessing use at most polynomial size in
N including the other rows. If the two original descriptions
have different lengths their common format is still the fixed
tree; the comparison retains both descriptions. Only the
ordinary term and the still unresolved beta_h need computational
estimates. No fresh-call or external hybrid loss has been
omitted from a **claim of completion**: no such claim is made.

## 4. Physical implementation without a batch oracle

Use literal instructions on the h input bits, with even
permutations, and target a specified 5-cycle on true and
identity on false, on **all five states**. Use the fixed
five-cycle commutator rule of the earlier scalar construction:
at an AND gate each branch and its inverse are used once,
with suitable fixed conjugations. NOT uses inversion and
a constant. This gives O(4^d) copies at fan-in-two Boolean
depth d by expansion. A bit returned as a 5-cycle can
instead return a double transposition via a constant number
of copies: conjugate the cycle to prescribed 5-cycles and
multiply, since the 5-cycles generate A5. The reverse
conversion holds as well, using products of double
transpositions. Odd relabeling is a reindexing of an entire
instruction, not an odd gate printed in it. All tests are
whole-product tests. Equalities to fixed addresses or rows
cost poly(n) gates by balanced AND. Disjoint selections use
an XOR, concatenating words returning the same involution.

A single y_ij(m) bit above its ordinary h-t argument bits
costs 2^o(n). To see this, each arithmetic AND on encrypted
arrays uses per output entry at most m0 products by bits
and one modular sum. With m0,ell polynomial in n this has
depth O(log n) by shifted partial products, parallel triples
and final parallel carries; canonical truncation just keeps
the low bits. The same bound handles NOT. Thus the original
Boolean depth becomes O((D+log n) log n)=o(n) before
five-state expansion. At fixed i,j each ciphertext entry
is a **constant** of this subprogram. It has no row
multiplexer, because the Y vector supplied to the scalar
dot product is the same at every requesting row.

The total L Y^tr is a sum of w=2 T d2 integers, reducing
mod Z. For each fixed track coordinate a bit of the L
coefficient is selected by T tests of the first t inputs.
A bit of one term therefore costs <=T 2^o(n), including
both operands and ordinary integer multiplication. For the
sum use [the literal carry construction](
discovery-resume/literal-majority.md) and [the extension to
integer totals](discovery-resume/q163-audit.md) Section 3.
Here is the accounting explicitly. Use canonical nonnegative
residues, with l0+ceil(log2(w+1))+1 positions in the sum.
Reduce each product mod Z **before** feeding these positions;
they need not fit the full untruncated product. Each triple
of integers gives parity at cost three and
the shifted carry at cost twelve times its input-bit cost.
The carry uses x XOR ((x XOR y) AND (x XOR z)), with the
twelve-copy conjugation identity of that note. Keep the
same-stamp rule with delays 102 and 230, and potential
2^(5 stamp/1472); the output sum of potentials for a triple
is below three times its original unit. With 2^(stamp/64)
bounding the bit cost, this charges at most w^(23/5) copies
per terminal bit. The O(log(w+1)) remaining integers are
finished with an extra poly(n) factor. Thus L Y^tr costs
at most T^(28/5) 2^o(n). In particular there is **no**
extra w after this expansion.

Evaluate C O and V K separately. They have only a or b'
terms. Each coefficient bit uses T row options and each
table bit M disjoint address options. A single-bit choice
of a stored value on disjoint addresses does not require
an M by T product scan: compute the two factors first
and then the multiplication. Thus the cost for these
two totals is <=(M+T) poly(n). The final subtraction
and interval test use poly(n) copies. All instructions
are constants or choices on a single input bit after
expansion. The resulting literal length is

    2^o(n) [ T^(28/5) + M ] <= 2^(6h/7+o(n)).                 (167.3)

The tables K,O each have only poly(n) entries **per
address**, shared over all requesting rows, which matters
for the second term. Layout may be fully padded with
identity instructions, e.g. to 2^floor(7h/8) eventually,
since 7/8-6/7=1/56 and h>=n/4. The architecture and
padding are fixed by public bounds, not by whether any
subformula can be shortened. All tables and precomputations
are polynomial in N, including exhaustive verification
of the scalar on its domain and five states. At finite
startup use a deterministic common truth-table program
by individual disjoint input tests with a fixed maximum
length and padding. No finite startup is selected by an
unproved security threshold.

## 5. Handoff and the actual open question

This gives the shape of the scalar input of [array](
binary-route/array.md) Sections 1 and 3 with xi=1/8.
With (167.2) retained as delta_sc there, take chi=1/32,
alpha=chi/(2+chi)=1/65, eta=alpha/8, gamma=1-alpha/3.
Its (A5) gives prepad transition exponent 1-7 alpha/16,
strictly below gamma. Subject to the [outer](
review-q9-q11/outer.md) dependencies, including the
separate array estimates, the routing proof and the
full-permutation shuffle estimate, the conditional final
gate saving is

    eps = alpha/144 = 1/9360.

At large n the public output gate length is
2^floor((1-eps)n). For a serialized-bit target use the
floor after division by 2+3 ceil(log2(n+1)) instead.
Use the actual surplus, first X_a CX_ab X_a CX_ab X_b
when odd and then doubled NOTs. For fixed small n>=2
use canonical enumeration and pad to s(n)+6 as in outer;
n=0 empty and n=1 needs an endpoint-dependent empty or
NOT. A single common length across both one-bit functions
is impossible with that alphabet. These are asymptotic
bounds. No assumption on an input graph or on the number
of nonlinear gates beyond the original polynomial bound
was made.

For **this direct route** the missing step is a constructive
proof that beta_h in (167.2) is negligible in N uniformly
over the displayed range at every enlarged poly(N) size,
or a replacement that gives a negligible scalar bound overall.
The ordinary Ebox term also retains its specified quantitative
black-box condition. Under such estimates multiplying by T,
the number of entry, threshold, recursive and outer uses,
and finally the number of fresh calls preserves negligibility
since the existing handoffs are polynomial in N at fixed
exponents. In particular a constant beta_h does **not**
suffice here. Q166 has a different size regime and an
amplification step with separate dependencies. The cited
upper handoffs have not been independently recertified here.

This one comparison is wholly independent of the circuit
family and the auxiliary scalar construction: it contains
only (V,R,C,D0) of (166.1). Its definition gives no bound
on it. Do not endorse it as a new assumption. No pairing,
evasive implication, conditioned input, iO call or comparison
of private error transcripts is used in the steps above.

[Physical review](discovery-resume/q167-physical.md) Sections
1-2 checks the five-state implementation, including the
distinction between the row of a track and the requesting
row. The [small counts](direct-cross-results.json) cover only
forward arithmetic and floor inequalities. Their recurrence
tests are not proofs of any gap.
