# One terminal product, one global frame, one challenged group

21 December 2026 on 146675c with direct drafts.
[Checkpoint](terminal-frame-checkpoint.md), [Q238](../shared-dictionary-cycle.md),
[bilinear recursion](../constructive-resume/bilinear-bottom.md),
[signed proof](../constructive-resume/report.md),
[last-cycle sizes, second option](../constructive-resume/absorbed-bottom.md),
[Q228 price](../selector-keys.md). **Keep with the conventions
below.** Unconditional finite-dimensional changes of law and
counts; conditional transfer using the old ordinary inputs as
black boxes. The one-group issuer is still required. No test
or assessment of any premise. Rightmost factor acts first.

The [B contract](../plan.md) remains every fixed polynomial
source bound on positive n-wire NOT/CNOT/Toffoli words (distinct
wires, unordered controls), N=2^n, bounded poly(N) generation,
exact same-wire permutation on every tape, one length
Theta(N^(1-eps)), constant eps>0. Compare all literal words for
any equivalent inputs even at unequal lengths, given both
spellings, nonuniform poly(N) tests and poly(N) fresh calls,
negligibly in N. The constant comparison below is only a leaf
requirement for the existing signed recursion.

## 1. Required small call

For n/4<=h<=n-3 use b=ceil(h/2), I=2^floor(h/2),
M=E L=2^(b+o(n)) as in the bilinear recursion (E is the frame
count), W=2^floor(b/64), T=2^floor(b/65536), l=T^2,
r=T^3 physical rows per subbank and T groups per subbank.
Put

    k_b=2^(2 floor(b/8)),   delta=1/sqrt(k_b),
    u=M/W,   d=width of inherited affine dictionary,
    a=2u+d+2k_b,             C=2^100.

Here d is the width **at height one**. For the padded Q238
choice d=u-2k_b this makes a=3u (three times Q238's a).
One may instead omit the upper padding and use d<=2^(b/4+o(n))
as below. The unification is for the concatenated width, not
an embedding of three unrestricted M by u matrices into u
columns.
Letters naming dimensions refer to this note only. All sums and
entrywise products below are binary.

Draw an iid fair M by a matrix J. Independently for each of the
l slots draw **three independent uniform a-vectors** x,y,z and
two independent M-columns e-,e+ with iid rate-delta entries,
independent also of J. The requested table is

    Z = (J x) .* (J y) + J z + e- + e+.                        (F1)

The printer gets J, all requested tables and the supplied
triples. In Delete zero the triple in the designated slot;
it can know the slot, but Real cannot. No error tape is
necessary to the small call. Give the comparison test J,
all triples, all requested tables, **both** error tapes per
slot, the designation and every bit of the publication.
Use bounded algorithms on arbitrary inputs. It suffices to
have absolute Boolean gap and probability of >M/T errors in
the designated Real row each <=1/(64 C), with Q228's fixed
price: poly(n) M/T global options and poly(n) T group
options, after all copies. A fixed-slot guarantee suffices;
for a uniform-designation guarantee shuffle the whole
packets by an independent cyclic shift within a group.
The positions in the rendering and in the test are restored
using that shift. No comparison at fixed J is stipulated.

Use independent small-call coins per group, given the normalized
data. Shared independent layout coins can be handled in the
test if supplied. No assertion here covers reusing private
issuer state across groups without including its joint outputs.

## 2. Forward installation on a whole vertex

Write the input to one terminal vertex as

    D=[ A | B | L0 | G- | G+ ],        widths u,u,d,k_b,k_b,
    Z=(A p) .* (B q) + L0 s + G- t- + G+ t+ + e- + e+.       (F2)

All five dictionaries together are iid fair, once for the I
rows of the vertex. All five coefficient arrays and the error
tapes are independent across rows with the uniform or noise
laws above. The stopped-branch justification for this marginal,
including the meaning of the incident edges, is below.

At this vertex sample **one** uniform invertible a by a matrix
O, independent of all inputs. Reuse it across all I rows,
not across vertices. Embed p,q,(s,t-,t+) into the respective
disjoint summands of dimensions u,u,d+2k_b, using zeros
elsewhere. Name the embeddings P,Q,R. Use

    J=D O^(-1),               (x,y,z)=(O P,O Q,O R).          (F3)

This is a forward relabeling, and (F1) equals (F2) on every
tape. It never uses the dimension of the span of all I rows.
For a missing packet form J from the dictionaries, carry out
(F3) on the other packets only and give the supplied arbitrary
table and zero triple to the missing call. In particular
neither original edge coefficient nor either noise column at
that slot is needed. The algorithm does not condition O on
any of the available or unavailable records.

Generate O by n^2 independent fair square trials with the first
invertible used, identity on exhaustion. The error vs uniform
GL is <=g=(3/4)^(n^2) since success probability is
prod_(i=1)^a (1-2^(-i))>=1/4 (separate the first factor and
use the sum bound on the rest). The cap applies even on
arbitrary input. No O is needed in the reader once J and
the publications are generated.

## 3. Exact conditional completion in the proof

Fix the designated group, after any common shuffle. In that
group let V be the a by 3l matrix of the three embedded
arrays in fixed order. Here is a sufficient good event:
each original coefficient block **separately** has column
rank l, ignoring zero-width blocks. Use this version if all
nonempty widths exceed l by Omega(n^2). Alternatively require
just rank l on each of p,q,(s,t-,t+) stacked as three
arrays, using the last one vertically. The latter is enough
even at d=0 or d<l. In either version V has rank 3l by
disjoint support. A binary b0 by l iid matrix fails with
probability <2^(l-b0) by the union bound on nonzero column
combinations. Thus the latter version costs at most

    dV=2*2^(l-u)+2^(l-d-2k_b).

For the former use sum over nonempty widths b0 of 2^(l-b0)
instead. The unconditioned arrays in either calculation are
uniform, **not** preselected original masks.

Temporarily use ideal uniform O and condition on the chosen
good event. At fixed V, C0=O V is uniform over all full-rank
a by 3l frames, with distribution independent of V: the
number of completions of any prescribed frame image is
constant. Also J is iid fair independent of (O,V,C0),
since D is iid fair independently and multiplying on the
right is a bijection. The noises are untouched. The iid
triple experiment in Section 1 has a deficient C0 with
probability <dC=2^(3l-a). This loss is for **one group**.

Here is the bounded postprocessor on a Section 1 comparison.
It receives all true triples including the deleted input,
but never needs the publication coins.

1. If C0 is deficient return a fixed test outcome. Otherwise
   generate the original group coefficient arrays with the
   selected rank conditioning. For each of the three (or
   five) blocks take the first full-rank draw in n^2 fair
   trials, fixed outcome on exhaustion. A rectangular frame
   succeeds with probability at least 1/4, so charge <=5g
   in either version.
2. Extend V and C0 by deterministic ordered columns to square
   invertible matrices B_V,B_C. With f=3l use

       O=B_C [ I_f   U ] B_V^(-1),       D=J O,               (F4)
             [  0    Z0]

   where U is fair f by (a-f) and Z0 independently uniform
   invertible of order a-f (empty convention at zero). Use
   the same cap, costing <=g. Every invertible sending V to
   C0 occurs exactly once by the block form in these bases.
   The probability of V before this draw does not depend on
   C0, by the constant-fiber count. These operations produce
   a fresh comparison context from known proof tapes.
3. Use the actual two supplied noises in their indicated
   order. Split D into the five original matrices. Generate
   every other group with fresh independent **original**
   coefficients and noises. Use this one D and this very O
   in their forward processing; supply the challenged
   publication in the designated group. Use the current
   comparison side for any auxiliary actions. On genuine
   data verification, common correction lists, the outside
   shuffle and a common dummy convention all use only the
   returned fields and the tape now available.
4. For the leaf comparison one can provide the full I-row
   original input, including both incident matrices and
   every incident tape. At the stopped term the parent
   completes the sharing polynomials from the given vertex
   inputs (Section 5) and copies each incident edge to the
   other endpoint, not independently. It can do so without
   conditioning on a vertex publication. One may equivalently
   compose that completion with this postprocessor. The
   independent GL draw belongs to the vertex, not the edge.

For example a conservative additive charge for the two-sided
Boolean comparison, before verification fallback, is

    2 (dV + dC + 7g)

on top of the Section 1 gap: one actual capped O, the
conditioning costs, and six capped completion draws per side.
For honest overflow only one side is needed. All dimensions
and all work, even dense matrix arithmetic, are poly(N).
This argument gives no independence of all the transformed
triples. In particular it would be incorrect to supply iid
triples for the other groups after observing C0. There is
also **no** division by the probability of drawing an
externally prescribed O or J. The comparison test simply
generates the conditional context by (F4).

## 4. How the one-product input arises

Use the second frame option of last-cycle absorption, with
frame dimension k_fr=2^(2 floor(b/20)) and frame count E.
Each of the at most 14n tile residuals from the frame is one
product with length-u coefficients per side: use as initial
dictionaries the incidence matrices for (t,x) and (t,y).
The one-hot or padded tile vectors are the arguments.
The frame's dense component is affine using E k_fr^2 columns.
Use the original complete-graph top on these arguments with
its input dictionaries fixed, so the top degree remains two
in the arguments. Let K0=2^(2 t0+1)-1 with
t0=ceil(log2(log2(n+4))). Each complete-graph edge contributes
a global k_fr-column dictionary, a per-row coefficient and
an error capped at n positions **per tile**, represented
by n further products. This gives

    qtop=(14+K0-1)n,       dtop=E k_fr^2+(K0-1)k_fr.

These are the initial counts **before** the new cycles;
keep the old ordinary input at the top. In Q238 pad dtop
to u-2m0 k_b. There is room since log2(dtop)<=b/5+o(n),
2m0 k_b=2^(b/4+o(n)), and u=2^(63b/64+o(n)).

Now use m0=ceil(log2(12n)) levels, each a **single cycle**
of P0=64*31=1984 vertices. A parent has a list of q
products of two dictionary evaluations of width u, plus
one affine evaluation of current width d. The coefficients
are per row, matrices shared across all rows of this call.
Split the ordered products among 64 groups of 31 vertices,
padding each to ceil(q/64) with zero arguments. Route the
affine term to **one** group and use zero constants in
the remaining groups of the same width. Copying that term
64 times would cancel it. A constant bit, if needed, is
one extra linear coordinate. The zero target of the dummy
parent uses zero coefficients, retaining the shared
dictionaries for its companions.

Within each group take a fresh linear polynomial on five
binary variables **for every dictionary bit globally** and
**for every coefficient bit per row**, with the specified
constant and five independent fair bits. Use all 31
nonzero points. This includes padding, affine entries,
the original selectors, and equal or repeated bits. Do
not reuse a nonconstant part, even in two occurrences
of one parent dictionary. A dictionary evaluation now has
degree <=2 and a product degree <=4. Every monomial of
degree <5 has zero sum on the full five-cube, so the
punctured sum gives exactly the constant value. Summing
the 64 groups and canceling every edge twice gives the
parent row on every tape.

Number ring heights i up from the leaf, 1<=i<=m0. At i>1
each incident edge appends its own affine block of width
k_b and c_i tile products, where

    c_i=n for i>floor(m0/2),    c_i=16 for 2<=i<=floor(m0/2).

Use fresh independent upper edge matrices and per-row
ordinary tapes, with the **same capped** response and
factorization at both ends. The child widths are

    q' = ceil(q/64)+2 c_i,       d'=d+2k_b.

At entry to the lower levels q=O(n log^2 n). After
s=floor(m0/2)-1 lower appends, the upper bound is
64^(-s) O(n log^2 n)+33*64/63 <34 eventually, so the
integer q is <=33. The last split gets one product slot
per vertex including freshly shared padding. At i=1 add
the two incident linear responses and their noise **as
values**, not new products. Then (F2) has
d=dtop+2(m0-1)k_b with the padded or unpadded starting
width as appropriate. Its matrices and all the coefficient
blocks really are iid fair at one vertex: evaluation at
a nonzero point is fair even at any fixed parent, and
the bottom edges are independent. Independence of each
row's coefficient samples does not mean resampling the
matrices for that row.

## 5. Stopped terms and cap costs

For two distinct points in one group, their two nonzero
binary vectors are linearly independent. For different
groups the sharings are independent. Hence at two
nonadjacent vertices the full input batches are independent
at a fixed parent, including the two disjoint incident
edge sets. To complete one or two batches use the given
evaluations minus the specified constant, choose the
three or four free slope coordinates uniformly and solve
for the pivots of each sharing polynomial. Do this once
per dictionary entry and separately per coefficient bit
per row. For different groups use one point in each.
Copy incident edges including aliases to their two ends
and draw untouched edges independently. At two adjacent
vertices only their common edge is shared. In a completed
branch the target coefficient evaluations at up to two
exposed vertices are independent of their parent values
even given all dictionary shares and companion rows.
The dummy uses exactly the same parent dictionary. This
last convention is essential when matrices are global.

Consequently the two-hole expansion of the signed proof
Section 5 still uses the **whole cycle**, not 64 separate
cycles. Removing no vertex, one vertex or two adjacent
vertices leaves a connected graph. At both ends of a
surviving tree edge the actual simulator receives that
row only via its table, as checked for (F3). Use the
ordinary input only to switch this single edge response
consistently at both ends, generating its shared matrix
and all companion uses in the reduction. No conditioning
from (F4) is imposed during such a switch. Uniform tree
strings then have the one prescribed XOR as before.
This argument depends on the signed proof's product lemma
and positive arbitrary-table leaf convention, not a
pointwise comparison at specified sampled dictionaries.

The extra loss for a cap c on one M-response is bounded
in TV by

    z(c)=(M/W^2) (3 W^2 delta/(c+1))^(c+1).

This counts subsets of c+1 hits and then tiles. Since
W^2 delta<=2^(-3b/32+O(1)), z(n)=2^(-Omega(n^2)) and
z(16)<=2^((-20/32)b+o(n)). The latter is polynomially
small in N, **not** negligible in N. Pay at most 2 z(c)
extra on bounded signed tests, on the one switched edge
row, not all I rows. Other rows on the supplied ordinary
matrix can be drawn directly with their caps. The old
frame caps at k_fr have their own negligible bound.

Here is an explicit check that one can retain C=2^100
instead of substituting 1984 into an exponential slack.
Write A_j for signed list lengths, L_j for arbitrary-table
test bounds, b_j for genuine signed differences as in
the signed proof. Let h_j=2^(-2^j)/(2C), with b0<=h_0
from Sections 1-3 and verification (Boolean to bounded
cost at most two). Use its dyadic slack
h_(j+1)/(8C)<=sigma_j<=h_(j+1)/(4C). As long as b_j<=h_j,

    L_(j+1)<=L_j(1+b_j)+sigma_j,    L_0=1
    implies L_(j+1)<=exp(sum_(t<=j) (h_t+sigma_t))<=exp(1/C).

At a stop, besides the two selected differences, retain
the at most one earlier extra difference as **one** factor
of bound <=1+L_j. All other factors are honest or simulated.
Thus (1+L_j) max(1,L_j)^P0 < 4, not 3^P0, suffices on
the product term, with the signed product lemma at slack
sigma_j. At the first step use the original factor 2
by expansion of the extra difference and the two-batch
completion, since the shifted simulator there is positive.
There are <=4P0(1+2P0) stops, and <=4(1+2P0) completed
terms with <=P0 ordinary switches each. Therefore

    b_(j+1)<= C [ b_j^2 + sigma_j + (1+A_j)^P0 eta_(j+1) ]

still has ample numerical slack, with eta_i the bounded
ordinary charge plus the appropriate cap cost. The product
lemma enlargement can depend on the fixed P0. Since
A_j<=3^(2^j-1), at the 16 caps the multiplier is at most
2^O(sqrt(n)), while the required h_(j+1) is 2^(-O(sqrt(n)))
up to constants. Thus z(16) fits h_(j+1)/(4C) after this
multiplier eventually. Higher caps and the uncapped
terminal response use only negligible losses against
polynomial multipliers. This closes the induction by
C h_j^2=h_(j+1)/2. There are P0^m0=poly(n) actual leaves
per top vertex. Test enlargement remains polynomial in N
since sum_j 2^j=O(n) with a fixed constant in each step.

## 6. Final noises, total behavior and price

Use **uncapped** iid noises in the terminal comparison.
They are not passed up as bilinear factors. In particular
no rank convolution or conditioned ordinary input is needed.
For the literal all-tape algorithm I recommend the new Q238
convention. At the final edge only, set the entire error to
zero if its weight exceeds M/(8T), at both aliases. A subset
bound at the integer threshold gives probability at most

    z1=(8 exp(1) T delta)^(M/(8T))

per row eventually, since M/(8T) is integral. Pass between
the iid law and the capped leaf with cost <=2I z1 on
each side using the complete raw tapes. For a tree switch
pay only 2 z1 on bounded tests for the one row. The threshold
can also be implemented by fixed weight counting and uses no
new comparison input. The clear branch needs M/(4T) address
list positions for both incident errors together. This gives
an exact leaf on every tape with no external abort.

Two other valid conventions, **not** needed in Q238, are:

* Keep uncapped terminal tapes and use the existing final
  exhaustive scalar verification and exact fallback. Give
  the clear terminal routine a fixed default on excess raw
  noise weight, so even these transcripts are bounded.
  Any actual failure of exactness at this stage is handled
  by the final verification; include its probability in the
  fallback accounting.
* If exact leaf reads on **every** tape are desired before
  the scalar check, cap the actual final errors once per
  edge at n per tile as well, at both aliases. Couple the
  averaged leaf law (including raw tapes) to iid with loss
  <=2I z(n) per side. In the stopped proof generate the
  actual capped laws from the raw tapes; for ordinary
  switches undo the target cap by the same TV bound on
  one row. There is no 16 cap at this interface.

For the raw uncapped option one may check the n-per-tile envelope
for the clear list, with total exceptional probability at
most P0^m0 K0 I z(n) at the terminal edges. No common
external flag for the target is needed in Delete: make
the same bounded dummy convention on overflow of the
proposed **read vs supplied table**, at that slot. In
the genuine comparison moving the Real overflow to this
dummy costs at most the honest designated overflow. Other
row clear data are available. When using the clear read,
two incident noise lists cost O(n M/W^2) alternatives and
the three linear evaluations use O(a) global alternatives.
The external equal-table comparisons (F1) use the supplied
two noises, not a promise of a representation on arbitrary
off-law answers.

J has M a bits and is shared across I; each named column
is a single global addressed control. Replacing D by J
does not charge a^2 at evaluation: (F3) and (F4) are
private matrix arithmetic. The first-kind clear and
correction cost poly(n)(a+n M/W^2+M/T) fits poly(n) M/T.
Even the sum of input matrix widths over the polynomially
many nodes can be charged with polynomial factors. Use
only the l-row group schedule of Section 1 for the new
printer, T groups per subbank. This gives Q228's scalar
size 2^(h-floor(b/65536)+o(n)) including the polynomial
tree copies, retaining the older upper handoff conditionally.
There is **no** price here for an arbitrary quadratic lift
of an a-vector: a^2 does not fit this layout.

**First obligation.** Supply the actual positive short
printer for (F1), with a comparison on all its fields and
the stated utility. Neither (F4) nor the ring proves that
comparison. The higher array, frame and outer dependencies
are not independently certified here. The old Q237 noisy
linear task and this quadratic terminal task are alternatives.
