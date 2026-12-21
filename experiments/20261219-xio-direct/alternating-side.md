# Q240. Removing basis choices from the two-list problem

21 December 2026 on 146675c with direct drafts.
[Q239](one-multiplexer.md) Section 2, [audit](
constructive-resume/q239-audit.md), [plan](plan.md).
**Forward algebra and positive one-side normalization.**
There is an exact common program for all presentations of
the same alternating matrix and error, at the physical
price. The other input to Q239 has in general a *different*
alternating matrix. The conditional reduction below
identifies this change precisely as a complement in a
random symplectic space. The space used for the proof is
not given to either issuer.

Keep B for every fixed polynomial positive source bound,
n-wire NOT/CNOT/Toffoli with distinct wires, rightmost gate
first, N=2^n, bounded poly(N) generation, exact same-wire
action on all tapes, one public length Theta(N^(1-eps))
for constant eps>0. Compare complete words given both
equivalent inputs even at unequal lengths with negligible
gap in N for nonuniform poly(N) tests and poly(N) fresh
calls. This is a base calculation under no new assumption.

## 1. Canonicalization at one input

Use Q239's common binary J of size M by d, d=3M/W, and
H=[J|U]. Put l=T^2. For a list X of l pairs let F have
columns u1,v1,...,ul,vl. Write S_l for the block diagonal
binary matrix of l two-by-two interchanges. Define

    L(X) = F S_l F^tr,
    b(X) = sum_i u_i .* v_i,
    q_L(x) = sum_(j<k) L[j,k] x[j] x[k].

Here .* is coordinatewise product and x is a binary address
row of J. Then L is alternating (symmetric, zero diagonal)
of rank <=2l and

    B(X) = q_L(J) + J b(X).                                   (240.1)

Indeed the two off-diagonal terms of a product give one
entry of L; the repeated-variable terms are linear on bits.
Thus P_H(B(X)+E) depends only on L and E for fixed H.
Simply forgetting the diagonal in an unprojected read
would be incorrect.

Here is deterministic canonical factorization on **supplied**
lists. At the first nonzero pair i<j of L in fixed order put
u=L[:,i], v=L[:,j], emit (u,v), and replace L by

    L + u v^tr + v u^tr.

This clears both rows and columns. In a basis with i,j
first, the eliminated top block is an invertible interchange;
the remaining matrix is exactly its Schur complement.
Thus the rank falls by two and the result is still alternating.
Iterate and pad with zero pairs to l. Call the resulting
list X*(L). It has polar matrix L, including for singular
inputs and the zero list. All d by d operations are private
and of bounded polynomial cost.

A clear program emits only the canonical pairs and

    c_H(B(X*)+E).

Its read is B(X*)+H c_H(B(X*)+E). The read differs from
the requested projected value by exactly E, *not* by
P_H(E), even if U is dependent. Optionally add a fixed
padded list for E at weight <=M/T and omit the list
on excess. The resulting program is exact up to that
threshold. Every field, including any subsequently applied
canonical correction or flag, is identical for any two
inputs with the same L and E at fixed J,U. Keep O(l d+d)
named-column uses and O(1) U uses up to polynomial factors
as in Q239. With the optional list this fits poly(n) M/T
global. The clear program need not emit L or perform a
dense quadratic evaluation at read time.

## 2. A complementary-pair experiment

The following law suffices for Q239. It involves no chosen
rare conditional input.

* Draw an ordered uniform full 4l-frame [F0|F1] in d
  dimensions. Form L0=F0 S_l F0^tr and L1=F1 S_l F1^tr.
  Independently draw J, E0,E1 with the same parameters as
  Q239 Section 2, and a fair d-vector w. Put

      U=q_(L0+L1)(J)+E0+E1+J w.

* Give the positive issuer J,U and just Li,Ei. It receives
  neither w nor the other matrix nor their sum. Compare
  both publications given the whole experiment including
  both ordered frames. Seek a read of P_H(q_Li(J)+Ei)
  within the same Q239 price. Gap and overflow bounds
  1/(512 C) suffice, C=2^100.

For the proof use the Q239 lists as the two column blocks.
The probability that their concatenation fails to have full
column rank is <2^(4l-d) by a union bound. Conditional on
success it is exactly the specified frame. Use

    w=z+b(X0)+b(X1)

from Q239. This is independently uniform given the lists,
errors and J, by translation. The postprocessor can form
the original z by the reverse translation from the full
comparison tape. Equation (240.1) shows equality of U and
of the required outputs. Rank failure can be charged as
a joint bad event; neither actual issuer tests rank of the
other list. Off-law inputs use bounded fixed defaults if
needed. The frame can equally be sampled using n^2 capped
iid trials with negligible error. No multiplicity factor
on the comparison is incurred.

Conversely, using the ordered lists instead of just Li
does not force a stronger base comparison on the frame
event. At a supplied Li of rank 2l its canonical factor
F* has full column rank and image im Li. Every ordered
factor is uniquely F* R with R S_l R^tr=S_l, since the
images coincide and multiplication by a left inverse
then gives this equality. Conditional on L0,L1 in the
frame law, the two ordered factors are independent uniform
on their respective possibilities: all pairs of such
factors give a full frame. Also w is independent, so U
does not bias these choices. To run an ordered-list
printer on an unordered input, sample a fresh such R for
the supplied matrix only. To compare given both original
orders one can use the two original orders in their own
respective calls for a test ignoring those orders;
for a test seeing them, independently regenerate both
outside orders given L0,L1. Translation back to z for an
outside test must use those same outside orders.

A uniform symplectic basis may be sampled recursively.
Draw a uniform nonzero vector in the current nondegenerate
even space and then a uniform vector pairing to one with
it (one affine constraint). Recurse in their orthogonal
complement. Every choice leaves a nondegenerate complement
of dimension two less, so by induction all ordered bases
have equal probability. Cap the nonzero draw at n^2 fair
trials with any fixed nonzero fallback. Each failure costs
at most 4^(-n^2); an empty space needs no draws. Transpose
the basis matrix as needed for the displayed convention.
The distributions in this paragraph use only known
linear spaces and fresh coins.

## 3. What differs after these identifications

For the forward frame let L=L0+L1. It has rank 4l and
image V=im[F0|F1]. Give V the alternating nondegenerate
pairing whose matrix in that frame is S_(2l). This pairing
depends only on L: replacing the factor by another full
factor right-multiplies it by a matrix preserving S_(2l)
on both sides, since the interchange matrix is its own
inverse. Equivalently it is the inverse form on the image
of the alternating tensor. It is not necessarily the
restriction of the ambient binary dot product or of the
ambient matrix L.

Conditional on L, the two images are a uniform
nondegenerate 2l-dimensional summand and its orthogonal
complement for that pairing. Indeed the full factors are
uniform among symplectic bases. Each nondegenerate summand
and its complement have the same number of ordered basis
choices by the recursion above. Conversely the two
summands with this pairing determine L0 and L1 by taking
any symplectic bases there. In particular all their
internal pair rotations in Section 1 act within a single
choice of summand.

**First open operation.** Produce a short publication
whose whole law agrees sufficiently under this complement
change, with the corresponding noise change and the same
common U. The actual issuer starts from just one supplied
summand tensor, not a basis of V. The equality proved in
Section 1 removes the internal choice of basis and nothing
more. Uniformity over bases alone does not establish
the desired comparison.

## 4. Check

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_alternating_side.py

[Results](alternating-side-results.json). All 65536 lists of
two pairs in dimension four give the same deterministic
representation per alternating matrix and a correct projected
read on the full four-bit grid at fixed additional column
and error. This gives 64 canonical records, including the
singular cases. The 20160 full frames give 28 invertible
alternating matrices. Each has 20 ordered decompositions
into a pair of planes, each with 36 choices of their two
ordered bases. These counts verify the finite identities
only, not the unproved change of publication law.
