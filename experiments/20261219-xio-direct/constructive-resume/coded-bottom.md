# A coded bottom layer with affine edges

Role 2, 21 December 2026 on 146675c with shared drafts.
[Contract](../plan.md), [checkpoint](coded-checkpoint.md),
[two holes](report.md), [four streams](four-stream.md).
Author proof. **New conditional transfer and concrete issuer below;
unrestricted B remains open.** No new security premise.

Yes, the individual slots can have code identities, even
deterministic ones. The independent units in the product estimate
must be the **two challenged batches**, not all coordinates inside
each. There is a second freedom: the lowest incident edge streams
never have to be interpolated as parent functions. Use ordinary
binary decision LPN directly there. The result below removes
both nonlinear pad evaluations from every bottom equation. The
remaining product can have different, correlated operands in
different shards of the same row. The visible parts may depend
on **all** the row and shard names. No product of signed lists
over shards occurs.

The important caveat is what it means to remove a target. One
must remove its entire private packet, not just one coordinate
recoverable from the other coordinates of its codeword. Also,
it is not valid to multiply estimates averaged over one common
random edge matrix at two vertices. The construction uses fresh
matrices on different edges and handles the aliases.

## 1. Parameters and comparison

As in the December B contract take any fixed polynomial source
bound s(n), N=2^n, positive NOT/CNOT/Toffoli on n wires, distinct
gate wires, unordered controls, rightmost acts first. Exact on
every bounded fair tape, same n wires, time poly(N,s(n)), no
external setup, public length Theta(N^(1-eps)). Give all public
data and poly(N) fresh whole words with both equivalent spellings
including unequal lengths to nonuniform poly(N) tests. Require
uniformly negligible gap in N, not uniformity on a fiber.

At scalar width n/4<=h<=n-3 use

    a=floor(h/2), b=h-a, I=2^a, J=2^b, w=2^floor(b/2),
    L=least power of two >=J n^2, E=2^o(n) the frame power of two,
    M=EL, u=Ew.

G is the four-stream note's direct product of E local ordinary
generators on w bits apiece, each truncated to L. Write t>=1 for
the resulting fixed locality and d=2 max(1,t). Let

    A(x,y)=G(x) G(y),  B=2^(2d+1)-1, P=5B, C=2^(10P+30),
    v=floor(b/(4096(d+1))), T=2^v, r=T^3, k_e=T^10.

Use large n throughout. All matrix arithmetic is over F2.
The edge comparison eps_e is exactly the ordinary iid binary
decision input of [omission Section 1](omission.md) at dimension
k_e with M samples, independent fair matrix and secret, noise
rate delta_e=1/sqrt(k_e)=T^(-5). No assumption is made for
the *combined* vertex noise or a response given its secret.
M,N are polynomial in k_e, all actual quantitative terms are
at enlarged nonuniform polynomial sizes. In Section 6 the same
ordinary family may be used separately at dimension k_p. The
upper argument still uses the separate ordinary generator of
[four streams](four-stream.md). These are black-box uses only.

## 2. A particular correlated leaf

Split [M] into T consecutive equal shards, shard index j.
Take iid public row labels c_i in F2^v and use the
label c_(i,0)=1 and
c_(i,l) the l-th bit for 1<=l<=v. The following is one
explicit layout; repeated labels and fixed zeros are fine.

Take independent u-bit uniform vectors N^x_(j,l),N^y_(j,l)
for all j and 0<=l<=v, common to the batch. These offsets
can be public. For each actual row i take independent uniform
base keys X_i,Y_i of u bits, not public. Define

    x_ij = X_i + sum_l c_(i,l) N^x_(j,l),
    y_ij = Y_i + sum_l c_(i,l) N^y_(j,l),
    F_i(m) = A(x_ij,y_ij)_m,    j=shard(m).                     (1)

These are *not* rT independent pairs. E.g. if two labels
agree, the XOR over their rectangle with any two shard
indices vanishes in each argument. For arbitrary labels,
a binary relation among the augmented labels makes that
combination of x_ij independent of j. Another allowed
choice is T private pairs per row, one per shard, or
intermediate codes as in Section 4. In all cases a
logical row asks only for the indicated shard of each
evaluation. Do not separately output the unused evaluations
as new answers at the upper interface.

Take two independently uniform M by k_e matrices D_-,D_+.
Independently for each logical row take uniform k_e-bit
vectors b_i^-,b_i^+ and independent length-M rate-delta_e
error vectors e_i^-,e_i^+. Set

    D=[D_- | D_+], b_i=(b_i^-,b_i^+), e_i=e_i^- + e_i^+,
    V_i = F_i + D b_i + e_i.                                    (2)

Before the edge cap in Section 6, the *vertex* law is just one affine term with independent
rate 2 delta_e (1-delta_e) noise. One may feed a routine
the combined b_i,e_i only. Polynomially many fair bits
suffice by the displayed two-draw implementation.

D can be available in the issuer and in its comparison.
It is an arbitrary M by 2k_e matrix, **not automatically
free in the reader**. Section 6 deals with its cost.
Both endpoint matrices may be retained by the test. They
will be aliases across adjacent vertices.

Use the Section 2 comparison of [two holes](report.md) on
this distribution: Real has all private packets, Sim at t*
has the other packets, common fields and the entire single
answer V_(t*) but **none** of X,Y,b^-,b^+,e^-,e^+ there.
The test gets all of them. One may give the two split edge
tapes rather than just the combined variables to the test:
this is automatic for a comparison already including the
combined variables if both algorithms use only those at
that slot. Indeed conditional on e, on a one bit the two
possible splits are equiprobable; on zero the probability
of 11 is delta_e^2 / (delta_e^2+(1-delta_e)^2). Different
bits are conditionally independent. Rounding these
probabilities down on a 2^(-n^2) grid costs at most
poly(N) 2^(-n^2) in total. Alternatively just use the
split-tape experiment and no rounding throughout.

As before it suffices to attain Boolean gap and probability
of >floor(M^(7/8)) wrong bits at the target each <=1/(16C)
for this leaf, with room for negligible terms, and the
actual option bounds below. Require total bounded Sim on
arbitrary supplied tables. These are construction goals,
not postulated comparisons. If a target is uniform, assign
the public labels to **physical** rows after a uniformly
random cyclic permutation, consistently throughout this
bottom call. Undo the permutation in the read. The base
packet law is exchangeable before applying the fixed
physical labels. The labels themselves are shared as in Section 3.

## 3. The single modified upward step

Only the H_5 to leaf call changes. For each row and each
of its five intervals, let x,y be the two assigned parent
arguments: the product pair for the first interval, and
two copies of the corresponding pad input for the other
four. Choose independent degree <=2 multilinear polynomials
in 2d+1 binary variables with vector constants x,y and fresh
uniform nonconstant coefficients. Call their values X_i(z),
Y_i(z) at the nonzero point z of the interval. Independently
use degree <=1 polynomials with **zero** constant for every
shared offset vector of (1), and independent linear forms
with zero constant for every bit of every c_i (not the
fixed leading 1). At point z use their evaluations as
the N fields and public labels. Thus the product c N
has degree <=2 and vanishes at zero. The shard map is
fixed throughout an interval.

For each z and m, the two arguments in (1) are degree
<=2 in z and have their assigned constants at zero.
Hence the product reading has degree <=2d<2d+1 in z.
The XOR of the nonzero values gives the assigned
constant-output bit exactly. This is a separate polynomial
identity at each m, no matter how many times the same
source index occurs elsewhere. In particular at zero
there is neither a row nuisance nor a shard index left
in the arguments. The pad intervals give G(x) because
G(x)^2=G(x).

On each of the P cycle edges sample an independent matrix
D_edge and independently for every row a vector b and
noise e as above. Put the **same** D_edge,b,e at the two
ends of the edge, with minus for one incoming and plus for
one outgoing port. Every edge response cancels in the
total XOR. Even neighboring matrix entries shared across
all rows are part of the honest joint distribution, not
fixed external parameters. The resulting P calls (2)
read H_5. Nothing about (2)'s degree in b or e is used.

**Fixed-target convention.** The public labels are iid
across logical rows at a fixed vertex and are included in
the packets when applying the private leaf wrapper. Use
an independent uniform cyclic shift at each vertex to
permute the entire row packets **including their labels**,
and invert the order of the readings after publication.
The offset matrices stay put. Thus a fixed logical target
has uniform physical position independent of the ordered
physical data. The shifts at two comparison vertices are
independent. The same argument would not automatically
square a gap averaged over a single shared label ordering.

### Stopped and completed terms

For fixed parents, each pair of nonadjacent vertices has
independent latent batches with exactly the distribution
in Section 2. At two distinct nonzero points in one
interval, the two evaluation functionals on the linear
coefficients are independent over F2. This applies to
**each** underlying offset coefficient and label, as well
as to the independent base polynomials even at equal
parent constants. Across intervals all polynomial tapes
are independent. Nonadjacent vertices have disjoint edges.
Conditional completion, including public labels, is exact:
sample free coefficients and solve for one or two pivot
linear coefficients of every latent polynomial; attach
the two incident tapes at their other endpoints and
sample all unused edges independently. Do not separately
condition on the derived x_ij,y_ij.

Use the signed kernel of [two holes Section 5](report.md)
unchanged. Dummy arguments at vertices i=0 and l=2 use
the actual correlated sharing of the dummy parent, and
the extra XOR is the single parent answer difference.
For a first stop at two nonadjacent differences, feed
the product estimate two **independent full batches**,
including their input variables, public offsets and
edges. Complete the other variables as above and run
the remaining factors inside the joint test. There can
be at most one extra signed difference to expand. The
arbitrary-answer bound at this first step uses the same
one-vertex completion beside a positive shifted simulator.
No conditioning on any other publication occurs.

In completed terms (empty exposure, a singleton, or an
adjacent pair), fix the label and offset polynomial tapes
and all companion data. These are independent of the
target parent. The target base evaluations at the exposed
vertices are independent of that parent, jointly including
the aliases on incident edges. At all remaining vertices
the target is used only via its **single** V argument.
The cycle with the exposed vertices deleted is connected.
On a spanning tree replace each unexposed target edge
D_edge b + e by a uniform M-bit string, used at both ends.
This costs one ordinary eps_e per edge per expanded term:
take D_edge from the challenge, generate the other rows
using independent coins with that same matrix, and supply
the challenged response only in the two simulated target
tables. Neither endpoint simulator needs its target
packet. This conditional computation may fix everything
independent of D_edge, but it does **not** condition the
ordinary claim on D_edge itself. Equivalently, resample
the entire companion data on the challenged matrix inside
the reduction. No vertex outside the two endpoints uses
that edge's private values.

The tree incidence map is a bijection from edge strings
to surviving strings subject to their total XOR, at
fixed other values. That XOR is the parent answer plus
the exposed V's, on both sides, by the zero-offset
calculation; the dummy correction is included. This
proves exactly the completed-term identity needed in
the three-term cancellation. Extra formula values in
other shards never appear in that identity. Equality is
of joint issued laws after the ordinary switches, not
of the individual factors conditional on emitted coins.

In particular for normalized leaf gap b0<=1/(4C) the
first new pointwise bound is at most

    C [ b0^2 + sigma_0 + 2^P eps_e ],

and the arbitrary-table bound is <=1+b0+sigma_0, with
dyadic slack as in (1)-(2) there. The honest and signed
calls have exactly the old arities **from H_5 up**.
The rest of the recurrence, N^(-12) pointwise scale,
N^40 signed list bound, seven-product complete graph
and final row telescope are the existing four-stream
proof, not a simultaneous switch of the two combined
noise distributions. Every higher edge still has the
original independent G argument, not a bottom LPN key.

## 4. More general private code

Equation (1) is deliberately simple. For a systematic
private splitting variant let each input role of a row
have w0 independent u-bit blocks, 1<=w0<=T, and choose
for each shard a fixed binary row b_j of odd weight on
those blocks. At the interval choose independent degree
<=2 sharings of the **same parent constant** for each
block. In (1) replace X_i by b_j applied to the vector
of those private blocks, likewise for Y_i, still adding
the indicated public offsets. The coefficient rows b_j
need not be independent. Unit rows give independent
product keys in different shards at w0=T; w0=1 gives
the repeated base. Repeated parent constants do not
make any nonzero-point inputs equal. The stopped estimate
is again on the independent underlying packets. At zero
the coefficient sum is one and the desired operand is
recovered. A simulator at row i still gets **no** private
block of that row. The total comparison gives all
underlying blocks to the test. The price for an arbitrary
dense b_j would also have to count its evaluation. Fixed
unit rows suffice for the split variant below.

There is a useful exact sharing identity even when w0=1:
fix an address m, replace the public v-bit label by a
formal variable z, and denote the resulting product by
F_(i,m)(z) for the corresponding shard. At each vertex
it is a Boolean polynomial of degree <=d. Coefficients
of degree d depend only on public offsets: to obtain d
distinct label variables from at most d factors all
factors must supply a variable, leaving no private base
constant. If using the *same* private perturbation of
each X_i,Y_i at every label, the difference has label
degree <=d-1. Thus the XOR of all perturbed-minus-actual
answers on any d-dimensional affine cube of labels is
zero. This is a genuine identity, but the executed
address uses one label. Exposing unmasked answers at all
other labels is not part of this proof. The separate
coefficient-table variant in the checkpoint can instead
be realized as in Section 7.

### Optional: a thin private operand at each point

In any fixed interval choose fixed binary linear forms
l_q(z), one per input index q. At q use

    (1+l_q(z)) X_i(z)[q] + public_offset_i(z)[q]

with the base polynomial now of degree **one** and
offsets as before. Use the same rule for the second
argument with its own forms. At zero the factor is one,
and at every point the degree in z is still <=2.
The two-point interpolation calculation on the underlying
linear variables and the completed argument are unchanged.
At each nonzero point approximately half the private
input positions can be deleted in advance by taking the
linear forms cyclically through all binary coefficient
vectors of length 2d+1. The deviation in count from u/2
is at most 2^(2d+1). The suppressed positions are actually
public, not private coordinates presumed known by Sim.
The bottom bound must hold for the resulting point layouts
separately. For arbitrary fixed lambda>=1 one may use
products of lambda such gates, cycling over tuples, with
interval dimension (lambda+1)d+1, B,P,C increased
accordingly throughout. The retained fraction is then
2^(-lambda) up to the last incomplete tuple cycle.
This is a fixed-factor reduction, not a power saving.

## 5. Paying for the edge once across all rows

If b_i was given to the reader, the entire linear term
D b_i costs at most 2k_e batch options and O(k_e) row
choices by the five-state parity operation, not a new
table for each row. This is strictly a price observation,
**not** permission to reveal a selected seed. The two
matrices together take 2 M k_e bits per bank, so this
direct option in fact costs too much for r=T^3. Merely
reducing k_e to T^2 would fit the batch table bill but
change the noise rate to 1/T, outside both the joint
clean estimate and the cap proof in Section 6.

The following adjustment solves the price conflict for
**dense ordinary** matrices, without a structured-matrix
premise. Use one global independent D_edge
per bottom edge across all I/r batches of a scalar call.
This would require care in the upward pointwise proof,
which conditions on outside publications. Instead use the
fact that the leaf test is joint with the matrix: it is
possible to share the matrix across batches by treating
the entire scalar collection as **one enlarged batch**
in Section 3. Details follow.

### Enlarge the probabilistic batch, not the physical subbanks

For every call use a single recursion over **all I rows**,
not I/r separate recursions. Within a bottom call put the
rows in fixed consecutive groups of r. Draw the common
D_-,D_+ just once; draw offset polynomials and the other
base variables independently across subbanks and rows as
specified above. All calls to the candidate small issuer
are independent conditional on the matrices and private
input packets. Include the two matrices as global
data of *this* leaf invocation. They are sampled during
issuance; they are not public parameters reused in the
next publication. Upper nodes never pass them down as
external inputs.

For each fixed target row the enlarged bottom Delta
has the very same averaged bound as the r-row Delta
including D. Given a small-batch challenge, insert it
into the indicated group. Using D from it, sample every
other bottom packet including the label and offset data,
and execute the other honest calls with independent coins.
The outside calls depend on the target group only via
D. For the conditional simulator on arbitrary target
answers and all **fixed** companion packets, do the
same with those companions fixed. Thus it is a positive
kernel at height zero. No conditional test bound for
each value of D has been used.

Two nonadjacent enlarged child batches are independent
even in their D fields. The completion in Section 3
attaches an edge matrix to its other endpoint once for
the entire enlarged group, not once per small subbank.
Every stopped-branch product comparison therefore still
has independent challenges. At a completed term, when
one target edge is switched, its other I-1 uses can be
regenerated exactly given the matrix. At higher heights
every new set of bottom matrices is sampled internally,
not kept fixed when invoking a pointwise kernel bound.
The accumulator and final I-row telescope use one
enlarged kernel with all other rows as companions. The
test-size argument only changes the common polynomial
bound A(N) of report Section 5. All list lengths are
per enlarged call, never raised to the number of groups.

For packing, a matrix bit column on an edge is now
available for all I rows in one call, at cost poly(n)(I+J)
per use after fixing the frame offset. Call it a global
option **local to that leaf position in the scalar word**.
This is slightly different terminology than the old
deterministic global table: it is allowed because the
enlarged proof includes this actual shared random table,
and because every row flag is paired with this one column
flag. It is not a free resampling of a fixed option.
No independent global mask is silently used in two
different recursion nodes. All tables and the printed
choice of how to use them are covered. This resolves
the linear lookup cost even with k_e=T^10.

## 6. A concrete asymmetric issuer and its changed fit

Here is one actual use of the layout. It uses no key
projection **at all** on either edge. Follow [G10 Sections
1,5,6](group-collisions.md), in the small subbank of r=T^3
rows. Use g=T^2 groups of T rows within it, an independent
helper per group sampled from the vertex distribution given
D and the shared N, and the same omissions, one per group.
Use the affine+product layout at w0=1, without the optional
input thinning for now. Take k_p=T^10. Use an ordinary
independent binary projection on each 2u-bit private
product pair at dimension k_p, iid noise T^(-5), with
uniform projection secret. Use fair responses at the
actual missing target in Sim. The public offsets and
labels are known translations in the coordinate functions.
For each address m define the feature

    H(m) = ( (U_a(m))_a,  D[m,:],
             (h_i(m))_(actual and helper) ),                    (3)

where U_a is the XOR of all answers in group a and its
helper. h_i is the list of coefficients through degree d
in the k_p Boolean variables obtained by substituting the
projected product inputs into (1). Use the actual field
at **all** blocks including omissions. Use no synthetic
core (equivalently C=0). This makes the description
independent of the choice of protected positions. The
feature count is

    d1 = g + 2 k_e + (r+g) sum_(j<=d) binom(k_p,j).

A genuine private coefficient row uses b_i on the shared
D part and product projection monomials on its own block,
zero elsewhere. It misses V_i only on an edge noise at m
or a product input hit at one of at most d positions.
Let these individual differences be gamma_i(m). The
available test has error probability at most

    q1 = d/sqrt(k_p) + 2/sqrt(k_e) = (d+2) T^(-5).              (4)

Thus (3) has product degree **only on the two product
arguments**. There are exactly 2 k_e affine features in
the entire subbank, not r copies of a nonlinear expansion
on pad seeds.

Given the omissions, retain m if every unomitted test
(including the helpers) is correct. The missing row of
each group is its U selector plus all the other rows in
that group, including the helper, so the joint graph
is consistent without knowing **either** private part of
an omitted row. For any supplied V at that row, form
U accordingly. Run the finite descending search of
[Q152](../last-fit.md) with feature dimension d1, the
local rank/outlier acceptance of [free core Section 4](
free-core.md), cap M/T, at most M/r leaves and T shared
correction tables. Use [the activity validation rule,
Section 5](activity-filter.md) on that chain, with n^5
validation indices and threshold 1/n. All validations
use only accessible keys; abort the trial if a validation
slot was omitted. Accept the first eligible fit in the
chain. G10's witness restoration proof applies with the
gamma tests here. Nothing depends on the code having
independent virtual slots.

For clarity about **which coins are reused**, at fixed
bottom packet the labels, N, D, actual product inputs
and edge data *do not change between trials*. Sample
new product projection fields, helpers, omissions and
validation indices each time. The activity proof (H5)
is valid at each fixed populated bank, with P0 replaced
by at most (M+1)(d1+r)+2; it uses only the fresh
validation and omission coins. At one trial take a
uniform pattern in Real, and force the designated group
to omit the target in Sim. The only subsequent ordinary
change is the selected **product** projection at each
trial. It generates that block with a standard k_p
challenge, translating the response by the true 2u-bit
product input. Neither the edge seed nor its error at
the target is needed: the U calculation uses the supplied
V, and all other slots are genuine. This proves the
required restricted-input simulation with no attachment
of a projection secret to a challenge.

Here is the quantitative status. Write a0 for conditional
one-trial success at the fixed small-batch packet including
shared data; the notation is local. For the **unvalidated**
chain, price zero works except when there are more than
M/T bad columns. Before fixing the packet this event costs
at most (r+g) q1 T <= 2(d+2)/T by (4). This is an averaged
bound; it is **not** a success bound for the validated
search. For that search (H5)-(H6) give, conditional on
the fixed packet with a0>0,

    theta <= 4/n + n^5/g + eta/a0,
    eta <= ((M+1)(d1+r)+2) [exp(-n^4/4) + exp(-2g/(3n))].

With h1 independent trials given the packet, the Boolean
gap at the leaf is at most h1 eps_p plus the packet mean
of the minimum of one and

    (1-a0)^h1 + (1-(1-a0)^h1)
                 2 [theta + sqrt(H2(theta)+log(1/a0)/g)],       (5)

using one on a0=0, actual conditional theta and natural-log
binary entropy H2. This is [Q155](../inactive-groups.md)
with the fixed packet as the conditioning data. Sim uses
a dummy on exhaustion, Real checks and uses the clear
program. For the latter, pay the affine D scans and the
edge-error support. To ensure **every-tape** correctness
even at excessive edge weight, use the additional device
below. No assertion about a0 is an assumption.

### All tapes, caps and costs

At **edge generation**, if the proposed error vector
has weight greater than R_e=M/r, replace that error by
zero. Use the same capped vector at both ends. Include
the same rule at helper generation. No retry. With
mu=M/T^5, a subset bound gives

    zeta_e <= (3 mu/R_e)^R_e = (3/T^2)^(M/r).

This is negligible. The honest relation (2) is exact
for these capped vectors on every tape. Its combined
noise law and split-tape convention in Section 2 were
given before capping. Use the split-tape experiment
literally after capping. The two-batch independence
and conditional completion proof uses independent edge
tapes with this deterministic postprocessing. Each
completed tree-edge switch pays eps_e+zeta_e instead
of eps_e by first undoing the cap at just that unexposed
target. The ordinary reduction never has to cap the
error of a challenge. (4) remains an upper bound.
This implements the first-step estimate with the same
replacement of eps_e throughout.

The fallback reads (1) by scanning the actual u-bit
bases and offset choices with the local truth tables,
D b_i by the indicated global scans and e_i by at most
2 R_e padded corrections. It is exact for every packet
in the honest channel. Intermediate arbitrary-table
simulations need only be total bounded algorithms.
Alternatively input packets outside the capped domain
can be mapped to a dummy in every branch. No verification
on a genuine publication is used to condition an ordinary
change. The required inverse-power conditional success
of the validated search, for example a0>=N^(-A) off
packet mass <=1/(64C), would suffice by (5) with
h1=n^2 N^A for a fixed positive integer A. The target
answer error of Real after fallback is zero.

In (3) the product coefficient scans cost
poly_d(n) T (u+1) global actions per feature even if
the offset operands are all copied as constants per
row; select the appropriate shard by a global equality
test. For the split version one can use independent
product projections per shard, concatenating blocks
gated by the shard index. Then replace the product
part of d1 by at most T copies and eps_p in (5) by
T eps_p. The cap and quotient computations are unchanged.
All prices below allow these copies. No projection uses
the edge variables. The g selectors for U and T suffix
tables are evaluated outside the product scans. Applying
the whole five-state parity and bounded-arity rules in
[free core Section 6](free-core.md), the options are

    global  poly_d(n)[T^2 d1 (u+1) + M/T + M^(7/8)],
    batch   poly_d(n)(g+T+1).

Here the first bracket includes the common D and both
fallback lists; the interval factors take T M/r actions
up to polynomial overhead. The computation of (3) has
no online M by d1 table. A conservative raw field bill,
before deterministic program copies, per scalar-wide
bottom call is

    2 M k_e + poly(n) (I/r)
      [ (r+g) T u (k_p+1) + T v u + r T d1
        + M(g+T) + (M/r)(rT+n) + (M/T)(r+n) + r k_e ].

Only the chosen output is printed; all incident public
fields if retained, physical labels, masks and repairs
are included in the comparison. D occurs once per
edge, even if copied at its two ends. Neither validation
tapes nor launch traces nor the private slots become
extra public fields. Costs are polynomial in N even
including private trials. Since T^2 d1 (u+1) is at
most 2^(b/2+(10d+15)v+o(n)), and g/r=1/T, the total
scalar length using [two holes Section 7](report.md) is

    2^o(n)[(I+J) M/T + (I/r)(r+J)(g+T)]
       <= 2^(h-v+o(n)).

Thus xi=1/(16384(d+1)) fits. All priced batch controls
are restricted to the common frame representatives in
the original proof. D is also so restricted, for each
offset. No group-operation or extra-wire model is used.

## 7. Optional coefficient-table version of the checkpoint

Take the same product inputs (1), but treat the v label
bits as an indeterminate z, rather than evaluating at
a sampled label. Write F_i(z) for the M-bit vector of
Boolean polynomials, with coefficient tables F_(i,S)
for sets S of size <=d. For each S of size <d give
its own pair of independent incoming and outgoing
LPN edges as in (2), across all I rows. Keep degree
d coefficients public as functions of N and the layout.
At a vertex the target answer argument is now the tuple
of these masked coefficient tables together; the private
target includes *all* corresponding edge secrets. Only
the empty-set coefficient is used for the parent read.
No separate leaf comparison for the coefficients is
enough.

At a fixed z the interval calculation holds on every
tape. At the zero interpolation point all offsets have
vanished. Thus the sum of coefficient tables across the
cycle equals the parent in the constant coordinate and
zero on every other coordinate. The exposed keys include
all incident edge seeds of the exposed rows. The
completed comparison uses an independent tree switch
per S of size <d. The surviving coefficient arguments
are jointly uniform subject to one total per S; the
dummy shift is (Y+H_5(dummy),0,...,0). The top-degree
terms need no shift or edge and are public independently
of the parent. There are only O_d((v+1)^d) coefficient
slots. Stopping, bounds (1)-(2) of report and prices
allow polynomial overhead. In particular a candidate
may evaluate at many virtual labels using the *same*
coefficient masks; it must compare the complete
publication, not separately simulated evaluations.
This proves the claim of the checkpoint with a precise
replacement for fresh arbitrary coefficient masks.
I do not infer an easy issuer from the one-degree drop
of differences alone.

## 8. Verdict and boundary checks

* The new correlation is real. For equal labels the
  rectangle identity holds even if the two bases are
  different. At different vertices it is the underlying
  polynomial coefficient rank, not rank on those four
  derived labels, that gives independent challenges.
  At a diagonal parent the two operand shares are
  independently randomized, preserving that rank.
* Revealing a public offset is permitted because it has
  zero constant and was generated independently of the
  parent. Revealing X_i at a second shard while pretending
  to erase the first one is not an allowed simulation.
  A choice b_j of even weight in Section 4 would select
  zero at the parent, not the assigned input.
* Sharing matrices between disjoint vertices has not
  been assumed. At adjacent vertices a shared matrix
  and edge are intentional and are regenerated once.
  Using different caps at those endpoints would spoil
  reconstruction. For a dummy argument the simulated
  parent need not supply any missing private packet.

**First gap:** the comparison is now for a product with
coded offsets plus a single affine term and sparse noise.
The latter has a genuinely short physical dictionary and
requires no private projection in the fit. I do not have
a lower bound on the conditional probability a0 in (5)
meeting the stated threshold, even with that simplification.
The change addresses the representation, not just validation,
but it does not prove unrestricted B.

If the leaf gap were achieved, the subsequent two-hole,
frame, array and outer interfaces of [four streams](
four-stream.md) and [two holes Section 7](report.md) still
require their independent generator, ordinary LWE and
analytic shuffle inputs as specified there. Conditional
eps=xi/[144(8+xi)], length 2^floor((1-eps)n) symbols
or divide by 2+3 ceil(log2(n+1)) and round down for
serialized length. Include the same verification, doubled
NOTs and odd five-symbol identity at surplus >=6, common
shortest representatives with fixed ties and padding on
the bounded n>=2 prefix, n=0 empty and n=1 endpoint
parity. Only after a negligible full comparison would
one telescope fresh calls. None of these transfers is an
assumption about the new leaf.
