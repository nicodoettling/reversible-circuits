# Q162. Pay for constant accuracy only once

21 December 2026 on 146675c with the experiment delta.
[Q161](weak-pool.md), [Q160](fair-tiles.md), [absorption](
constructive-resume/absorbed-bottom.md), [cycle audit](
constructive-resume/rank-transfer.md), [signed proof](
constructive-resume/report.md) Sections 4-6. **Author conditional
transfer. No new assumption. No claim of an actual weak issuer.**

A small **constant** final fraction of wrong readings in each
child suffices. Repeat addresses *inside* the last seven-cycle,
not the signed simulator. The same seven publications serve
all the copies. This removes the growing repetition loss from
the comparison for constant correlation. There is also a variant
for a single directly accurate publication.

## 1. Sufficient input

The unchanged [contract](plan.md) is comparison B: for any fixed
polynomial length bound on positive NOT/CNOT/Toffoli words (n wires,
distinct wires within a gate, rightmost acts first), N=2^n, exact
same permutation on every tape, same n wires, bounded poly(N)
generation, common length Theta(N^(1-eps)). Give both equivalent
inputs including unequal lengths, complete words and public data
to nonuniform poly(N) tests with poly(N) fresh calls. Require
negligible gap in N.

Use Q161 Section 1 with the following changes **only for the last
cycle**. Let M denote the original frame length and

    R = least power of two >= n^2,      M1 = R M.

The law (161.1), with the same W,T,k_b,h0 and R2, has M1 rather
than M entries, i.e. R times as many tiles. Keep the same sizes
of the factor lists *per tile*. Ask for one actual issuer
satisfying the same joint comparison and the same calibrated
mean (161.2) with this address count. The following bounds suffice:

    T^(-1/4096) <= mu <= 1,      beta <= mu^2/(2^18 C),
    C=2^100,                      L=ceil(1024/mu^2).            (162.1)

Use an explicit computable lower bound for mu with L computable
in polynomial time. Charge <=poly(n) M1/sqrt(T) global options
and <=poly(n) T^(1/4) controls per group, with the same simultaneous
layout and public setup requirements as Q161. This is a task for
a positive constructive proof. For example, an expected absolute
correlation 1/100 would now need only a constant comparison gap,
albeit a very small one. A proof only for a special M not allowing
this polynomial enlargement is not invoked here.

Alternatively, directly supply a positive bottom issuer with:

* A program for every row in the I-row call, reading tables of
  size M1. On **every Real tape** each row has at most M1/1024
  wrong cells, checked at generation if necessary.
* The joint Boolean comparison, including the actual inputs for
  the test, with Sim getting the target through its value only,
  of size <=1/(16 C) at all enlarged polynomial test sizes.
  Simulation on arbitrary tables is positive and total. The
  bounds are per designated comparison, not conditioned on the
  random edge matrices.
* The required independence interface: the issuer on a vertex
  uses only that vertex's marginal inputs, public size parameters
  and its own coins, not the repetition shifts, the incoming
  dictionary, or another vertex's data.
* The physical budgets below or smaller. Use arbitrary label
  lookups by fixed shared control tables, before restricting
  them to final column representatives.

This direct version needs no pooling or comparison assumption
beyond a **proof** of the displayed issuer properties.

## 2. Obtaining the bottom interface from (162.1)

Apply Q161 Sections 2-5, with M1 and L as here. Retain the
smaller actual dimension k_*=k_b/B and group size t=T/B.
The ordinary last-cycle decision input has **M1 samples** at
that dimension and genuine rate 1/sqrt(k_*). This is still
polynomial in the dimension. The Q160 forward distribution
bound still sums to negligible over M1/W^2 tiles. None of the
other edge or frame dimensions change. The Q161 pooling proof
only needs an iid block law and transitive address translation,
so it is unchanged with the extra log2 R address bits.

Omit the list of final errors. Verify each row on the full M1
addresses. If its errors exceed M1/1024, use the actual clear
branch in Real, the same for every available row in Sim, and
a fixed dummy on designated overflow in Sim. Charge the
designated Real overflow, by (161.7), at most

    1024 [4/(B mu^2) + exp(-L mu^2/8)]
       <= o(1) + 1024 exp(-128).

Since L beta <=1025/(2^18 C) and 1024 exp(-128)<1/(128 C),
the total is eventually <1/(16 C). There is no I multiplier
on this price. For the honest law the per-row error cap is
now deterministic. The point of the clear fallback is to
force this cap without conditioning the comparison on any
reported success. The **child is not exact**; exactness will
be restored at its parent.

## 3. Modify the last cycle, not its parents

Use the second option in [the absorbed argument](
constructive-resume/absorbed-bottom.md). At the entrance to the
last cycle, on each row the true parent target has the form

    Z = G y + F(u,v),                                         (162.2)

where G is the shared M by d dictionary, d<=2^(b/5+o(n)),
and F is the tilewise bilinear product of inner width R2.
In particular d<=k_* eventually. The following procedure is
pointwise in **all** prescribed inputs to this last cycle.

Draw R fresh independent uniform binary address shifts a_j and
define the linear map E on M-cell tables by

    (E Z)(j,x) = Z(x XOR a_j).                                 (162.3)

Use the same E across the I rows. Each shifted copy is a tile
permutation and separate row and column permutations within
tiles. Thus E F(u,v) is again exactly the tile product with
repeated, permuted **input factors**, at unchanged per-tile
rank. Set the incoming dictionary to E G padded to k_* columns;
there is no concatenation of R dictionaries along their width.
Use (D1) conditional on E G and repeat nothing else: sample
fresh linear sharing coefficients independently for **each**
expanded factor entry, including corresponding positions in
different copies. The only repeated part is the constant term.
Use the private column shares and new ports of Q160 with M1
addresses and (D2). At each vertex run the new positive child
once on this expanded batch. Its actual target is the table
of its own shares and port contributions, not a repetition
of an old child target. On all tapes the XOR of those seven
true tables is E Z. This follows from degree two on the
punctured three-cube and the two color sums exactly as in
(160.4). The trilinear port terms cancel in pairs.

For any one vertex the **entire input batch** has its original
iid marginal conditional on the parent and every a_j: the
two incident matrices are uniform independent, the private
translated columns are uniform independent conditional on the
translation shares, every factor evaluation is independent
uniform over the expanded coordinates, and the two incident
edge tables use independent fresh factors. This means the
vertex's full error set at each row is independent of all a_j
at fixed parent. It need not be uniform over addresses. It is
crucial not to supply E, E G or the shifts to that issuer,
even through a choice of its control order. Use the original
expanded order for every child. We do not assert joint
independence of two neighbors, nor of all seven error sets
from the shifts.

## 4. Honest decoding and exactness

For each original address x take strict majority over j of the
seven-way XOR of the reported bits at (j,x XOR a_j). For fixed
parent, fixed vertex, fixed row and fixed x, condition **only**
on that vertex's error set A. Let e_j count its marks in copy j.
The indicators of a mark at (j,x XOR a_j) are now independent
Bernoulli variables with probabilities e_j/M. Their total mean
is at most R/1024 since sum_j e_j<=M1/1024. This holds even
if some entire copies are bad. By the moment at log 2,

    Pr[marks >= R/16 | A]
       <= 2^(-R/16) product_j (1+e_j/M)
       <= exp(-R/32).                                        (162.4)

This bound is uniform in A. Remove the conditioning and union
bound over vertices. Unless some vertex crosses this threshold,
at most 7R/16<R/2 copies have any error. The majority therefore
returns Z(x), independently of cancellation of errors within a
copy. Finally take a union bound over all addresses and rows:

    rho = 7 I M exp(-R/32) = 2^(-Omega(n^2)).                 (162.5)

There is no independence requirement across cells, rows or
vertices. With R=1 this estimate is not useful. If all errors
are in the very same copies for all vertices it remains valid.

Verify the entire parent program against (162.2) on every row,
address and state. On failure issue a common-format clear parent
program directly from the actual parent inputs, with fixed
disabled fields and flag conventions. It evaluates G y by
shared matrix columns and F by the two factor scans. On every
tape this is exact, with no increase of physical wires. For
comparison first replace the verified honest channel by the
always-unverified channel with its fixed nonfallback format.
At every parent input the change in bounded [-1,1] expectation
is <=2 rho. The proof-only simulator never has to produce that
clear parent with a missing target. The parent test already
provides the right place for the exhaustive verification.
There is no collection of 2^R signed branches.

## 5. Signed comparison and dependency boundary

Apply the two-hole proof on this single expanded seven-cycle.
For an arbitrary **original length** target Y requested in
the parent simulator, encode its dummy-side shift as

    E(Y+Z_dummy).

Here Z_dummy is the dummy target's unexpanded value, zero for
the zero factors and zero coefficient column. The response
uses the same majority layout as the honest construction, with
no verification and the disabled clear fields. The three
terms with holes 0, 2 and {0,2} are otherwise unchanged.

* **One- and two-vertex stops.** Sample E first. Conditional on
  E, (D1) on the four incident matrices of two nonneighbors
  is iid uniform. The two evaluations of the three-variable
  sharing of an entry are independent; complete the other
  evaluations from them at the actual repeated constant.
  The port completions copy the supplied full private factor
  tapes, not just their values, with the appropriate translation
  on the other end. Thus the enlarged challenges are independent
  with the required marginal input distributions even including
  all rows. One vertex works the same way. All other generation
  and subsequent deterministic layout are inside the test.
* **Completed terms.** At most two neighbors are exposed. The
  joint exposure uses at most one uniform translation share
  from an internal edge, and remains independent of the target
  parent for fixed G,E. Unexposed target ports are used only
  through their actual table arguments. The ordinary changes
  use a full M1-sample response once for each surviving tree
  edge and its translated alias, as in Q160 with (D1) completed
  conditional on that inserted matrix and E G. Uniform tree
  strings give the uniform split on **all M1 coordinates**
  subject only to the XOR constraint E Y plus exposed tables.
  No claim of independence of the repeated coordinates of E Y
  is made. It is the same total at every hole choice. The
  decoding with the same E and any retained flags is now common
  postprocessing. It does not have to be linear.
* **Honest comparison and budgets.** The bottom b0 is at most
  2/(16 C) by the full Boolean estimate, with the usable
  arbitrary-table positive bound one. The proof of the first
  signed comparison for the unverified channel is unchanged:
  at most C(b0^2+sigma+(1+A0)^7 eta), A0=1. Add 2 rho to the
  genuine estimate at this first step. For example take
  a_j=2^(-2^j)/(2C); choose sigma<=a1/(8C) within a factor
  two. The ordinary term can be charged a1/8 and 2 rho another
  a1/8 eventually, while C b0^2<=a1/2. This stays below a1.
  The arbitrary-table estimate does not need the honest
  fallback. The honest channel is exact from this height on.
  Thus the earlier recurrence with unexpanded parent inputs
  applies at every later height. The list length at step one
  is still at most three, and the original polynomial test
  enlargement and N^40 list budget are not exponentiated by R.

This invokes the separate signed-product estimate, frame,
array and outer transfers of the linked work, including their
own ordinary terms and assumptions. It is not a new verification
of all those transfers. No argument about security of a
particular K is hidden in the recurrence.

## 6. Size

The child-majority count in Q161 Section 6 costs O(L^256)
copies. Under (162.1), L<=1025 T^(1/2048) so this is at most
a constant times T^(1/8). All literals for the R decodings
and their final majority add only poly(n). At the scalar
level precompose every original child control lookup with
x -> (j,x XOR a_j) in the private generation step before
restricting to offsets and name representatives. For each
j this gives a usual M-address control. The same address map
is used across all I rows. Keep all row flags, selections
and alternatives. The arrays of *shared* matrix columns and
controls cost R copies, not a row-specific fresh M1-cell
lookup. E and the trial permutations are polynomial-bit
descriptions; no dense M by M linear map is emitted.

The clear unexpanded parent uses <=poly(n)(d+M R2/W)
global options. The child clear cost is at most poly(n)
times k_*+M1(R2+h0)/W. Including the shifted trials and
all tests, a conservative upper bound for global options is
poly(n) M/T^(3/8) and per group poly(n) T^(3/8).
Indeed k_b<=2^(b/4) and W grows at least as T^1024.
Since t>=T^(3/4), this fits even (161.8). Use that weaker
bound and Q161's conditional xi=1/(32*65536) and
eps=xi/[144(8+xi)], with the unchanged finite-prefix, positive
padding and fresh-call conditions. Computation times remain
bounded poly(N) for any fixed source polynomial.

**Verdict.** At most a constant comparison cost relative to
the square of expected alignment is enough at this new
M1-sized law. With the direct variant, constant child table
error already suffices without requiring exact child correction.
Both still need a genuine short publication with a joint
comparison. Unrestricted B is open.
