# Q113 audit and a single unweighted query shape

20 December 2026. [Checkpoint](fold-checkpoint.md),
[Q113](../folded-lists.md), [December B](../plan.md).
**Audit: no blocking gap. Proved new transfer conditional on the
algorithmic task below.** All positive levels can request one fixed
unweighted XOR shape on polynomial-size ordinary permutation sources.
No matrices, variable fold widths or nonpermutation source descriptions
are needed in that task. It still asks for aggregate information, not
just pointwise lists of ordinary images.

## 1. Audit of Q113 as written

* Equality between different child pairs either is impossible or costs
  1/N before fixing the matrix. The conditional expectation only uses
  child lists already fixed. Across x the two child queries together
  have multiplicity two, including when a child's false readings depend
  on low bits. The root needs its own E charge. Thus (113.2) holds.
* The active parent at level l is evaluated at x, also its own child
  address at level l+1. The true child value at each level is covered
  at x and at the sibling. Injectivity forces its value, not its index;
  Boolean products handle duplicate paths. No off-path induction needed.
* The depth estimate includes the sibling OR and d product layers.
  The root term after expansion saves alpha/8-alpha/100, more than
  alpha/16, with its equalities made directly on the affine context.
  Multiplication by the Q110 sort factor leaves 11 beta/16 saving
  from beta=alpha/16, more than beta/3. Its final beta/20000 is
  alpha/320000, sufficient. At fixed prior outcomes the two prefixes
  of matrices agree, so switching complete attempts is legitimate.
  N exp(-sqrt(Q)) is negligible. No comparison for the private
  spelling used directly as a reading follows from these calculations.

## 2. Simpler sufficient task

Use the Q113 positive NOT/CNOT/Toffoli convention, rightmost gate
first, arbitrary fixed polynomial input bound s, N=2^n, rational
0<alpha<=1/4. Use E=N^(1-alpha), d=ceil(log2(n+2)),
Q=2^floor(alpha n/(10000 d)) as there. Put

    h=w=floor(alpha n/16),    R=floor(alpha n/4),
    m=ceil(log2 n),           S=h+m.

All statements below are eventual, so R>=S+w+2 and w>=1. Keep the
ordinary P menu at level zero. The only other requested procedure,
on a polynomial-size positive n-wire permutation word W, is for

    U_W(a) = XOR_{b in {0,1}^S} projection_w W(a_high,b),          (F1)

where the low S input bits are summed out, a is a full n-bit address
and projection_w uses a fixed w-bit field outside those slots.
Use Q113's same menu, coverage and complete comparison requirements
for this w-bit function (positive-level reading format). In particular
the readings may depend on all n address bits, and may also be
projections of ordinary words. A single procedure with just two
choices (ordinary, (F1)) suffices. The polynomial bound for W can be
taken to be C (n+1)^6 (s+1) for an absolute constant C, by the
construction below. One may restrict to the corresponding W pairs
arising in the construction. The one-draw version works with the
same Q113 rate. All parameters must hold simultaneously.

**Conclusion.** Comparison B holds, for example with
epsilon=alpha/10^6. The proof uses S fixed at every call even though
level l only sums over l actual bits. It is not necessary to compute
any of the large parity tables by a short word.

## 3. Narrow folds

Split x=(c,z) with c consisting of R reserved original bits and z
including the h slot bits. The c field is a slice index, not clean
workspace. Replace the first fold by

    F_1 = B_0 P(x_0) + B_1 P(x_1)

with two w by n binary matrices. For l>=2 use Q113's rule on w bits
with invertible w by w matrices. Fix these after obtaining the child
menus. Independent random B_0,B_1 give pair collision probability
2^(-w). A uniform invertible matrix at later levels gives probability
at most 1/(2^w-1), since a nonzero vector has uniform nonzero image.
For a deterministic choice it suffices to enumerate multiplication by
nonzero field elements in a fixed binary basis of GF(2^w): their
action on nonzero vectors is regular. An irreducible polynomial can
be found by testing monic degree-w candidates by trial division up
to degree floor(w/2), in poly(N) time. Alternatively use the elementary
column procedure below. Choose B_0,B_1 by linear conditional counts
as in Q113. Thus each stage loses <=N Q^4/(2^w-1) addresses.

For the elementary alternative fix images of successive basis vectors
in order, always outside the span of earlier images. Conditional on
these choices a vector in the domain span has known image; any vector
outside has uniform image outside the current image span, by completing
bases. Evaluate the expected collision sum for each possible next
column and minimize. This is poly(N) work without enumerating matrices.

Each coefficient column in F_l is now particularly simple. The weight
at a filling of the first l slots is

    D_l = M_l^(i_l) ... M_2^(i_2) B_(i_1).                        (F2)

Here exponent zero means identity. The next two sections implement
all columns in a single unweighted sum, without computing the entries
of a long matrix product by a shallow Boolean formula.

## 4. A sparse conditional triple with polynomial source cost

Fix a slice c and one bit k of P. On each row z of 2^R labels write
a=c and choose five additional distinct labels b,f,u,v,w0. We want
the triple (u a v) if P(c,z)_k=1 and identity otherwise. In this
section count disagreements of permutations on the entire n-bit
domain. There is a polynomial-size word, depending on the spelling
of P but with its **entire permutation** determined by the table,
which differs from this ideal on O(N/2^(2R)) points.

Use [Q108 Section 3](../exact-probes.md) just once, without colors.
With nonzero t having t_k=0 let V=P^(-1)(y -> y+y_k t)P.
Choose t by table scans to minimize the number of moved points in
the six named labels (over all rows) with partner in those labels.
Their set has size 6N/2^R. Each moved point has uniform partner
among N/2-1 others for uniform t. Hence the minimum is at most
(6N/2^R)^2/(N/2-1). This charges all contacts, including those
between different rows.

Let M,L,T,G be simultaneous products of (a b f),(a u v),(u v w0),
(u a v) over the rows. With [A,B]=A B A^(-1) B^(-1) use

    G [[V M V^(-1), L], T]^(-1).                                (F3)

For the proof only, delete from M each triple whose row has a counted
contact starting at a,b or f. There are at most the counted number.
For every remaining triple the moved named points of V M V^(-1)
are outside the named sets and the fixed ones are unchanged.
Different image triples are disjoint. Thus if a moves the inner
commutator is trivial there, and if a is fixed it gives (a Vb u),
then (u a v) in the outer commutator. Outside images are restored.
Deleted rows have at most three discrepancies each. Reinstating
the deleted triples in (F3) adds at most a constant times their
number by bi-invariance and the fixed number of copies. This proves
the bound. The printed word has **no deletion table**. The fixed
label triples use the polynomial construction of Q24 Section 1 on
the R label bits; V uses the short original and its reverse.

## 5. Turn the tags into an ordinary unweighted sum

For each l,c use a separate word W. Its input has the same n bits:
the row z and R label bits, now viewed as temporary tags. For the
call (F1), sum over the actual first l slot bits in z, and S-l tag
bits, including a field of m tag bits. Outside the summed labels
reserve two marker bits and a w-bit data field in the tags. The
projection in (F1) is that data field. Ordinary wire permutations
on the input and output arrange this fixed query shape.

For k=1,...,n let p_k be a distinct tag in the summed m-bit field,
all other tag bits zero. Conjugate the word (F3) for bit k by a
row-preserving permutation of labels that sends its ordered triple
to

    (p_k, p_k+e_mark1+D_l e_k, p_k+e_mark2),                     (F4)

where the column is placed in the data field. To implement this,
first send the triple to the same three points with zero data by
an affine permutation of the tags. Then if marker 1 is on, XOR
B_(i_1) e_k into the data (constant and single-slot controlled
flips with this extra control). Apply M_j to the data conditional
on i_j for j=2,...,l in order. These controlled linear bijections
use O(w^2) Toffoli gates per matrix by controlled row additions and
swaps. They leave the other two zero fields zero. All these maps
are full permutations independent of any loaded register values.
Only their action on the three named labels was prescribed.

Multiply the n conjugates in order. In the ideal product the triples
for different k are disjoint, and exactly p_k of each triple is
in the summation subcube when all unsummed tags are zero. Its
output data is the desired coefficient column if bit k is 1 and
zero otherwise. All other summands have zero data. Thus for those
unsummed tags, (F1) is exactly F_l in the ideal, even if a column
vanishes. This use of different **summands** for different k is
why no initialized accumulator for n answers is needed. The actual
product differs from the ideal at O(n N/2^(2R)) full points. All
sources W have polynomial length: n constant-copy uses of (F3)
and O(n l w^2) matrix gates plus polynomial label relabelings.
Every W computes the same full permutation for equivalent original
spellings given the same public choices, not just the same sum.

For the menu at original address (c,z) query the c-th word's menu
at (0,z) in its input coordinates, using XOR of the fixed c on
the tag bits and the input wire ordering. This is a fixed bijection
for a fixed c. The original slot values are retained, and the
unused summed tag bits are set by that same translation of c.
Each menu miss costs at most one original address on its slice.
One discrepant summand can corrupt at most 2^l original addresses
on the slice, since only the l original slot bits vary there.
Over all slices the missed count at level l is at most

    2^R E + O(n N 2^(l-R)).                                      (F5)

Only Q menu indices are needed at any x: use index p of the menu
for its own slice. Choose the next fold on these assembled lists.

## 6. Handoff and limits

Apply the exact same Boolean path proof as in Q113 with a w-bit
root, w-bit internal values and the rectangular first relation.
Using (F5), the factor two child multiplicity, and Section 3,
the total error is bounded by

    poly(n) (2^R E + N 2^(h-R) + N Q^4 / (2^w-1))
       <= N^(1-alpha/32)

eventually. The true root table still costs poly(n) N/2^h.
For one internal reading bit first assemble its conditional triple
by XOR over slices gated on c. A fixed slice query, even on a
sibling, is an affine precomposition and Q108 at eta=alpha/16
applies. Use the linear XOR rule of Q109 Section 4. Slice choice
therefore multiplies the word-probe term by 2^R, **not** the
root-table term, and is done before the Boolean matrix products.
The conditional comparison price including all repetitions is

    poly(n) 2^(alpha n/100)
       [ 2^(R+alpha n/16) (E+1) + N/2^h ] <= N^(1-alpha/32).

Use Q110 Sections 2-3 as in Q113, with beta=alpha/32. The menu
bound holds eventually; 5 beta/16 of sorting overhead leaves
11 beta/16 saving, and beta/20000>alpha/10^6. This gives the
claimed exact word after verification, repair and padding.

All t choices in (F3) are from tables. For a fixed earlier
history, including the matrices, the two W spellings are
equivalent. The switching proof of Q113 therefore applies to
all 1+h 2^R menu positions with their bounded attempts and
dummy on exhaustion. The extra count is polynomial in N and
does not affect negligibility, also for the one-draw variant.
Only compared outcomes and common table data enter the printer.
Use the same finite conventions and actual fallback as Q113.

**Remaining task.** Produce comparable lists for the ordinary
P images and for (F1). In (F1) only one fixed, unweighted
subcube and one fixed output projection are needed, on ordinary
short permutation words of the explicit form above. Pointwise
coverage by ordinary words alone would not justify summing them:
the correct index can differ at each of the 2^S summands.
