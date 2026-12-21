# Q234. A linear record per input and a single record deletion

21 December 2026 on 146675c with direct drafts.
[Q228](selector-keys.md), [Q231](owned-errors.md),
[row flags](constructive-resume/owned-routing.md),
[Q232](line-syndromes.md), [Q233](flat-records.md).
**Conditional reduction, author proof.** This is an alternative
to the reserve construction, not a further change of its law.
There is no reserve, no projected dense dictionary, no hidden
local interpolator, no set of marked rows available to the
reader, and no need for the smaller issuer to know the noises.
The missing comparison now concerns one deleted linear record
in a redundant majority computation. No new assumption is used.

Keep B on every fixed polynomial source bound for positive
NOT/CNOT/Toffoli words (distinct wires, rightmost gate first).
N=2^n, bounded poly(N) generation, same n wires and exact same
function on every tape, fixed length Theta(N^(1-eps)), constant
eps>0. Compare all literal words given both spellings even at
unequal lengths, at nonuniform poly(N) tests and poly(N) fresh
calls with negligible gap in N. The constant budgets here
are before the signed base amplification, not the final gap.

## 1. Sufficient task without a hidden orientation

Use Q228's physical subbanks, each containing T groups of
l=T^2 actual packets. No extra pools are required. Use
M=m W^2 addresses, W>=T^1024, d=l Rbase<=T^3,
k=T^12, delta=T^(-6), and put p=k+d. Use only large n
here; parameters, finite prefixes and the ordinary binary
decision input are as in Q231. D is the original global
uniform M by K dictionary of the two incident edges.

In each tile take independent uniform P of shape W by p.
For each packet j independently sample the original Q160
linear seed z_j once, and on each tile independently take

    H_j : p by Rbase, uniform,
    B_j : Rbase by W, uniform before flags,
    e_j : W by Rbase, iid rate-delta.

Use the Q160 flags, absorbing them into rows of B_j; retain
its unmasked version in the test. The always-active lanes
have flag one. Set, tilewise,

    X_j = H_j B_j,       Y_j = D z_j + P X_j + e_j B_j.        (234.1)

The first term always refers to the current tile of one
global vector. The short record w_j consists just of z_j
and all X_j. Define the shared linear read

    L(w_j) = D z_j + P X_j.

It uses no switches, H_j, B_j or e_j as additional inputs.

The joint printer gets P,D, all l exact Y_j and all l
records in order in Real. In Delete at i it gets the same
data **except for w_i**, replaced by zero. No designation
need be disclosed to the smaller algorithm. The outer
simulation does know i. Require bounded total behavior
even on arbitrary supplied Y_i. It suffices to attain at
the enlarged polynomial sizes

* absolute Boolean gap <=1/(256 C), C=2^100, on the whole
  group publication, given D,P, all records, answers and
  every underlying tape including the one deleted;
* honest probability <=1/(1024 C) of >M/T errors in the
  indicated Y_i, using the original Q228 literal prices.

The desired comparison is between two calls of a procedure,
not between raw record arrays. It is not a proposed hardness
assumption. The complete answers can be held privately; the
full bank of l answers cannot simply be issued.

## 2. Actual implementation using the supplied spelling

Start directly on Q160's genuine bottom packets, with original
unmasked fair left and right factors A_j,B_j on all d lanes.
Moving a switch to its right row changes no product. On each
tile make a fresh fair G of shape W by k. On every available
packet take independent uniform S_j of shape k by Rbase and
independent iid rate-delta e_j. Fill the j block of W by d
matrix V by

    V_j = A_j + G S_j + e_j.

Use independent fair fills for the one missing block in
Delete. Choose independently a uniform invertible p by p
binary O and let I_j be the d by Rbase coordinate block for j.
Compute

    P = [G | V] O^(-1),     H_j = O [ S_j ; I_j ]              (234.2)

for available records only. Then P H_j + e_j = A_j.
Form the corresponding X_j, original z_j and available Y_j.
On the deleted packet use the supplied arbitrary Y_i and
a zero record, without using any H_i,B_i,e_i or z_i.
Call the new printer once on the group. The processor
does not output O or the mask generation coins. The
verification, exact corrections and clear fallback use
the actual original answers in Real as in Q228.

For O cap independent fair square matrix trials at n^2 per
tile. A single trial succeeds with probability
product_(j=1)^p (1-2^(-j))>=1/4. Use a fixed-layout clear
branch in Real and the usual dummy for a missing slot on
failure. Charge at most m(3/4)^(n^2) at either endpoint.
For lack of a good O no unbounded call is made.

## 3. Complete law on the two sides

Only in Delete on the genuine comparison tapes, replace
the fair missing fill by the true translated V_i using
independent S_i,e_i in the proof. The invoked algorithm
**still uses zero there**. For one column use the ordinary
W by k matrix as G and add the supplied original A column
to its response. Generate all other masked or fair-filled
lanes in the current hybrid; compute P using this actual V.
Nothing requires the unavailable challenge secret or error,
and the proof knows the full original A_i,B_i,z_i and
hence Y_i. As in Q231, conditional on global D all other
groups can be generated freshly. The Boolean cost over all
tiles is at most m Rbase eta, for the unconditioned ordinary
gap at these enlarged sizes. No law at a fixed ordinary
matrix is assumed.

Now both sides use full panels. Conditional on S,e and flags
the original independent uniform A translate to independent
uniform V, even for disabled lanes. Thus [G | V] is fair
independent of S,e,O, flags, D and the right factors.
Consequently P is fair independent of all those variables.
Even at fixed S the stacked p by d matrix [S ; I_d] is
full column rank. Multiplication by O takes it uniformly
to all full column rank p by d matrices (extend each frame
to a basis; the number of completions is constant). This
is the only place where a basis change is needed.

An iid p by d matrix lacks full rank with probability
<2^(d-p)=2^(-k), by taking the union over nonzero column
combinations. Thus the Section 1 unconditional H arrays
suffice with loss <=m 2^(-k) on each side. The postprocessor
of the Section 1 comparison uses A_j=P H_j+e_j for *every*
original raw left lane, the original B before flags, z_j
and the flags themselves. These are precisely the tapes
needed by the whole context, including aliases at the other
endpoint of each incident edge. Nothing outside the printer
uses S or O. The algorithm is invoked on a **single group**;
the other groups use the same D but independent private
bases. This is the Q228 Section 3 physical interface, not
a change to the higher stopped-call rules.

Before correction the comparison is therefore bounded by

    1/(256 C) + m Rbase eta + 2m (2^(-k)+(3/4)^(n^2)),

and the honest overflow by

    1/(1024 C) + m (2^(-k)+(3/4)^(n^2)).

This leaves room for the original Q228 comparison and
verification convention. The fresh basis work is private
bounded poly(N). The argument is for the original fair
packet law; using P from this construction at an unrelated
upper vertex is not justified.

## 4. A deletion does not change any vote for its own position

Use the Q233 prime partitions, s=4n^2+1. For a bucket B
take the common answer U_B=sum_(k in B) Y_k. At position j
in B make **one** vote

    V_(j,B) = U_B + L( sum_(k in B, k!=j) w_k ).               (234.3)

Pre-add the short records *privately* before issuing the
coefficients of this vote. In particular w_j itself is
absent from **every** vote for j. Issue all these coefficients,
the fixed common P,D and bucket bank, with majority per
position. This is the clear printer, not a protected one.

For a fixed (tile,x) call a lane active if its e bit is
one (even if its flag is off). On the entire array except
with probability at most

    m W (d delta)^(n+1) <= M T^(-3(n+1)) = 2^(-Omega(n^2)),    (234.4)

at most n lanes are active in every such row. Use the same
union bound as Q232, this time only on left bits. This is
a fact about all y positions in the tile at once. In
particular outside at most n labels Y_k=L(w_k) on that
row. Other than those labels each summand cancels exactly
from the vote. Each other label can affect at most n votes
for j. Hence at every address and slot at most n^2 votes
can be wrong. Even replacing any n records arbitrarily,
possibly selected after seeing the entire execution, raises
the bound only to 2n^2. The majority still gives **exactly**
Y_j at every address. No marks, noisy coins or corrections
are consulted by this decoder.

More precisely, under a single deletion at i, all short
coefficient records for votes at i stay literally fixed.
At another slot j only the votes in a bucket also containing
i change; there are at most n. The same record w_i is added
in each change. The constants U_B are unchanged and the
reader's public data are unchanged. This is not a bound on
the change of the joint publication. The list of slots is
long and a comparison cannot just ignore one vote per slot.

Equivalently, if L is extended to the full binary vector
space of records (no restrictions on rank), the desired
read is a majority of s **affine** evaluations in that
vector space, with a specified additive change on a small
subset of votes at each other slot. All labels, buckets and
incidences are fixed before the input is given. The law of
the changes is still that of (234.1); they are not independent
fresh coins at affected votes.

## 5. Price and first open operation

For each prime the U_B at the current slot is one of that
partition's group table entries. Use a fixed scan with the
membership bits. There are O(n^6) controls per group overall,
not per output row. Each vote also has a K-bit parity over
the shared D dictionary and p inner products between two
single-axis fields (one P bit and one coefficient bit per
term). Use the pre-added whole vote record at that slot
and prime by row actions, not a dynamic search for other
records. It uses poly(n) (K+p M/W) global alternatives.
Majority is implemented with polynomially many copies by
the Q232 Section 4 arithmetic. Include disabled branches,
the original clear real rows and the exact corrections.
Since p<=T^13, K<=2^(b/4+1) and W>=T^1024, the totals are
bounded by poly(n) M/T global, poly(n) per group and
poly(n) T^2 per subbank. This is the old scalar bound
2^(h-floor(b/65536)+o(n)). This version does not use a
second projection of D nor a product of two global headers.

**First open operation.** Give a short transformation of
this affine vote array with an actual whole-publication
comparison for the structured deletion. A transformation
may take the vote coefficients, P,D and U_B alone; the
more generous Section 1 inputs also suffice. Its final
utility and price must still be checked. The identity
of the decoder outputs, and even the literal invariance
at the designated slot, do not imply this statement. The
older signed and higher conditional transfers have not
been independently recertified here.

## 6. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_linear_deletion.py

[Results](linear-deletion-results.json). At k=1,d=2,p=3,W=2
the 168 invertible changes of basis give 2688 possible
panel-frame pairs with constant multiplicity 16, and 344064
raw-column identities. At eight labels with the direct
Q233 two-collision bound the test checks 75776 ordinary votes,
10952 altered reads, and 1088 literal coefficient comparisons
using formal independent basis records. This tests the finite
functional equalities and not any asymptotic price, decision
premise or security claim.
[Independent internal review](constructive-resume/linear-deletion-audit.md)
confirmed the transfer and the scope of the affine vote result.
