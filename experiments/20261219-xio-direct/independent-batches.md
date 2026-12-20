# Q76. Limited private reuse on iid keys only

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md). This sharpens the private batch variant
of [Q75](open-cycle.md) Section 5. There are **no** common seeds
in the publisher task, **no** marginal promises, no prescribed
tape law, and no programmed public input. The publisher and
simulator can generate all outputs of one small batch arbitrarily
jointly. This permits testing private preprocessing ideas against
a substantially simpler goal. I have not implemented this issuer.

Two issues are separate. If the same other row occurs repeatedly,
its seeds can correlate the noise among different readings.
If every row has its own address interpretation, packing a bank
can require a different copy per row. We use groups and a schedule
in which two groups meet at most once. A reversible change of
address is charged once per group, **not** per bank. For that
reason the conclusion is a physical scalar control in
[the array handoff](binary-route/array.md), not literally SC's
original five-state instruction syntax.

## 1. Sufficient task

Use Q75's n,h,I,J,b=log2 J,M,delta, generator R with ordinary
gap eta, and

    H(x,y,r0,z) = (R(x)+R(y)) R(r0) + R(z).

All four seeds are independent. Fix constants

    0 <= alpha < lambda < 1/2,     r=2^floor(lambda b).

Take r **independent** four-seed tuples s_i and a uniform
independent target slot i*. Ask for two bounded poly(N) samplers:

* Real on all r keys publishes one bank and r legal programs,
  with arbitrary private randomness and correlations.
* Sim given i*, the **other r-1 keys** and only the M-bit table
  Y=H(s_i*) of the target produces a batch in the same format.
  Define Sim for every Y. Compare complete publications given
  all r original keys and i*, gap beta negligible in N at all
  enlarged nonuniform poly(N) sizes. This is just an average
  experiment. Real is **not given** i*. A single simulator on
  all r target tables would in particular suffice.

Require ordinary gain >=delta for the real response in slot i*
at a uniform independent address m, averaged over this experiment,
using sign A_m as in Q75. There is no separate accuracy requirement
for Sim. The comparison includes every published field; private
setup coins need not be disclosed or computed from the bank.

Use [packed controls](binary-route/public.md) Section 6 with
<=M^alpha 2^o(n) total options, summed over positions, for the
common batch bank. A fixed format can have in addition
<=M^omega 2^o(n) total **global** options for any fixed omega<1:
these include arbitrary literal address tests and public tables
fixed independently of any batch, its keys, and the sources.
Charge for every allowed option, not just ones selected at actual
slots. A single position may allow either category. Section 5
explains the different prices. No orientation or circuit role is
part of this task.

For example with only 2^o(n) batch options the required number
of uses can be any small fixed power of M up to rounding and
subpower factors. The exact local reader alone can have subpower
cost by [the selector proof](review-q9-q11/paired-audit.md)
Section 6 using (75.1) in place of its four-input operation.
This does not achieve the joint publication guarantee.

## 2. Response mean with all companions averaged

For any m and Y define f_m(Y) to be the mean sign in the chosen
slot of Sim with **fresh independent uniform other keys and a
uniform slot**, using Y in that slot. It can depend arbitrarily
on the entire table Y. Let g_m be the real gain at m averaged
over iid inputs and the uniform slot. For its singleton Walsh
coefficient,

    E_(uniform Y) f_m(Y) (-1)^Y_m >= g_m - 2(beta+eta).

Indeed use the known target tuple to score the full comparison,
then replace only its last R stream, which occurs now only in
the simulated table and score. Other keys in this experiment
were drawn independently. This bound is uniform by hardwiring m.
Estimate all g_m by independent real experiments including the
uniform slot as in Q74. Retain the same D, good except with
probability <=2 M exp(-100 n^2), with |D|>=delta M/8 and
singleton coefficient >=delta/8 on D eventually.

## 3. Scheduling the batches

Use Q75 with T even, V names, F=2 T V^2 and K trials exactly
as there. Let L=8 F K=2^o(n) be the number of physical calls
per row, numbered t=0,...,L-1 in a fixed public order. Set

    S=2^ceil(log2(r L)),      G=r S = 2^(2 lambda b+o(n)).

Eventually G divides I, since all are powers of two and lambda<1/2.
Write a row as (x,y,w), with 0<=x<r, 0<=y<S, 0<=w<I/G. Its
group is (x,y), the first log2 G row bits. Each group uses its
**own** independent public a,b, digit streams and q streams of
Q75, shared within a group but not between groups. The name map
and representative selection are hence different by group.
All private boundary bits and cycle seeds remain per row. D is
independent of everything here.

For fixed t,w and k modulo S, one batch has the r rows

    (x, k+t x mod S, w),        0<=x<r.

Apply an independent uniform cyclic shift of slot numbers to
each batch. These shifts are public. Use independent private
coins in different batches. Two distinct groups can never be
partners twice at two different t: they must have different x,
and the nonzero integer (t-t')(x-x') has magnitude <r L<=S.
In particular for a **fixed row** the companion groups over
all L calls are all distinct. We do not require disjointness
between the neighborhoods of two rows.

Every single batch has exactly the iid key law of Section 1.
For a public link the two public streams occur in just one
group of this batch, and for a private coordinate link the
two selected bits come from different independent boundaries.
The other two operands are the two distinct adjacent mask
variables. Schedule, slot assignment, source and branch specify
only which independent variables are used, not their values.
Do not condition on successfully finding representatives or
reading the correct bit.

## 4. Full comparison and accuracy

To change one row, switch its L batches successively to the
simulator of Section 1 with this row the target. For a single
step insert all supplied keys into the indicated draw variables.
Given the supplied target slot, choose the unique cyclic shift
that puts the row there. This is the right conditional context
because the shift is uniform and independent of the iid inputs.
Generate all remaining choices as before. In particular use
a supplied public seed **across its entire group**, including
other w, compute representatives downstream, and keep both
incidences of every mask. Other simulated batches get their
target tables from the completed data. No claim is made for
input keys conditioned on this extra context.

When all L are simulated, private target variables occur only
through the target H columns. Companion keys have no private
variable of the target. Replace its 5 T V + 8 F K private R
tables as in Q75. Thus the one-side cost is

    a_* = L beta + (5 T V + 8 F K) eta.

Conditional on actual public streams Q75's even-parity or
unrestricted law couples **all** target columns for equal
products at every m, including unguarded and unused positions.
This fixes all simulator inputs, other batches and all public
data. Reverse, with total raw comparison cost <=2 I a_*.
The argument needs no simulator for more than one designated
slot in a batch.

For accuracy transfer the event of wrong final answer at this
row only, with the same changes. Use just its own group data,
its slot readings and the known source. Ignore all other rows
and their representatives. Replace one public stream for every
q of this group at further cost F K eta: this restricted event
needs only its values. None of the companion slots in any
incident batch uses that group. Other applications of these
public seeds occur outside the event and can be omitted.

Here is the reason no marginal hypothesis is needed. Given the
target row data and its group streams, consider the incident
simulated batches, ignoring everything else. In each, every
companion key is formed from a different group, and **none of
these groups recurs in another such batch**. Their variables
are independent of the target data, and the companion tuples
are iid uniform over all L calls. The target slot numbers are
also independent uniform, since the shifts are fresh and the
ordered companion laws do not depend on them. Include no
conditioning on the companion groups' successful coverage,
nor on any publications from outside these batches. Thus given
the target H columns, the signs used in the score at m have
independent coins with the same means f_m of Section 2. This
statement concerns this row-only event after simulation. Real
slot marginals need not be independent, symmetric or computable
from a single key.

Now Q75 Section 3 applies verbatim to each trial, with the
eighth powers of the coefficients of this f_m. Across trials
use the independence after averaging the companions just proved.
One sufficient honest error bound, allowing a missing group
representative in any row, is

    rho <= 2 M exp(-100 n^2)
           + G [ (b+2)eta + J exp(-16 n^2) ]
           + I [ a_* + F K eta + 32 M T (31/32)^V + F M exp(-300 n^2) ].

The label, representative and score events are unioned, not
jointly conditioned. The constant b in this display counts digit
streams, not the second guard stream of Q75.

## 5. Physical packing with group-dependent addresses

We implement the bit as one specified 5-cycle on a disjoint
register of at least three wires, identity on zero, restoring
every selector wire. We can do this after **any** o(n) pins
of h selector bits by substituting them in this same published
data structure. No fresh issuance follows a pin. Use the dirty
bit, triple and Boolean rules of the array handoff Section 4.
Rows are the first h-b bits, columns the remaining b.

**First compile at a common physical address.** Suppose b' free
column bits remain after pins. Split the M addresses into
M/2^b'=2^o(n) chunks indexed by the high bits. For a fixed
chunk evaluate all programs and the whole Q75 decoder using
the same physical low b' bits. At one instruction position,
for each global option and each possible branch/permutation
combine a flag on all rows with the column flag of that option.
For each batch option do this only for rows selecting that
option in that batch. The row set can be arbitrary: enumerate
at most r points for a batch or I for a global option and
discard points inconsistent with pins. Each column flag costs
at most poly(n) J literal gates by its table. Each conjunction
can be formed by the constant-copy whole-product rule on a
fixed number of target points. For each row and column exactly
one selected alternative acts, so concatenation implements the
specified instruction on **all** target states. The order of
instructions remains fixed. This is packing by positions; one
does not run r independent full readers in every batch.

A public q table depends on the group, so use a separate
column table per group gated by the group test. Charge G J,
not J. The public gate schedule does not require the reader
to access any private seed. All V, K, T, L, flag copies and
the decoder expansion cost 2^o(n) factors as in Q75. The
fixed binary test of the A5 product is converted using the
[whole-product rule](binary-route/plain.md) Section 4.

**Then change the actual address.** For a group g let m_g(j)
be the representative of name j (undefined when missing).
For each chunk separately restrict to j consistent with any
column pins and assigned to this chunk by m_g. On this subset
of free bit strings, sending the free j bits to the low b'
bits of m_g(j) is injective: one position has just one name,
and the high chunk bits are fixed. Complete this partial
bijection of the b'-bit register to a permutation by matching
the unused elements in order. Record also the subset predicate
on the **original** free bits. These are functions only of
the published address data, pins and chunk, never the source.

Apply all these permutations on the free column register
controlled by their respective row groups (skip inconsistent
groups). Apply the common-address program, then undo the
permutations. The group conditions are disjoint after pins
since any remaining group must agree with the fixed row
bits. Each permutation on 2^b' points uses at most 2^b'-1
transpositions by cycles. For each transposition take a path
flipping one differing bit at a time and traverse the adjacent
swaps forward and back omitting the last swap on return.
Each adjacent swap is one multiply controlled flip, including
the group condition. Negative controls are NOT-conjugated;
the disjoint target provides a dirty spare which is always
restored by the array handoff's one-spare construction. Hence
this address operation costs poly(n) G J literal gates. It
does not need extra clean wires or an even permutation on
the free bits alone. With b'=0 the permutation is empty.

The conjugated product restores the original address. Gate
the **entire conjugated product** by the original subset
predicate, at constant-copy cost, then concatenate the chunks.
For the predicate, concatenate the disjoint group terms with
their J-entry tables. Missing names have default zero. No
point activates two chunks. This does not substitute a different
column table per group at every instruction: the permutation
is outside the entire fixed-chunk calculation.

Thus, also counting controls allowing global or batch options,
the literal price is at most

    2^o(n) [ (I+J) M^omega + (I/r) (r+J) M^alpha + G J ]
       <= 2^(h-tau b+o(n)),
    tau = min(1-omega, lambda-alpha, 1-2 lambda) > 0.

For subpower option counts, lambda=1/3 balances the last two
terms, giving tau=1/3. No branch copies depend exponentially
on the number of readers. Loops over tables and permutations
use bounded poly(N) resources.

## 6. Handoff

Check the raw data structure on all original unpinned addresses.
Use the known short direct scalar list instead on any error
and implement that list by the same controlled-cycle rules on
every later pin. This check is made only at the two real
endpoints, adding <=2 rho to the raw gap of Section 4. In
particular do not run a syntactic fallback inside the successive
changes of rows. The resulting object gives a scalar bit at
every input, uniform negligible-in-N gap between every pair
of equal shallow descriptions, and a deterministic procedure
for any subsequent placement, inverse, specialization or pin.
The placement procedure uses no private descriptions on the
normal branch; the fallback object includes the actual list.

In [the array handoff](binary-route/array.md) Section 3, replace
each SC list by this object. That proof uses equality of the
**functions** at its frontier switches, not the syntax of
individual scalar instructions. The same telescope (A2) holds
for entire objects. In Section 4 provide its controlled triples
by two renamings of the controlled cycle. A pin assignment there
has o(n) bits. Its temporary target may start arbitrarily; every
address permutation restores it before the controlled action
or after borrowing for the inverse address permutation. Thus
(A3) holds with any fixed 0<chi<tau/2 after the extra 2^o(n)
copies. No extra scalar calls, change of original arity or
blank workspace. Section 8 applies at that chi, including its
realized repair, and [the outer proof](review-q9-q11/outer.md)
uses this price and the same separate ordinary premises,
source length conventions, final common padding and finite
cases. All losses above are polynomial multipliers on negligible
gaps at enlarged nonuniform sizes polynomial in N. The full
word is compared with both unequal-length inputs allowed, and
polynomially many fresh calls by the usual telescope.

**First missing step.** Real and Sim of Section 1. Even a
procedure for a single privately preprocessed use would not
establish reuse on r iid keys. Conversely, neither response to
chosen keys nor a public setup secret is required here.
