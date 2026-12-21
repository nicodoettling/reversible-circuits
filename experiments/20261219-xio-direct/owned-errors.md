# Q231. Give the issuer the sparse tapes of every available packet

21 December 2026 on 146675c with direct drafts.
[Q228](selector-keys.md), [Q229](projected-switch.md),
[fixed panels](constructive-resume/projected-lanes.md),
[Q230](uniform-headers.md), [marginal grid](discovery-resume/marginal-grid.md).
**Conditional reduction, author proof.** In Q229 the projected
issuer receives no sparse coordinates even for its own list. Here
it can use **all** its own sparse tapes. This is possible because
we change the masked columns for just the absent packet and on
only one side of the comparison. A second difference is that
the panels vary across groups. The physical price needs a new
check; a copy of the full projected dictionary per group does
not fit. No private information is inferred from a response.

Use the same comparison B: every fixed polynomial source bound
on n-wire positive NOT/CNOT/Toffoli words (distinct wires,
rightmost gate first), N=2^n, bounded poly(N) generation, exact
same permutation on every tape on the original wires, a single
length Theta(N^(1-eps)), constant eps>0. Compare complete words
for every equivalent pair including unequal lengths, given both
inputs, nonuniform poly(N) tests and poly(N) fresh calls with
negligible gap in N. The constant bounds here are for a signed
base transfer, not the final goal.

## 1. New sufficient task

Use the Q228 physical partition, in particular l=T^2 actual
slots and l extras per group, M=m W^2 addresses, W>=T^1024,
d=l Rbase<=T^3 eventually, K=2 k_b, C=2^100. Take

    k=T^12,   delta=1/sqrt(k)=T^(-6),
    p=k+2d,   r=p+n^2,   w=W-r.

These are eventual dimensions. There are m independent tile
pairs of uniform binary matrices P (w by r) and Q (r by w).
On each tile take independent iid rate-delta arrays e (W by
2d) and f (2d by W), independent also of these matrices.
Keep the Q160 packet cuts and all flags, independent of these
draws. Use the first r entries as heads and put

    L=[P | I_w],     R=[Q ; I_w],
    A'_j=L e_j=e_j,tail + P e_j,head,
    B'_j=f_j R=f_j,tail + f_j,head Q.                         (231.1)

Use these factors, the original switches, linear seeds and
a uniform independent Dbar of size m w^2 by K in Q228. Thus
each answer is the tilewise product plus Dbar times the seed.
Give all algorithms P,Q. Give the test **every** tape,
including e,f, original switches, seeds, Dbar and all answers.

In the joint comparison Real is given **all** these inputs.
At designation i Omit is given the same inputs except for the
private packet i: it has that answer but not its e,f, flags
or seed. In particular both algorithms have both extra pools.
All visible group fields, not just row i, are compared. Real
does not know i. Omit knows i. Inputs are ordered and the issuer
can use any private coins. For arbitrary supplied answers Omit
must be total; no utility is required there. Use the Q228 whole
group output and verification convention. It suffices to attain

    Boolean gap                         <=1/(256 C),
    Real Pr[>M/T errors in slot i]        <=1/(1024 C),

with the price in Section 5. Here and below a row can read the
selected value including the first extra pool, restoring its
own answer by adding that pool; or just read the answer. This
is a constructive requirement, not a premise. The issuer is
allowed to use the sparse preimages in (231.1) even if they do
not occur explicitly in a printed read.

## 2. A group-specific implementation in the original fair task

Work on one physical group with its original global matrix D.
Generate independently on each tile a W by k fair G0 and a
k by W fair J0. For every packet available to the algorithm,
take the original unmasked fair columns A_j and rows B_j.
Draw independent fair masks X_j,Z_j of sizes k by Rbase and
Rbase by k and private noises e_j,f_j as above. Make the panels

    G=[G0 | A + G0 X + e],       J=[J0 ; B + Z J0 + f],        (231.2)

with all 2d lanes in their fixed positions. Use the raw columns
even for lanes later disabled. For the packet unavailable in
Omit, fill just its translated columns and rows by **independent
fair bits**. Use no tape for it. This is one draw with no
acceptance loop.

On each tile require that the top r rows of G have full column
rank p, and the first r columns of J full row rank p. On failure
use the usual fixed clear/dummy branches. Otherwise choose P,Q
uniformly and independently subject to

    P G_head = G_tail,              J_head Q = J_tail.          (231.3)

For example with a fixed left inverse B0 of G_head start with
fair P0 and take P=P0+(G_tail+P0 G_head)B0. The affine map
is onto the fiber and fixes its elements. Use the transpose
procedure for Q. This sampling uses public masked panels, not
private coefficients. The panels themselves need not be printed.

It follows that L G=0 and J R=0. For every available packet
(231.1) holds with A'_j=L A_j, B'_j=B_j R. Project each
column of D by pi(Y)=L Y R tilewise, forming Dbar. Every
answer, including any arbitrary missing value, is available
for projection. Call the Section 1 procedure with only the
indicated inputs. Restore each answer from its reduced read
by the Q229 identity

    Y + S pi(Y) T0 = (I+S L)Y + S L Y(I+R T0),                (231.4)

where S inserts r zero rows, T0 inserts r zero columns.
In fact the two terms are [I_r;P] Y_headRows and
(S L Y)_headCols [I_r | Q]. These coefficients use only Y,P,Q.
Their canonical form is common to the two calls. The weight
of an error in the reduced read is preserved exactly. Real
uses the existing final verification and clear overflow branch,
so the actual read is exact on every tape. No auxiliary flag
or secret mask has to be revealed.

## 3. The only ordinary transition is on Omit

On honest comparison data compare the actual Omit with a
proof-only Omit in which (231.2) is used also on packet i,
**still denying all private tapes of i to the invoked algorithm**.
Move one missing column or row at a time. Use the ordinary
binary decision input at k columns, W rows, uniform independent
binary secret and iid rate-delta errors, with Boolean gap eta
at enlarged nonuniform sizes. Use its matrix as G0 or transposed
J0 and add the known original raw lane of i to its response.
All other masked lanes on that base use independent fresh
coins or fair fills. Generate the original context including
D, every packet and all aliases and disabled positions in the
proof. The missing packet's answer is an input to Omit, not a
function of any unknown challenge coins. All rank tests, panel
choices, other groups, final restoration fields and the entire
Omit call are computable. No other use of the missing private
mask coins occurs.

This costs at most 2 m Rbase eta, not a change of the honest
utility or of the Real distribution. k=N^Omega(1), so W and
N are polynomial in k, with the usual fixed exponents.
There is no ordinary comparison with auxiliary secret inputs,
at a specified matrix, or with a preselected rank. The proof
operates at the one designated group; the other groups keep
their independent setups conditional on the common D.

## 4. Exact order of drawing the successful trials

Real and the changed Omit now have the same preprocessing law
on genuine data. Given G0,J0,X,Z,e,f and the flags, (231.2)
translates independent uniform raw factors bijectively to
independent uniform remaining panel entries. Thus the panel
pair is iid and independent of X,Z,e,f and the flags. The
probability of any head rank failure is at most 2m 2^(p-r)
by union bound. This is 2^(-Omega(n^2)).

At fixed good G_head, G_tail is fair independent. Each fixed
P occurs with probability 2^(-w p) times 2^(-w(r-p)), so
P is completely fair. Conversely, first draw P independently
and the head as an iid full-rank head, then set the tail by
(231.3). The row statement for Q is the transpose. Conditional
on these draws Dbar is iid fair by surjectivity of pi,
independent of all the tapes. The full-context postprocessor
of the Section 1 comparison uses precisely these operations:

1. Draw fresh iid heads independently per tile. Return a fixed
   test outcome on any rank failure. On success use (231.3)
   to fill the tails from the supplied P,Q. Thus there is no
   conditioning sampler in the algorithm or the reduction.
2. With fresh independent X,Z form the original raw A,B by
   adding the known masks and supplied sparse coins back to
   the final 2d panel columns and rows. This works also
   for the absent packet: it is done by the *test*, which
   receives its e,f from Section 1.
3. Draw a fresh fair D0 and use D=D0+S(pi(D0)+Dbar)T0
   columnwise. This is uniform in the indicated affine
   fiber by the right-inverse identity. Generate all original
   answers and outside groups on that one D. Apply the
   common restorations and literal compiler.

Neither the unused fields of a full panel nor the private
original A,B may be consulted by the reduced issuer beyond
its stated inputs. The original issuer's masks X,Z are not
the outer public edge seeds. Drawing them afresh above does
not change any edge tape alias.

Before the Q228 correction and dummy charge the resulting
gap is at most 1/(256 C) + 2 m Rbase eta + 2m 2^(p-r).
Indeed the two failed-rank contributions have the same mass
and can differ by at most that mass on Boolean tests. The
honest overflow probability is at most 1/(1024 C)+2m 2^(p-r).
These suffice for the Q228 bounds eventually. The argument
uses the physical group interface of Q228 Section 3, not an
assertion about separately callable private encoders.

## 5. Physical price with different dictionaries in each group

The literal cap is Q228's poly(n) M/T global options and
poly(n) T group occurrences (poly(n) T^2 per subbank).
In particular P,Q and the coefficients of (231.4) are
group-specific. Use row actions repeated across the group for
all short fields. The panel and restoration scans cost
O(r M/W) global options up to polynomial factors. The rank
clear branch costs O(Rbase M/W+K) plus mode and verification
branches. These use fixed order and masked flags in full.
Projection does not allow dense group-dependent columns as
unpriced controls.

Let x,y be tail indices on the current tile and let c be
a fixed issued K-vector for that output row. Write D[x,y]
for the K-bit dictionary at an original coordinate. Then

    Dbar[x,y] c = D[x,y] c
      + sum_a P[x,a] D[a,y] c + sum_b D[x,b] c Q[b,y]
      + sum_(a,b) P[x,a] Q[b,y] D[a,b] c,                    (231.5)

where a,b run over the r head coordinates. Every D in this
expression is a **global** addressed control at a fixed
substitution for x or y, independent of the group. The
parity over K is performed before the P,Q multiplications.
P or Q at a specified head index costs at most m W global
options, via the (tile,x) or (tile,y) scan. Consequently a
parity costs at most poly(n) (r+1)^2(K+M/W) global choices.
The same statement holds on a specified strip or corner by
substitution. Disable the reduced calculation on the head
coordinates. No variable lookup of a D column is included.

More generally a degree-j multilinear contraction on j<=3
fixed addressed Dbar rows with an arbitrary issued K^j array
costs

    poly(n) (r+1)^(2j) (K^j+M/W)                              (231.6)

global options. Expand only the head indices and terms in
(231.5) first. For each fixed pattern evaluate the parity
of products of the old addressed D bits and the issued
coefficient entries. Then multiply once by the at most 2j
axis factors from P and Q. In particular there is no
K^j M/W term. Linear basis changes in the dictionary can
be folded privately into the issued coefficients when they
are computed from compared fields. A full projected group
selector Ubar may be taken as one actual group bit, while
its thin strips may also be taken by the cheaper axis scans.
For a *single* current Ubar bit used repeatedly, the branch
substitution of Q230 Section 5 still uses that bit once.

For example, even T^40 such degree-at-most-three contracted
terms, plus as many ordinary axis scans, fit the global cap:
r<=T^13, W>=T^1024 and K^3<=2^(3b/4+3). The group cap must
still be met separately. This covers the displayed strip
accesses in the marginal grid at its stated p<=T^4 sizes,
not arbitrary accesses to different full selectors. All
products are of bounded depth over parities, including the
selector gates. Thus the usual literal A5 conversion and
scalar exponent 2^(h-floor(b/65536)+o(n)) still apply.
Private generation is bounded poly(N) on every tape; use
the existing small-size conventions. Further transfers via
Q228 remain conditional and are not certified afresh here.

## 6. Available sparse tapes in the uniform-header variant

One may use the Q230 reserve and frame change on this task
with w=W-r. Here the direct full-rank panels [P | I_w] and
[Q ; I_w] never fail. Every packet has an always-active
lane whose chosen retained cell uses a nonempty parity on
each side of (231.1), at least delta and at most 1/2 for
the probability of one. Hence (230.6) holds unchanged; now
delta^2=T^(-12). The number of reserve tiles per block is
ceil((K+1)/w^2), so the failure bound still beats every
inverse polynomial in N. The reserve copies are independent
of the R tiles. The proof-only basis completion and inverse
dictionary order of Q230 Section 4 apply *before* Step 3
of Section 4 here. The panel P,Q on each R tile is public
in the smaller experiment. Section 5 implements projected
controls from that same pair. The complete comparison test
retains all sparse tapes; the active lists of the joint
algorithm can now use their sparse factors directly. At the
omitted position the list is the alternative as in Q230,
so no masked coin of the missing packet is required.
Section 1's bounds with an extra factor two of slack as in
Q230 suffice after the negligible reserve cost. This is a
new sufficient experiment, not a transfer of an unproved
comparison guarantee between tasks.

**First open operation.** Produce a whole-group output using
(231.1) with the stated comparison and utility. The new
freedom is to know the sparse preimages on the available
lists. The head contributions in (231.1) need not be sparse.
Low density of the original product alone is not a bound on
the error of a proposed reduced read or on publication gap.

## 7. A useful decomposition and checks

Write e=(a;u) and f=(b,v) with the heads first; absorb any
disabled columns into the corresponding left factors. Then

    (P a+u)(b Q+v) = P (a b) Q + P (a v) + (u b) Q + u v.

The linear-in-coefficients part consists of the first three
terms, leaving just the tail intersections u v. With all
2d input lanes the probability at any specified cell of an
intersection before cancellation is <=2d delta^2. By contrast
dropping the last three terms risks any nonzero tail on either
axis, at most 4d delta at a specified cell. These estimates
are before any placement-dependent choice of lanes. They
give no independent error law across addresses. [Q232](
line-syndromes.md) uses the **full** sparse products including
heads and exploits independence across packets at a fixed
cell, without an independence assumption across cells.

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_owned_errors.py

[Results](owned-errors-results.json). At r=3,p=2,w=2 there
were 42 good and 22 deficient heads, 672 equal fibers and
172032 projected identities. At r=1,w=2 there were 32768
strip entry identities and 131072 error-preserving restorations.
The single-lane decomposition was checked on 131072 settings
at r=w=2, half disabled. These finite computations use
exhaustive Boolean algebra, not tests of a decision premise.
[Internal audit](constructive-resume/owned-errors-audit.md)
confirmed the one-side use of the ordinary switch, availability,
and group-specific price through Section 6.
