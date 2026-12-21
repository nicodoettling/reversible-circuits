# Q228. One quadratic message and one selected key per address

21 December 2026 on 146675c with direct drafts. [Contract](plan.md),
[Q159](balanced-quotient.md) Sections 1,3,
[Q160](fair-tiles.md) Sections 3,4, [cycle and price](
constructive-resume/bilinear-bottom.md) Sections 4-7,
[absorption](constructive-resume/absorbed-bottom.md) Sections 1-3.
**Proved reduction at author scope. The small publisher is missing.**
This is an alternative to Q224, not a way of supposing a
functional-encryption oracle, a new assumption or a claim that a
particular published FE scheme meets these quantitative requirements.

B requires any fixed polynomial bound on n-wire positive NOT, CNOT
and two-control Toffoli (distinct wires, rightmost gate first).
N=2^n, bounded poly(N) generation, same wires and exact permutation
on every tape, one length Theta(N^(1-eps)), constant eps>0.
Negligible-in-N gap on the whole word for every equivalent pair
even with unequal lengths, given both spellings, nonuniform poly(N)
tests and poly(N) fresh calls. The reduction uses the actual input
packets. No circuit is sought from its table.

## 1. A fixed format with no orbit or interpolation requirement

Retain the Q160 absorption dimensions, in particular

    n/4 <= h <= n-3, b=ceil(h/2), M=2^(b+o(n)),
    I=2^floor(h/2), J=2^b, W=2^floor(b/64), m=M/W^2,
    T=2^floor(b/65536), k_b=2^(2 floor(b/8)), K=2 k_b,
    h0=n^2, Rbase=R2+2h0, R2 as in Q159 Section 1.

Change ONLY the partition and extra packet count within one
subbank. Use r=T^3 physical rows, **l=T^2** actual rows per group,
g=T groups. Work eventually at T>=2. Use the same powers of two
and real finite conventions as Q159. Set d=l Rbase; eventually
d<=T^3. Public D has M rows and K columns and is shared by the
invocation. A coordinate j=(t,x,y) asks one of TWO binary questions

    Q_(j,hbit)(A,B,z,sigma)
       = A_t[x,:] B_t[:,y] + D[j,:] z + hbit sigma.             (228.1)

Here A_t is W by d, B_t is d by W, z has K bits and sigma is
one bit shared across all addresses. Everything is over F2.
The two possible functions differ only by that bit. There is no
private corner or moving inverse in this computation.

A packet concatenates its original factors and two Q160 port
pairs. Absorb each port switch into its left column, putting
a zero column when off. Keep the original coin tapes outside
the message, including the disabled columns; no independence
assertion about the resulting masked columns. Concatenate l
packet pairs on their rank axis and XOR their linear seeds.
Write x(L)=(A,B,z) and V(L) for this concatenation and the XOR
of the l full answer tables. Then on **every** tape

    Q_(j,0)(x(L),sigma) = V(L)[j].

The secret input size is 2 M d/W + K + 1 <= M/T^2 eventually.
This is not a bound on a ciphertext for an arbitrary scheme.

## 2. Exactly one changed message

Here is a sufficient *algorithmic task* in place of Q160 Section 4.
Use a bounded offline setup, a row encoder and an addressed binary
reader. Private master data need not be issued. For each group
setup takes D and a selector U of M bits. It publishes allowed
common data, in particular only the needed material for
Q_(j,U[j]), not a key for both variants. An encoder using the
private state takes x(L),sigma. Its output together with the
published data should read the selected questions. Use independent
setup coins between groups and fresh encoder coins within a
group. Setup may be joint in all selected questions; independent
key coins, public encryption and simulation security are not
required. Inputs to the setup and encoder need not be hidden
from the comparison test.

Draw D uniformly and two independent ordered lists L0,L1 of l
honest Q160 packets, conditional on D. Set

    U = V(L0)+V(L1).

Publish the setup and change just one encoding between

    (x(L0),0)                    and                 (x(L1),1).  (228.2)

All M selected answers coincide, exactly. Give the test the
two original lists, including every randomness field, D and U.
It also receives the following l-1 messages under the same setup.
Distinguish a slot i among the actual rows. Interpret L0 as
l-1 extra packets followed by actual i, and L1 as the other
actual packets in fixed slot order followed by one extra. For
each other actual k issue (first l-1 extras followed by actual k,0)
using x on the indicated list. These companions are ordered and
all their inputs are known. Any public encryption with fresh
coins can instead regenerate them in the reduction. With private
encryption **these exact companions count**; it suffices to
compare against this fixed list, not arbitrary chosen messages.
No comparison conditional on a particular generated key is needed.

It suffices at the enlarged nonuniform sizes in Q159 to attain

* absolute Boolean gap <=1/(128 C) on (228.2) with the full
  publication above, C=2^100;
* probability <=1/(512 C) of more than M/T wrong addresses
  on the honest side of (228.2) for the indicated row.

Bounds for each i suffice; a uniform physical designation suffices
with the public random permutation of slots as in Q159's enlarged
experiment. The simulation side has **no independent utility
requirement**. There is no per-row sum of these constant bounds.

## 3. Transfer including exceptional cases

Use l-1 extra packets in one pool and one in the other, sampled
fresh as in Q159. Supply the first pool XOR U0 and selector U
equal to the XOR of all 2l answers as common group tables.
All actual rows in Real use the first list in (228.2) with their
own packet last. Add U0 to each read; the result is its own
packet answer, subject only to reader errors. No global section
on D and no conversion data are needed.

For the designated row in Sim compute U using the given arbitrary
answer in place of its missing packet. Use its second list and
sigma=1. The setup needs only D,U. No other encoder uses that
packet. This produces a bounded output even for an arbitrary
supplied answer. The functional identity by itself is claimed
only on the genuine experiment. In particular Real never
computes a second representation of an unknown answer.

On a genuine comparison the two ordered lists are independent
conditional on D and include **all** the group's packet tapes.
Consequently U0, all other input data, all other subbanks and
groups, and the final compiler of the literal instructions can
be generated given the comparison data. The l-1 companion
encodings in that same group are already present. Conditional
on D the other groups are independently generable, and D
itself is kept in the averaged experiment. This is the reason
why charging a single changed message is legitimate even with
a private master. No independence of the *printed* group
outputs is used.

Generate the same canonical correction lists as Q159 on up
to M/T differences after U0 is added. Real enables its clear
actual packet read at overflow. In Sim use fixed dummy fields
at the designated slot on overflow. With the dummy convention
on both sides this is one common postprocessing using the
given tables. Changing the Real convention only costs the
honest probability of designated overflow. Other real
fallbacks are available on both sides. Thus the total Boolean
cost at this interface is <=1/(128 C)+1/(512 C)<1/(16 C),
with exact Real reads on all tapes. The two selector strings
may coincide with zero, a switch may be off or a rank may
drop: no conditioning or inversion at these cases. No
claim at T=1 is needed for the eventual saving.

## 4. Literal costs and a sufficient key layout

Require a fixed addressed program using <=poly(n) M/T global
options, and <=poly(n) T **per group** batch options, including
copies and intermediate gates. This gives <=poly(n) T^2
per subbank just as before. In particular a public data vector
of length T at each address in **each group** is allowed;
the previous O(1) bound per group would have lost this factor.
Private setup and encoding work may be any fixed polynomial
in N. There is no public key-size charge for fields never
read or printed. A public key needed for proof-side
regeneration must actually be available there.

An explicit sufficient layout: each row supplies a header of
<=K T^4 bits, one row and one column record of <=T^4 bits per
(t,x) and (t,y), and a tile record of <=T^4 bits per t. The
group supplies at most T bits per address. The reader can
take a fixed-depth formula of AND, NOT, XOR on addressed
values, with unbounded parity but binary AND, using at most
poly(n) T occurrences of the group-addressed bits, at most
poly(n) T^8 occurrences of the row/column and tile bits, and
at most poly(n) (K^3+T^8) occurrences of global header
and D bits. All bounds are total after unfolding. Only the
number of AND/NOT layers must be constant when parity runs
are flattened. The names of the addressed controls in the schedule
are fixed. A data-dependent choice among D columns, for example,
requires a charged selector. Rendering must be public processing
of the compared outputs and shared fields, not another call using
the private master. This is one sufficient layout, not a necessity.

Indeed each row/column record bit costs M/W options when
selected, each tile bit m, each header bit and D entry one
at its named coordinate. Each group bit costs one batch
option per group. Use Q160's same address representatives,
the A5 parity and product realization in bilinear bottom
Section 7, and include repeated copies. The global amount is

    poly(n) [ T^8 M/W + K^3 + T^8 + M/T ] <= poly(n) M/T

including corrections and the clear one-packet fallback because
W>=T^1024 and K^3<=2^(3b/4+O(1)). The batch amount includes
U0,U as well. If a reader has deeper arithmetic it must prove
the actual unfolded cost separately. A short ciphertext plus
an unpriced decoder does not meet the task.

Consequently the scalar price stays

    2^o(n) [(I+J) M/T + (I/r)(r+J) T^2]
              <= 2^(h-floor(b/65536)+o(n)).

This application changes no higher ordinary inputs, stopped
exposure sets, tree switches or frame laws of Q160. The same
conditional xi and eps as in its Section 4 would follow after
the existing signed and outer transfers. This does not certify
that full stack independently.

## 5. What remains

Construct the bounded encoder, selected-address data and
decoder of Sections 2-4 with their comparison **proved**.
This is a fixed quadratic calculation, not a request for
arbitrary functions, adaptive key queries, simulation, or
an assumption on an issuer. Even a treatment of (228.2)
on only these correlated lists suffices. A construction
using the two possible questions must respect which one
is actually published in each location. A general public
quadratic secret-key scheme is not invoked here. Neither
the clear quadratic formula nor an algorithm which prints
sigma directly proves any agreement.

## 6. Alternative: one anchor and no selector in the message

Write f_j(x)=Q_(j,0)(x,0). For U nonzero choose the first p
with U[p]=1. For U zero choose any fixed p, e.g. the first
address. In a variant without a private selector wire the only
two possible functions at j are

    f_j(x),       f_j(x)+f_p(x).

Select according to U[j]. These are still homogeneous quadratic
plus linear, now on the original raw payloads only. For the two
lists the difference of the selected answers is

    U[j] + U[j] U[p] = 0

including U=0. Only x(L) is encoded; one can use this variant
without a special zero/one distinction in the encoder. Give the
reader one additional ordinary row bit a_i, equal to the p-th
bit of its desired answer *before* adding U0. Both procedures
compute this as (actual supplied answer + U0)[p]. It does not
come from evaluating the encoded list in Sim. Add U[j] a_i
and U0[j] to the anchored read. On a genuine designated switch
this exactly restores f_j(x(L0)) and then its actual row value.
The extra bit, p and this processing are common given the two
lists. The same utility, fallback and comparison argument holds.

Equivalently, if using a method for (228.1), the anchored
encoding is allowed to set sigma=f_p(x) locally, provided its
comparison covers these new sigma values. A proof only for
literal 0 versus 1 in (228.2) with the old companion bits
does not by itself prove the anchored comparison. A key
construction doing arithmetic with the anchor inside its
decoder must still charge it in Section 4. In particular
one cannot implicitly insert K group-specific D[p,:]
bits at every address as free data.

## 7. Dependency and reproduction notes

Two neighboring references do not provide premises for this
reduction. [Gay, abstract, p. 1](https://eprint.iacr.org/2016/1106.pdf#page=1)
uses pairings. [Cini, Lai, Unal and Woo, abstract, p. 1](
https://opencryptology.org/2026/1977.pdf#page=1) use a new
tensor hint assumption for higher degrees. Neither is used.
The restricted task above needs an actual construction from
eligible inputs or unconditional reasoning. No hardness
assessment is part of this comparison.

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_selector_keys.py

[Results](selector-keys-results.json). The direct and folded
products agree at all 8,192 checked entries (4,096 switched
off). With l=4, every assignment of eight two-bit answers
and every designation gives 262,144 comparisons, of which
65,536 have U=0. Both the explicit selector and the anchor
conversions were checked on every assignment. The sample sizes
are for Boolean algebra, not an assertion that the asymptotic
prices hold at T=2. The [independent internal review](
constructive-resume/selector-audit.md) checks Sections 1-4,
including the companion and alias requirements. The alternative
in Section 6 is an author argument.
