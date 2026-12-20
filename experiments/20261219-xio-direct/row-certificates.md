# Q95. From short equations to short programs

20 December 2026. **Author proof of a general transfer.**
[December B](plan.md), [graph application](hidden-edges.md).
The question is comparison of **whole descriptions** for equal
functions, not uniformity over words. No premises about hardness
or comparison between security experiments are used in the
combinatorial argument.

It suffices to find useful equations, not useful rows. In particular
one need not learn a system of hidden row labels, invert a large
system of equations with shifted variables, or iterate a local
update until it loses its initial condition. Each row will be
read directly from one equation and a few full reference rows.
Neither the chosen equation nor the references need be private.

## 1. General selection lemma

There are I vertices. A listed hyperedge e is a nonempty set on
which **each** vertex can be read using the others. All algorithms
are charged for the actual list. Let A0 be the largest size of a
set containing no edge. No algorithm to compute A0 is needed.
A set of references C is adequate when for every i outside C
there is an e containing i with all of e minus i in C.

**Deterministic bound.** Scan vertices in increasing order,
starting at C empty. At i, if a listed edge contains i and
all other members are already in C, retain the first such
certificate and do not add i. Otherwise add i to C. Then

    |C| <= A0.                                                  (95.1)

Indeed a complete edge cannot appear in C: its last vertex
would not have been added. Moreover each retained certificate
continues to reference only C. This argument covers singleton
edges (their vertex is never added), an empty list (add all
vertices), and repeated certificates. It uses no arity bound
and costs polynomial time in the actual list. There is only
**one level** of references. With externally prescribed
orientations the last vertex of an edge might not be readable
from its predecessors. The assumption of all orientations
avoids this issue. Alternatively, a bound on all possible final
sets follows directly if each larger subset admits an equation
for its last vertex using only other vertices of that subset.

It even suffices to have a bounded algorithm which, given the
current C and new vertex i, finds some certificate whenever
adding i would complete a member of an underlying family.
The family used for the proof need never be enumerated or
recognized. Extra valid certificates can change the selected
set in either direction, but cannot spoil the bound: C still
contains no edge from the underlying family. In particular we
need not choose the same representation of any hidden quantity
in two different equations.

## 2. Parities with translations at different occurrences

Take fixed d>=1 bounding all edge sizes, h=Theta(n),
a=floor(h/2), b=ceil(h/2), I=2^a, J=2^b.
The vertices index the rows of an explicit table f_i(j) of bits.
Use binary column addresses, with + meaning XOR here. For an
edge e require a supplied shift u_ei of b bits per incident i
and a whole five-state program for

    B_e(j) = XOR_{i in e} f_i(j+u_ei).                           (95.2)

Bound its actual length by D. Check every equation at every
address on all five states. The permitted lists have identity
or a fixed 5-cycle on all five states, rightmost acts first,
and use constant or input-bit choices of even permutations.
Edges can have different shifts at every occurrence of i.
No relation between the shifts on different edges is required.

For i outside C use its selected equation e(i). The exact rule is

    f_i(j) = B_e(j+u_ei)
              + sum_{v in e minus i} f_v(j+u_ei+u_ev),          (95.3)

where e=e(i) and u_ei denotes the shift for i at this edge.
This follows by substitution; every row on the right
besides the equation program belongs to C. For a reference
row use its own unshifted lookup and no equation.

There is a literal whole-program implementation on h bits of
price, for fixed d and r=max(1,|C|),

    poly_d(n) [ I (1+D) + I J (r/I)^(1/16) ].                   (95.4)

For the first part use one copy per nonreference row, with the
fixed XOR shift just reversing the options at selected positions.
Guard each by equality of the row address and XOR. The second
part uses <=d slots, one for each reference needed, including
the reference rows themselves. In a slot, group requests by
which reference row they use. For one group of s>0 requesting
rows, with specified shifts w_i and reference table F, we need

    1[i in group] F(j+w_i).

Its length is <=poly(n) J s^(15/16). This takes a little care
because the requesting rows need not be consecutive. Here is
the direct version of [the translated lookup](review-q9-q11/open-audit.md)
Section 1.

Put t=ceil(log2 s)<=b, and separate the last t address bits.
For each fixed corrected prefix of b-t bits, the prefix guard
can be computed by a scan on the s actual row addresses testing
the prescribed prefix of j, with cost poly(n) s. In the suffix
write x for the last t bits of j and y for those of w_i. Take
the Boolean multilinear polynomial of the specialized F, and
truncate at degree floor(2t/3). It agrees at all x+y of weight
<=floor(2t/3), and there are at most 2^(H2(1/3)t) exceptions.
Here H2 is binary entropy, H2(1/3)=log2(3)-2/3<15/16;
the binomial tail bound follows by weighting by Bernoulli(1/3).
Each correction is an equality test on x+y by a scan of cost
poly(n) s.

After substituting x+y each monomial has x degree or y degree
<=floor(t/3). Assign it to one such side and collect by the
small monomial. There are at most 2 * 2^(H2(1/3)t) products
of a function of x and a function of y. The former is a
2^t lookup and the latter a scan on the s listed i. Outside
this group the prefix guard is false. Counting the 2^(b-t)
prefixes gives the displayed price; t=0 uses a literal lookup.
All expansion and coefficient work costs 2^O(h), including
fixed ties. Use the constant-copy AND and linear-sum XOR
rules of [Q93](affine-residual.md) throughout. Finally
sum s^(15/16) over the groups in a slot by concavity:
the sum is <=r^(1/16) I^(15/16). This proves (95.4).

When all shifts are zero the simpler bound
poly_d(n)[I(1+D)+r(I+J)] follows by one scan of requesting
rows and one literal lookup per reference in each slot.
The assembly never requires a distinct full table for
every translated occurrence.

## 3. Shared checks instead of an individual program per edge

Here is a useful alternative for a **public** record P, either
deterministic from f or subject to a full equal-function
comparison at the required sizes. Permit the edge verification
algorithm to use f and P, but print a shared calculation that
uses only charged data. Suppose each equation has 2^o(n) bits
of parameters, including its d row indices and shifts. Evaluate
the check bit at the common column j by a fixed bounded-fan-in
o(n)-depth circuit above

* the parameters, common data and selected row words;
* column words at j+v, where each v is given in the parameters.

Use at most 2^o(n) data bits and distinct input slots per
evaluation. Each row or column word is precomputed once with
2^o(n) bits per row or column; a finite menu of 2^o(n) such
shared tables is allowed. All operations and schedules are
public postprocessing, including arbitrary recomputation on
intermediate records. Verify the **bit** (95.2) everywhere
before accepting an equation. No unreleased value may be
used for this test or to identify the equations.

In (95.3) compose every v with the additional shift u_ei.
The chosen parameters, selected row words and enable flags
are just lookups by i. For a column bit, Section 2's translated
lookup now has a **single group of size I**: it costs
poly(n) J I^(15/16), even with different shifts at every i.
A shared table number, if needed, is selected by a multiplex
over the menu; for each bit slot just take a copy of the
lookup with the prescribed shift for that slot. A circuit of
o(n) depth above these inputs costs 2^o(n) copies by the
whole-product rule. The rest of (95.3) uses exactly the same
reference groups as before. Thus, for r=max(1,|C|),

    length <= 2^o(n) I J (r/I)^(1/16).                          (95.5)

There is no I-fold replication of a J-entry table in this
bound. If r<=I^(1-rho), one may take any fixed scalar saving
xi<rho/32 before other handoffs.

## 4. A sufficient condition for encoded records

For example take the whole-record interface of [Q89](
two-column-shift.md) at a prime order p, Delta=floor(p/2),
and public operations on canonical group strings. It provides
at each address

    Y_i(j) = [Delta f_i(j) + w_i(j)].

Use only public multiplication, inverse, powering by known
scalars and equality. For this application require 2^o(n)
width and o(n) evaluation depth above the lookups in Section 3.
This is a cost requirement, **not** inferred from DDH. For
example with ordinary modular-residue group arithmetic on
poly(n)-bit strings, powers of stored elements by powers of
two can be precomputed in their own row or column. Known
powers and products of poly(n) terms then use a balanced
tree of modular multiplications of depth O(log^2 n) as in
[the tag note](binary-route/group-tags.md). To apply this to
Q89 itself, evaluate the linear outer formula on group labels:
a matrix step uses poly(n) products with public bit selectors
or signs, the left bit is computed on the public inner
ciphertexts, and the final product is similar. At height
O((n/log^6(n+2)+1) log^2 n) this still uses o(n) depth
including the known inner operations. Fixed layouts include
all choices of directions and signs. No group representation
or primitive comparison is being validated by this example.

Pick signs c_i in {-1,1} for i in e. A sufficient arithmetic
property of a set of equations is

    sum_{i in e} c_i w_i(j+u_ei) = w'_e(j) mod p,
    with a lift |w'_e(j)|<=B                                 (95.6)

for all j, for explicit B=2^o(n), and p>4(B+d+2). Individual
w_i may be much larger. Form the product of the shifted Y's
with those signs. For q0=sum_i c_i f_i(j+u_ei) write
q0=2l+v, v in {0,1}. Then |l|<=d, and 2 Delta=-1 modulo p,
so the product is

    [ Delta v + w'_e(j)-l ].

Use the Boolean predicate that it equals **one of** the public
labels [Delta+t] for -B-d<=t<=B+d. The lists around zero and
Delta are disjoint by the displayed size condition; hence this
is (95.2). The balanced OR and all fixed label comparisons cost
o(n) additional depth. This uses a public predicate of the
constructed records only, not a procedure on arbitrary hidden
values. In particular (95.6) is a sufficient condition in the
proof, not a quantity computed or tested by the compiler.

Even more generally, use any publicly evaluated list of
2^o(n) group strings at each equation and address, with the
Section 3 costs, accepting membership exactly on parity one.
The specification of each proposal has to be enumerable by
the compiler within poly(N), or computed from P,f within that
budget. For the fixed-list rule above simply try all <=d
positions, shifts and signs. The acceptance test during
generation uses the known table f and the returned bits
alone. Only successful equations are admitted. It suffices to
verify the common-column equation once, since translation
derives every orientation of (95.3).

**Whole comparison.** On true inputs, assume the price bound
of Section 3 with r<=I^(1-rho) holds with probability at least
N^(-A) for a fixed A. This is a property to prove of a construction,
not a new assumption about hiding. The complete procedure,
including blank on failing the price or full-product verification,
is a bounded map from (P,f) and independent coins. Thus the
one-trial comparison on equal tables costs at most the original
record gap, with both circuit descriptions, full verification
and all auxiliary work at the enlarged nonuniform size. Use
ceil(n^2 N^A) independent trials and the first checked result.
Pay their count times that gap plus 2 exp(-n^2) for the actual
direct-formula fallback on exhaustion. No pairing or additional
security implication is used. Use a fixed padded shape, finite
convention and the fresh-call telescope as in [Q94 Section 2](
phase-contrasts.md). This is only the intermediate scalar
handoff. The other array and same-wire obligations are separate.

**Missing step.** Q89's bound on the magnitude of an individual
lift is far too large to imply (95.6). A small number of private
components in an expression for w also does not give the needed
short equations. Nothing here proves that the unchanged Q89
publication admits a useful family of them. The next note
constructs such families for a particular structure without
requiring the compiler to know that structure.
