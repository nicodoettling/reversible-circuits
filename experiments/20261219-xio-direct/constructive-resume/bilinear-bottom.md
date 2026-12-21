# Two-scale bilinear bottom with ordinary edge draws

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Plan](../plan.md), [checkpoint](bilinear-checkpoint.md),
[Q157 application](enlarged-replay.md). Author proof. **New
representation and conditional transfer; no unrestricted B yet.**

There is a way to delete the local-generator product from the bottom
altogether. The new private term is an inner product on one rectangular
grid plus a short inner product on a second grid. The input factors
at the bottom are independent fair bits. Neither the old local predicate
nor an inherited random matrix enters that version of the leaf. The two
incident pads are still ordinary, separately switchable inputs. An
alternative keeps the large-grid part **linear**, at the cost of a
public dictionary. These are constructions of the functions and their
honest sharings, not assumptions about issuers for those functions.

The compression takes place **at honest generation**, before applying
polynomial sharing. The construction uses sampled tapes in the forward
direction only. It never needs a decomposition, key or error inferred
from an answer or ordinary response. The validators below have no
such interface either.

## 1. Sizes and only scalar ordinary input

Comparison B for every fixed polynomial source bound s(n), N=2^n,
positive n-wire NOT/CNOT/Toffoli with distinct wires, unordered
controls, rightmost acts first. Same wires, exact every bounded fair
tape, poly(N,s) time, no setup. Count all labels and padding at common
length Theta(N^(1-eps)). Give both equivalent spellings, including
unequal lengths, all public data and poly(N) fresh whole words to
nonuniform poly(N) tests. Require uniformly negligible-in-N gap,
not uniformity on a fiber.

At scalar width n/4<=h<=n-3 use

    a=floor(h/2), b=h-a, I=2^a, J=2^b,
    L=least power of two >=J n^2,
    E=2^o(n) the frame power of two, M=E L,
    S=2^floor(b/2), H=L/S, W=2^floor(b/64),
    k=2^(2 floor(b/20)), delta=1/sqrt(k),
    v=floor(b/65536), T=2^v, r=T^3, g=T^2.

Take large n so r divides I, W^2 divides H. Use binary arithmetic
throughout. Identify one record address with (s,j) in [S] x [H],
j=(u,x,y) in [H/W^2] x [W] x [W]. In all records combined let
c=(f,j), f in [E], and t=(f,s,u). Thus the large grid is
S by M/S, and there are M/W^2 separate W by W tiles. The addressing
is fixed, with no permutation depending on an error location.

Use the independent ordinary decision input in [omission Section 1](
omission.md), binary low-noise LPN Definition 1(3) as parameterized
in [Q8 Section 1](../sparse-transfer.md): uniform binary matrix with
k columns and l rows, uniform independent k-bit secret, iid rate
k^(-1/2) noise versus independent fair response. Denote the absolute
gap on bounded [-1,1] tests by eps_l at the enlarged nonuniform
sizes, for l=S or M. All counts including N are polynomial in k,
which is N^Omega(1). This is a black-box use at the stated parameters.
No assumption on a factorization, shared secret, conditional matrix
or publication is used. No local Boolean generator is needed for the
scalar construction in this note. Outer dependencies are separate.

A long-axis stream of length F in {L,M} uses a uniform S by k
matrix D, and at each of its F/S columns c an independent k-bit
uniform vector p_c and independent rate-delta errors. Write

    A(s,c)=D[s,:] p_c,      R(s,c)=A(s,c)+e(s,c).

In each fixed W by W tile keep the sampled errors if there are at
most n ones; otherwise replace that tile's errors by zero. All
sampling is bounded dyadic. For any one such stream, the probability
of any change is at most

    zeta_F = (F/W^2) (3 W^2 delta/(n+1))^(n+1)
           = 2^(-Omega(n^2))   (as an upper bound).            (1)

Indeed take a union bound over subsets of n+1 positions in each
tile. W^2 delta <= 2^(-3b/160+1). The same cap works on a single
ordinary length-M vector. Caps are made **once** at generation,
not separately by consumers.

For a fresh unexposed long stream the cost of substituting uniform is

    eta_F = 2 zeta_F + (F/S) eps_S.                            (2)

First undo its whole cap by coupling; then substitute one column
at a time with the supplied matrix. All independent columns, rows
and other streams on that matrix can be generated inside the change,
including their own caps. Do not supply a tape for the changed
stream. This works even though a tile spans several columns. It
does not apply the cap to any supplied challenge response. It also
does not give a comparison at each fixed D.

## 2. Honest encoding of the products and pads

For the frame use one D across all streams, rows and addresses of
a scalar call, fresh independent tapes per distinct stream. Use the
universal records in [four streams Section 3](four-stream.md) and
[frame-stream Sections 2-3](../binary-route/frame-stream.md):
b public name streams and private streams for all entries of the
candidate matrices and independent inactive pads. For each f, the
record is a sum of at most seven stream products: five for a
permutation transition or Gram, plus at most two for the inactive
pad (name+c0) times a private stream, c0 a fixed bit. Use a
diagonal product for a linear term and literal zero operands for
blanks. At m>=2 letters no transition needs two identity endpoints.
The list positions and types are fixed by the universal schedule.
Reuse a stream exactly where the record calls for it.

For a pair of honest streams with dense parts A,B and capped errors
e,d, the coordinate identity is

    (A+e)(B+d) = AB + A d + B e + e d.

The last three terms together vanish outside the union of the two
sampled supports. **Add all seven products before sharing.** On
each tile, their total residual has at most 14n live positions.
For each such position in fixed order put its two one-hot vectors
in the next pair of length-W slots; use two zero vectors for an
unused pair. More explicitly the contribution of tile t is

    sum_{lambda<=14n} U[t,x,lambda] V[t,y,lambda].             (3)

This is exact also when supports overlap, when a stream repeats,
and on capped tapes. On a diagonal in characteristic two the two
cross terms cancel. No doubled contribution is counted as a live
bit. Only the honest offline encoding uses one-hot vectors.

For the dense part take the k^2 columns

    B0[s,(i,j')] = D[s,i] D[s,j'].

For each c its coefficient at (i,j') is the sum, over the at
most seven pairs in that record, of the first column seed's
i-th bit times the second's j'-th bit. Their contraction with B0
is exactly the dense product sum. There is no factor seven in
this rank. Neither diagonal dependence nor repeated coordinates
require independent sampling here.

An **upper edge** is one fresh length-M long-axis stream, with
its own independent matrix shared over the I rows of this edge,
independent column tapes by row. Its dense part has k columns
D_edge and its residual needs only n slots of (3). Its honest
factor encoding is identical at the two ends. A **bottom edge**
instead uses one independent M by k matrix D_edge shared over I,
one independent k-bit vector and one length-M capped error per
row. It need not be interpolated. The cost of its fresh switch
is eta_bot=2 zeta_M+eps_M. Different edges always get independent
matrices. In particular the two bottom edges are not the two
parts of one assumed switch.

## 3. Two ways to share

For R1 dense columns and R2 tile slots, the preferred map is

    Phi(X,Y,U,V)(s,c)
      = sum_{i<=R1} X[s,i] Y[c,i]
        + sum_{lambda<=R2} U[t,x,lambda] V[t,y,lambda].       (4)

Every entry of all four arrays is an argument. For a dense dictionary
enter the actual dictionary as X and the actual coefficients as Y at
the honest encoding. At interpolation points X is **not** constrained
to be any matrix of products. For an upper edge X initially equals
its matrix. When sharing, randomize even these entries, independently
for each row, and randomize all other coordinates independently.
Low degree is needed on arbitrary inputs to (4), not in the original
sampling coins. The output is bilinear even at arbitrary inputs.
Concatenating two argument lists along their rank dimensions adds
their values, with ranks adding. The origin has value zero.

In the alternative (4a), X is a public fixed parameter and only Y
is a dense argument. B0 and all upper-edge dictionaries are available
as public data. Share Y,U,V. The dense part is linear, the small
tiles are still bilinear. Pointwise bounds below must then apply
**for each inherited dictionary** (the concatenated copies are the
same for the I rows in a call). New upper-edge matrices are sampled
internally, not fixed for ordinary comparisons. The preferred (4)
has no such dictionary requirement. Even if D is public above, it
does not enter (4) as a parameter.

## 4. Actual bottom law and exact recursion

Use

    t0=ceil(log2(log2(n+4))), K=2^(2 t0+1)-1,
    m0=ceil(log2(12n)), P=7, C=2^(10P+30)=2^100,
    d_j=K-1+2j, R1(j)=k^2+d_j k, R2(j)=(14+d_j)n.

The top complete graph has K vertices. At each vertex start with
the frame factor share and concatenate K-1 upper edges as specified
in Section 6 below, so its call at depth j=0 uses ranks R1(0),R2(0).
Use m0 successive seven-vertex cycles below it. On each cycle,
independently for each parent argument bit in each row, use a
uniform linear polynomial plus the prescribed constant in **three**
binary variables. Give its seven nonzero-point evaluations to
the children in a fixed order. The sum of any polynomial of
degree <=2 over the full 3-cube vanishes, by checking monomials.
Consequently the XOR over these seven points of (4) or (4a)
is its parent value, exactly. Any two distinct nonzero evaluations
of an input bit are independent fair bits: the two linear forms
have rank two over F2. This also covers fixed or repeated parent
bits. Two-point completion samples free coefficients and assigns
the pivot coefficients of these sharing polynomials only.

On all but the last cycle, append the two incident upper-edge
factor lists to the shared arguments at every vertex; process
that one concatenation recursively. This increments j once,
adds 2k dense and 2n tile terms, and does not change the XOR.
On the last cycle append the two bottom responses **as summands
of the value**, using their actual private tapes at the endpoints.
Thus the leaf on each row has the precise law

    V = Phi_{R1(m0-1),R2(m0-1)}(X,Y,U,V0)
        + D_- p^- + e^- + D_+ p^+ + e^+.                     (5)

Here V0 denotes the fourth factor, not the value V. In (4) the
four arguments are iid fair arrays (independent entries of the
specified shapes), independent across rows and of both bottom
edges. In (4a) omit the randomness of X. The other input tapes
are exactly the two independently generated incident bottom
tapes. Use the same bottom tape at both ends of its edge.
There are no restrictions on the uniform factors such as one-hot
rows, sparsity, correct products, equality across copies, or even
low degree as functions of their indices. The **matrix products**
have the rank bounds, not the argument arrays. Equations (3)-(5)
are forward identities. In particular no decoder for (5)'s
private data is being requested.

The remaining algorithm task is as in [coded bottom Sections
2,5](coded-bottom.md). Real gets all packets. A positive total
Sim gets one arbitrary M-bit V at a designated row, both matrices,
any public parameters and every other packet but **none** of the
designated private factors or edge tapes. Compare jointly with
all inputs and the uniform designation, all banks, all programs
and public fields. Sufficient Boolean gap beta and probability p
of >M/T errors in the designated actual read are each <=1/(16C)
at every enlarged nonuniform polynomial size, with the prices of
Section 7. These are goals for code, not comparison premises.
Checking, padded corrections and a clear overflow branch in Real
give exact readings on every tape; Sim uses a dummy target on
overflow. On the genuine comparison, changing this fallback
at the designated slot costs p. Independently shift whole packets
cyclically within each r-row subbank as in [the replay note](
enlarged-replay.md). Normalize to [-1,1] gap b0<=2(beta+p).
For a proposal with exact fallback as part of the comparison
itself use p=0, without counting that fallback twice.

One recursive call covers **all I rows**. At the bottom the
subbanks are conditionally independent given their two edge
matrices and fixed layout. A small comparison including those
matrices suffices, by generating the other subbanks on the given
matrices as in the replay note. One may use that note's (R) with
this C for a proposed literal issuer satisfying its hypotheses,
not the old d-dependent estimate for address errors. The leaf
in (5) has different coordinate functions.

## 5. Cycle comparison with these ranks

Here are the changes needed to [two holes Sections 4-5](report.md).
Count height i up from the leaf, not depth j. At each positive
height the domain consists of arbitrary factor inputs at the
corresponding rank, and the bound is pointwise on them. At
height zero it is the averaged (5) comparison with inputs
included. No pointwise estimate on (5)'s fresh matrices is used.

* On the last cycle, any two nonadjacent vertices have independent
  full (5) batches. This includes the edge matrices: incident
  edges are disjoint. Complete the other five vertices from the
  linear polynomial coefficients conditional on the two evaluations,
  attach the supplied incident tapes also at their other endpoints,
  and draw the unused edges. With one vertex use one evaluation.
  The same statements hold under a fixed dummy parent. Completion
  never conditions on any publication. Above that step one uses
  pointwise channel estimates conditional on all sampled inputs.
* For the new simulation on arbitrary target value Y' use zero
  parent factors at that row and add Y' at a hole (the dummy has
  value zero). Use exactly the three terms with holes 0, 2 and
  {0,2} with signs +,+,-, shifting at 0 in the third. For arbitrary
  Y' the difference of the first and last has one shifted simulator
  next to a genuine difference at 2. At the first step the shifted
  simulator is positive and single-point completion applies. This
  is why no bottom bound on inconsistent tapes is needed.
* Expand honest minus simulated on genuine tables as in that proof,
  stopping at two nonadjacent differences. A stopped branch at
  the first step uses the independent pair above in the signed
  product estimate, with at most one more difference expanded.
  For completed branches the old exposed set is empty, a singleton
  or two neighbors. Its shared factors are independent of the
  parent; incident edge aliases are retained. The cycle minus the
  exposures is connected. At both ends of each surviving tree
  edge the simulator reads the target **only by its table**.
  Hence replace the target edge there by one uniform string used
  twice, at cost eta_bot or eta_M. Even in (4a) regenerate the
  edge matrix from the ordinary input, with all other uses, not
  by asking for security at a fixed matrix. In (4), no actual
  target copy of X on that edge needs to be given to a simulator.
  The target factor encoding is not separately disclosed.
* Conditional on the remaining data after the changes, uniform
  tree strings give a uniform vector of surviving tables with XOR
  equal to the true parent answer plus the exposed tables, also
  on the shifted dummy side. This follows by assigning tree
  strings from the leaves inward. The dummy coefficient for each
  completed exposure set is one because 0 and 2 are nonadjacent.
  This proves cancellation for the full issued laws. No separate
  argument for a component of (4) is required.

In detail let A_i be the absolute list length, L_i the arbitrary
table bound and b_i the genuine difference bound; A_0=L_0=1.
Use eta=max(eta_M,eta_bot). The counting in that proof depends
only on the cycle, not its former division into intervals: there
are <=1+2P low exposure sets and <=P(1+2P) stops per expression.
Thus with its signed product slack sigma_i,

    A_(i+1) <= 3 A_i^2,
    L_(i+1) <= L_i (1+b_i) + sigma_i,
    b_(i+1) <= C [b_i^2 + sigma_i + (1+A_i)^P eta].

For a_i=2^(-2^i)/(2C), choose sigma_i dyadic between
a_(i+1)/(8C) and a_(i+1)/(4C). Starting at b0<=1/(4C),
C a_i^2=a_(i+1)/2. Since A_i<=3^(2^i-1)<=N^40 and
2^m0<24n, ordinary negligible terms at the enlarged sizes
fit the remaining quarter eventually. Then L_i<2 by the
product bound exp(sum_i(a_i+sigma_i)), and b_m0<=N^(-12).
The signed-test enlargement per step is 2^O_P(2^i) times
test size plus a common polynomial work bound inside that
factor, by Section 4 there. The product is polynomial in N.
The honest tree has P^m0 polynomially many leaves in n. The
concatenation grows ranks only additively. All regenerated tapes
and public fields fit the same polynomial work convention.

## 6. Complete graph and actual frame

At the top use one degree <=t0 polynomial per shared frame factor
bit on 2t0+1 variables, with independent uniform nonconstant
coefficients and that bit as constant. Use all K punctured points
as vertices. In (4a) retain the fixed dictionary side. Append
one independent upper edge per pair as specified in Section 4.
The punctured-cube identity gives the frame answer on every
tape. Any <=t0 evaluations have full rank on the nonconstant
coefficients: to isolate a selected point multiply affine forms
separating it from each other selected point and from zero.
Repeated original dictionaries and arguments do not repeat
any of this randomness.

The fresh step of the [one-accumulator proof](report.md) Section
6 matters here. **There is no use of Phi on uniform arguments
as an ordinary stream.** Write O*,S* for the channels just
obtained, U_j for the true value at vertex j, and F for the
frame table. Fix a row. At the first S* keep an accumulator at
vertex a' with argument X0 initially U_(a'). When absorbing an
S*_j(U_j) after it, the old edge (a',j) occurs only in X0 and
U_j at this row. Its target contribution cancels from their sum.
Change it to uniform by (2). Given the sum, the split is uniform.
Now change the j part to a **fresh** independent long-axis
response on that same edge matrix, adding the same adjustment
to the accumulator. This reverse change also costs eta_M.
At these changes only the response, not the corresponding
factor inputs, is needed. The matrix and all other independent
uses on it, including companion rows, can be sampled as in (2).
No old exposure or earlier absorption has used this edge's
target tape outside these two arguments.

In the resulting genuine fresh law take w_j to be the input
with the new edge factors in that port and zero arguments
elsewhere (zero coefficients on unused public columns in (4a)).
Its value is the new response. **Only now** expand

    S*_j(Phi(w_j)) = O*_j(w_j) - Delta_j(w_j).

Use the original companion inputs throughout. The fresh tape
exists in the genuine endpoint of the change, not as side
information in the ordinary comparison. Fresh factors need
not be iid uniform: the bounds here are pointwise on arbitrary
inputs. The accumulator is updated to X0+U_j+Phi(w_j), using
the pre-change arguments in X0+U_j.

For each fixed desired c'>0 stop at q' differences, 12q'>c'+50.
There are K^O(q') terms. A switch costs at most
(1+N^40)^(q'+2) eta_M per signed term. Fixing arguments for the
stopped product estimate costs <=2 N^(-12q') times the possible
N^40 accumulator by the same slack N^(-12q'-2). For large n,
q'<t0. In a completed term the root argument is

    F + XOR_{old exposures j} U_j + XOR_{absorbed j} Phi(w_j).

The old exposed data have parent-independent law, including
their incident aliases. The fresh inputs are generated separately
on their indicated matrices. Thus the original target frame
arguments enter the completed term only through **one table F**.
This conclusion includes all row programs and matrix data, not
only one reading. Matrices need not be fixed for any ordinary
change. The cutoff is proof-only.

Replace each distinct private frame stream of this row in F once
by a fair table at cost eta_L times the signed size and number
F0 of streams. Compute the records directly from tables; no
factor inputs of the frame need to be supplied at this point.
Keep the actual public D, name tapes, names and representatives.
On uniform private streams the [four-stream](four-stream.md)
orthogonal change applies address by address: for equal products
of the two letter lists put Q_0=I and Q_i=(L'_i)^(-1) Q_(i-1) L_i.
Then Q_m=I. Left multiplication of the boundary candidates by
Q_i preserves the fair law, Grams and active transitions.
Inactive entries have independent fair pads. This gives identical
law jointly at all addresses including repeats. Reverse the
steps on the other spelling and telescope over I rows. Since c'
is arbitrary, polynomial losses preserve negligibility under
the indicated ordinary and as-yet unproved leaf bounds.

For correctness use the actual first representative of each
public name and the first Gram-I candidate per boundary as in
four streams. For the coverage event alone one need not retain
the name tapes, giving failure <= b eta_L+J exp(-n^2).
With m>=2 letters, ceil(2^25 n^2) candidates per inner boundary,
F0=O(m(ceil(2^25 n^2)+1)^2) private streams per row, the analogous
failure bound for the candidates is I(F0 eta_L+Lm exp(-n^2)).
Indeed a specified identity candidate has probability 2^(-25)
under fair entries. Orthogonal square matrices cancel at interior
boundaries. Verify the whole scalar on all addresses and states
and use the padded exact formula fallback on failure. Pay failure
on both sides without conditioning any ordinary change on success.

## 7. Physical price and a forward-only utility construction

Let R1,R2 denote the ranks in (5). The exact number of factor bits
per row in (4) and an upper bound for (4a) are

    Q = (S+M/S) R1 + 2 (M/W) R2
      <= 2^(7b/10+o(n)) + 2^(63b/64+o(n)).                   (6)

For the first part, scan each factor vector by the public s or c
index, AND the two indicated bits per rank, then take parity.
For the second, scan by (t,x) and (t,y), not by a whole address
per coefficient pair. In particular (6) is **not** a sparsity
claim for shared factors. A parity of arbitrary length uses
concatenation of conditional copies of a common order-two
element of A5 and a fixed product test. The tests and ANDs at
the bounded number of nested levels take constant copies by
[two holes Section 7](report.md). Equality scans cost poly(n)
per option. The two bottom linear parts use 2k global columns
of length M shared across all I. Both capped edge supports
together use <=2n M/W^2 padded address equalities per row,
filled only in an enabled clear branch. Thus

    poly(n)(Q + 2k + 2n M/W^2) = o(M/T)

global actions suffice for the clear program. Disabled fields
have fixed fillers. Checking each read and adding a list of M/T
corrections or using the clear branch is always feasible. Sim
only needs bounded total behavior on arbitrary V. Use fixed
schedules regardless of the decisions.

For clarity, a **utility-only** asymmetric publication can use
exactly these forward scans. Draw one omission z_a per group of
T inside each subbank. Put one batch table B_a equal to the XOR
of the T actual V's there. In the program for each row, use the
clear scan of that row if not omitted, and otherwise its B_a
and the scans of the other T-1 rows of that group. Use padded
fixed positions, with disjoint row flags. There is no need to
supply any omitted data except V. This is correct simultaneously
for every pattern, even on arbitrary supplied target answers
at a forced omission. Its global action bill is at most T
times the last display, still o(M/T); the batch bill is O(g)
up to poly(n). This algorithm has **no agreement argument**.
In fact if a format marks the enabled clear position separately,
exact equality of such formats requires equality of those
enable flags. This example is only to clarify the forward
interface; no such marked format is required of an issuer.

For (4a) a second useful **forward** identity has only R2
nonlinear terms at an address. The dense part has R1 terms
with private coefficients indexed by c; these and all edge
terms need no nonlinear expansion. Optionally project just the
2(M/W)R2 tile bits at each slot by the independent ordinary
binary input of Section 1 at dimension k_p=T^10, rate T^(-5),
using a fresh uniform matrix and secret. That is, add the
ordinary response to the tile bits. At an available slot
substitute the projected bits plus their matrix times the
sampled projection secret into the tile formula. The output
is a polynomial of degree <=2 in that secret before substitution,
and after substitution the tile differs only at addresses
using a flipped factor. Thus on honest sampling the forward
evaluation using also the dense part but omitting the two
edge error terms has marginal error <=

    2 R2 T^(-5) + 2 delta.

This union bound uses at most two tile entries per rank. At
r actual slots and g helpers the expected number of addresses
with any such difference is <= M(r+g)(2 R2 T^(-5)+2 delta).
The chance this exceeds M/T is <=T(r+g)(2 R2 T^(-5)+2 delta)
=o(1), averaged over the fresh edge inputs as well. If a
parity table for each group includes its helper, the omitted
row on every jointly correct column can again be read by XOR
with all other forward evaluations of that group. This holds
for every pattern on the same good bank. To use the ordinary
projection in (R), no proposal or replay may need its private
secret at any omission. The projection change is one per
trial at the designated slot, not one per tile. This identity
does not propose estimating any linear coefficients from a
response. It is an accuracy estimate, **not** a replay estimate.

Even computing all tile monomial features of one such
projection per slot fits: by copying the scans for each
monomial, at most poly(n)(r+g)(1+k_p)^2 (M/W) R2 global
actions suffice, also allowing a further T^2 factor since
25v < b/64 eventually. At each rank the two selected affine
forms give a fixed number of products for a prescribed
monomial (including diagonal reductions); XOR over ranks.
The matrix rows and projected bits are address-selected row
data, not a new M-bit batch table for each feature. This
accounts for these optional features alone, not unspecified
additional computations of a candidate.

### Whole word

Allow an actual issuer poly(n) M/T global options and poly(n) g
subbank options altogether including normalization. Count every
public field. For instance the bare bottom matrices cost 2 M k
bits per enlarged call. All factor and clear fields, if enabled,
use O(I(Q+k+n^2 M/W^2)) bits before program copies. A table
per group uses (I/r) g M. Each inherited dictionary for (4a)
uses S R1 bits; the frame matrix takes S k and public names
can be recorded with O(b L) bits plus their tapes of size
O(b((L/S)k+L log k)). Per distinct node these are covered by
the same bounds, including the factor for polynomially many
nodes in n. Optional tile projection data per subbank use
O((r+g)(1+k_p)(M/W) R2) bits before copies. Corrections use
O(n I M/T). These are not free fields beyond the prices.
The complete scalar comparison includes any retained fields
and flags. Private tapes used to compute an issued object are
not extra public data.

Restrict all control tables to the same public name representatives
per offset. A global alternative costs poly(n)(I+J), a subbank one
poly(n)(r+J) including row and column flags even for empty sets.
All copies for E offsets, K P^m0 calls, XOR and the depth-o(n)
frame decoder cost 2^o(n). Hence total scalar length at most

    2^o(n) [(I+J) M/T + (I/r)(r+J) g] <= 2^(h-v+o(n)).

Take xi=1/(4*65536). With the separate conditional [array](
../binary-route/array.md) and [outer](../review-q9-q11/outer.md)
handoff as specified in [two holes Section 7](report.md), including
its ordinary decision LWE and analytic shuffle inputs, this
would give eps=xi/[144(8+xi)]. That handoff is unchanged and
not independently certified here. The fixed schedule uses the
source bound s, not the actual spelling lengths. Take
2^floor((1-eps)n) symbols, each of 2+3 ceil(log2(n+1)) bits,
or divide the symbol count by that label cost and round down
for the serialized convention. Pad surplus >=6 by doubled NOTs
and for odd surplus the five-symbol identity
X_a CX_ab X_a CX_ab X_b, with a controlling b. Use canonical
shortest representatives with fixed ties and padding on a
bounded n>=2 prefix; n=0 empty, n=1 endpoint parity. The
compiler uses only the original wires. Verification is exhaustive
for correctness; the comparison is of whole publications and
their postprocessing including inverses, repetitions and padding.
Only after a negligible single-call result telescope polynomially
many fresh calls with both spellings available.

## 8. Verdict and boundary checks

* A product with two capped errors at one site contributes the
  full binary difference, not a union indicator. A zero or
  repeated factor needs no special interpolation rule.
* At height one the two bottom edges are genuine fresh draws.
  At a higher height the old-edge factor slots at a child are
  **not** fresh ordinary samples after sharing. Only a new
  unexposed edge at the current cycle is ever changed.
* The two exposed neighbors of the seven-cycle can share an
  edge; they are not the two independent challenges. Removing
  them leaves a path. Two distinct nonneighbors have independent
  factor arrays and disjoint incident tapes. This is the reason
  three variables suffice here without any coded offsets.
* In the affine alternative one cannot average an inherited
  dictionary separately at two vertices. In the homogeneous
  version the corresponding argument bits are independently
  shared, so the bottom problem has no such public parameter.
  No conclusion about random (4) being an ordinary pad is used.

**First remaining gap.** Give a short literal issuance procedure
for (5), using the permitted companion packets and answers, with
the comparison of Section 4. In particular the full-format local
replay property in [enlarged replay](enlarged-replay.md) would
suffice for a Q157 procedure. Neither (6), the exact omission
read nor the projected accuracy bound proves that property.
I prefer (4) for a fixed, parameter-free factor law and (4a)
for a small number of nonlinear terms per address. The proof
does not solve unrestricted B or assume a comparison for either
new distribution.
