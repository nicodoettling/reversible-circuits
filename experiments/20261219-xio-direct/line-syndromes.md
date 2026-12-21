# Q232. Exact addressed readings by line sums, with no interpolator

21 December 2026 on 146675c with direct drafts.
[Q231](owned-errors.md) including Section 6, [uniform headers](
uniform-headers.md), [fair-case grid](discovery-resume/grid-headers.md),
[marginal construction](discovery-resume/marginal-grid.md).
**Forward construction and conditional transfer, author proof.**
This removes *all* the local random interpolation matrices
in the grid construction, not just one bank of filters. The
read now needs a majority. The outstanding task is to publish
that nonlinear read with agreement. The raw sums are not
claimed to have this property. No new assumption is used.

The contract remains comparison B on positive n-wire
NOT/CNOT/Toffoli words (distinct wires, rightmost gate first)
for every fixed polynomial source bound, N=2^n, bounded
poly(N) generation, exact same-wire action on every tape,
one length Theta(N^(1-eps)), constant eps>0, complete-word
indistinguishability for any equivalent inputs even of unequal
lengths given both spellings, nonuniform poly(N) tests and
poly(N) fresh calls, with negligible gap in N. The constant
bounds below are intermediate targets only.

## 1. Sparse full tables before any projections

Use the Q231 uniform-header experiment with l=T^2 physical
slots. On the nonreserve tiles each actual packet j defines
the unprojected W by W table

    X_j = e_j diag(flags_j) f_j.

Let X_* be the XOR for all l extra packets. Let C0 be the
XOR for the first l-1 extras. These extras can be made
available at both procedures. The common adjustment C0 can
be held by the wrapper, using its thin factors. Write pi for
the Q231 tile projections. In Q230 add pi(C0) to all requested
answers, obtaining the adjusted Y_j. The input before a change
has headers h_j and

    Y_j=E h_j + pi(X_j).                                      (232.1)

At position i the alternative is h'_i and
X'_i=X_*+sum_(j!=i) X_j; leave all other entries unchanged.
The new array and header at i use only the supplied alternative
and companions. This is precisely Q230's adjusted second list.
On complete comparison tapes set

    u=h_i+h'_i,      Z=X_*+sum_j X_j,         E u=pi(Z).       (232.2)

The algorithm is not given u or Z. Its input consists only of
the side of the change in use and the common data. In particular
the notation X'_i=X_i+Z is for reasoning about both sides,
not an operation at the missing packet. All operations on
tables and headers are binary.

At any fixed cell of any nonreserve *full* tile there are at
most 2d independent lane products before switches. Each is
one with probability delta^2=T^(-12). Thus except with
probability at most

    M (2d delta^2)^(n+1) <= M (2 T^(-9))^(n+1)
                            = 2^(-Omega(n^2)),                (232.3)

there are at most n nonzero lanes simultaneously at **every**
such cell, by a subset union bound. Matching the constants
uses b>=n/8 and log2 T=floor(b/65536); this is asymptotic,
not a small-parameter estimate. The union counts head cells
as well. No independence across addresses is used. On this
event each l-bit vector of the X_j values has weight at most n.
The active alternative toggles just one bit or none.

## 2. A small fixed set of linear sums

Label the l slots by (a,b') in {0,...,T-1}^2, writing b for b'
below. Use ordinary **integer** slopes z=0,...,4n. At each
slope include the lines

    L_(z,c) = {(a,b): b+z a=c},    0<=c<=(1+z)(T-1).

This is at most O(n^2 T) lines, including any empty ones.
A position has one line through it per slope. Any two distinct
positions share at most one such line: if the first coordinates
differ then the equality determines z uniquely over the
rationals, and if they agree the second coordinates differ.
No modular arithmetic on the labels is intended.

For each line use its common table Y_L=sum_(j in L) Y_j.
On the active input keep only the following private records:

    a_L = sum_(j in L) h_j,
    b_L = head(sum_(j in L) X_j),                              (232.4)

using active alternatives in both expressions. The operation
head keeps the union of the first r rows and first r columns
in each tile, storing the corner once. The records may be
computed from the available sparse tapes. They contain no
local interpolation data. On full comparison tapes the change
is precisely the **same translation**

    (a_L,b_L) -> (a_L+u, b_L+head(Z))                           (232.5)

on just the 4n+1 lines through i. This is a fixed list of
linear measurements, not the original packet tapes.

For a line and a full address read X_L=sum_(j in L) X_j
as follows. At head addresses use b_L. In the tail use

    X_L[x,y] = Y_L[x,y] + E[x,y] a_L
               + P[x,:] b_L[head,y] + b_L[x,head] Q[:,y]
               + P[x,:] b_L[head,head] Q[:,y].                (232.6)

Indeed expanding pi(X_L) gives exactly this expression with
the tail moved across the equality. The addresses on Y,E
are the reduced ones in that tile. This step is **linear**
in the private records including the head values.

At a position take the majority of its 4n+1 incident line
answers at the requested full cell. This recovers its bit
for any active vector of weight at most 2n. At most 2n other
nonzero positions can change one of those votes, since each
can change at most one. This is a cellwise calculation with
the **supplied** line data, not a way of learning unavailable
inputs. It holds concurrently on all cells on (232.3) even
if the proof formally toggles any <=n slots by Z and their
headers by u. The latter observation is not permission to
compute Z at a missing input.

## 3. Output, restoration, and the precise missing comparison

Let F_j denote the recovered full table at position j. For
the explicit forward printer, publish (232.4) and all the
Y_L including a fixed empty convention. The reduced read
is pi(F_j) plus a single restoration in im E. On the good
event Y_j+pi(F_j) is in im E by (232.1) on **either** side.
To use the same rule even after a later randomization, use
the fixed section which takes the first independent columns
of E and their first independent rows, assigning all other
coefficients zero. The restoration is that section on the
difference. Only evaluate the section for actual supplied
output differences, using common data. The coefficient is
computed from Y_j and the issued function, not by exposing
the original h_j as a separate auxiliary opening. There is
no claim that it hides the representation in this clear
printer.

More precisely fix once for all a deterministic projection
Q_E onto a complement of im E by the same section. It suffices
to construct a joint printer from **just** (232.4), the public
E,P,Q, the common Y tables and the layout, with

* whole-publication Boolean gap <=1/(1024 C) under (232.5)
  with the complete original joint context, C=2^100, and
* honest failure probability <=1/(4096 C) for the normalized
  equality Q_E pi(F_j)=Q_E Y_j at the designation, where
  F now denotes the output used before restoration. An
  arbitrary read giving the normalized result directly
  also suffices.

The new printer need not expose the linear records and may
compute on them jointly. Verification, common restoration
and a fixed dummy at designation failure are postprocessing
on the genuine comparison. In Real the Q228 exact fallback
uses the actual packet; switching its convention costs at
most the honest failure probability. Non-designated actual
packets are available on both sides. Off-law calls are total
by zero/default output on any failed fit. The negligible
cost (232.3), if needed for the utility proof, and the Q230
and Q231 setup costs fit the slack eventually. The preexisting
outer dependencies have not been independently certified here.

This formulation separates the difficulty from finding local
extensions: on every simultaneous translation of <=n slots
in the proof the **normalized nonlinear output** stays literally
constant. The problem is to realize that invariance on the
*description*. In particular it is invalid to pretend that
the majority is linear in (232.4) or to print its inputs
under the name of its output.

## 4. Literal price of the forward printer

Let r<=T^13 be the Q231 head size. All private dense work is
bounded poly(N), including verification on every address.
There is no table with a key per line *and* per output slot.

* For each slope scan the common Y_L controls in that
  slope's bank with the fixed row membership bits. Over all
  slopes there are O(n^2 T) such controls. A line index for a
  given slot and slope is known ahead of time; the appropriate
  short header and head bits are supplied by row actions. They
  may be duplicated across slots in the same line.
* In E a_L use (230.3) to precompose with J on the issued
  header, then (231.5) on the first K bits. The remaining
  selector is one group occurrence. Restore in the same
  way. For the other terms of (232.6) each fixed head index
  or pair of indices uses a constant number of axis or tile
  scans. A tail read at one slope thus needs at most
  poly(n) (r+1)^2(K+M/W) global alternatives plus the
  line-bank and selector charges.
* Majority of 4n+1 bits has polynomial copying cost. Sum with
  three-to-two binary adders at constant depth per layer and
  O(log n) layers, finish two O(log n)-bit words by a ripple
  sum and compare with 2n. Even after unfolding, bounded
  fan-in depth O(log n) costs poly(n) in the five-state
  conversion of Q228. The already charged large parities
  inside the votes are leaves of this calculation, not
  logarithmic-depth expansions per parity.
* To project the recovered full table, the output head strips
  themselves can be compiled off line by applying majority
  to the issued head records. This is postprocessing; no
  private choices or true packet strips are needed. Their
  contribution to pi(F_j) uses only short scans. There is
  just **one tail cell** per projected cell, so no r^2 fold
  replication of the full Y_L controls is required. The same
  bound applies if the head majorities are evaluated within
  the strips. The final restoration and C0 adjustment add
  just the old Q230 and Q231 prices.

In total, including the parent corrections and clears, this
fits poly(n) M/T global options and poly(n) T per group;
the raw full-size banks occupy O(n^2 T M) bits per group
of T^2 slots. The scalar price remains at most
2^(h-floor(b/65536)+o(n)). There is no assumption of a
fast compiler on the public Y's alone. The field count is for
the clear issuer. A hidden implementation must still count
its actual publication.

## 5. Checks and first gap

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_line_syndromes.py

[Results](line-syndromes-results.json). The finite grids
(side, sparsity bound)=(3,1),(4,2),(5,2) give 17839 decoded
vectors of weights up through twice the bound, and 125145
ordered pairs of starting vectors and allowed changes.
The single-head, single-tail calculation checks all 4096
address restorations, 1024 with a changed parity. These are
functional identities, not security tests.

**First gap.** Implement the normalized majority read on the
two supplied linear records of (232.5) with a proof comparing
the entire printed object. The simultaneous identity of the
values needs only the sparsity event; no private G from one
list must be modified into another G. But a monomial expansion
of a majority in the header coordinates has not been priced.
The poly(n) forward cost is not a bound for that expansion.
