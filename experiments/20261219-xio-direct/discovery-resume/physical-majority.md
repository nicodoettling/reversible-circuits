# Near-linear physical majority, returning a five-state action

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](majority-checkpoint.md), [Q161](../weak-pool.md)
Section 6, [five-state rules](../constructive-resume/report.md)
Section 7, [array handoff](../binary-route/array.md) Sections 3-4.
**Proved arithmetic and implementation lemma.** This does not
give the missing weak issuer. Products act rightmost first.

## 1. Interface

Suppose L>=1 Boolean votes on the same address are supplied
as literal A5 programs of costs s_i. Each consists of constants
or choices by an address bit, with a fixed test of its product.
For costs before the address flags are expanded, keep the same
global and batch options with their separate counts. Use the
existing constant-copy test on each operand, so its output is
a fixed 5-cycle on a true vote and identity otherwise, on
**all** five states. Include 1 in the cost for constants.
The following computes strict majority, ties false, exactly.

* With O(log(L+2)) labels temporarily, it outputs a single
  specified 5-cycle or identity on five designated labels and
  fixes **every other label**. Every instruction is a renamed
  A5 instruction on five of the larger alphabet, with the
  complementary labels fixed. The total price is

      (log(L+2))^O(1) sum_i (s_i+1).                           (M1)

  This estimate applies separately to the option types,
  charging constants in the global schedule.
* For the actual positive NCT implementation, use any available
  target of at least three bits. If necessary temporarily
  borrow O(log log(L+2)) unpinned address bits. No known
  initial state is needed. The bits are restored and the
  indicated five-state action on the original target is
  exact. The NCT bound is (M1) times poly(n), using no wires
  beyond that target and the address. It holds for arbitrary
  prior substitutions that leave this many address bits.
  At h>=n/4 with O(1) pins and L<=poly(N) there is ample room.

This is a physical replacement for a five-state **output**,
not a claim of intermediate width five. Retain the extended
word as a macro until outer substitutions and target choices
are known. Section 5 explains the scope. A separate literal
width-five bound is given in [this note](literal-majority.md).

## 2. A small counter with no initial-state requirement

For any q>=2 reserve q distinct points c_0,...,c_(q-1),
five external labels a,b,c,d,e and a spare pair p,p'.
Write rho for the cyclic increment of the q points, paired
with (p p') if q is even. This is an even permutation. To
apply rho conditional on a vote costs O(q) copies of the
vote: decompose into O(q) transpositions, pair consecutive
ones and replace each pair by at most two triples. Equal
transpositions cancel, overlapping ones give a triple, and
(a b)(c d)=(a c b)(a c d) for distinct labels. A triple is
two renamed 5-cycles, for example

    (a b c) = (a c b d e)(a c e d b).

Rename the entire supplied program into those five labels
for either cycle. All such embeddings fix the complement;
inverses and odd relabelings of the alphabet are harmless.
No new evaluation or sampling of the vote occurs.

Let P be the product over votes of these conditional
increments. If their integer sum is s, P takes c_0 to
c_(s mod q), fixes the five external labels, and preserves
the spare pair as a set. For the residue r form

    A = P (a c_0)(p p') P^(-1),     B = (c_r b c).

Then A=(a c_(s mod q))(p p'). When s is not r modulo q,
A and B have disjoint support. At equality the commutator is

    A B A^(-1) B^(-1) = (a b c)(c_r c b) = (a b c_r).

Conjugate the **whole** word by a fixed relabeling sending
c_r to the desired third output label. This is a true triple
test with identity elsewhere, including on all extra points.
Two renamed copies give any specified 5-cycle test on the
five external labels, e.g.
(a b c d e)=(a b c)(c d e). In particular all residue tests
can now share and reuse one alphabet. No initial value of
a counter wire was assumed, and no register containing the
residue remains to be cleared. Cost per test is
O(q sum_i(s_i+1)). This also works for q=2.

## 3. Small moduli suffice

Set a0=4 ceil(log2(L+1)). Take the largest power q<=a0
of each prime <=a0. These moduli are pairwise coprime
and their product Q is lcm(1,...,a0). For each prime,
the valuation of binom(a0,j) is the sum over powers p^t
of

    floor(a0/p^t)-floor(j/p^t)-floor((a0-j)/p^t),

by counting factors in the factorials. Each term is zero
or one and vanishes past a0. Thus **each** binomial
coefficient divides Q, and

    Q >= 2^a0/(a0+1) > L.

For the last inequality, with u=ceil(log2(L+1))>=1,
2^(3u)>4u+1. Also log2 Q<=a0 log2 a0. Trial division
and elementary integer arithmetic construct the whole
modulus list in poly(a0) time. There is no asymptotic
prime-distribution input.

For every q,r precompute w_(q,r) in [0,Q) equal to r
modulo q and zero at the other moduli, by multiplying
Q/q by its inverse modulo q and by r, then reducing.
Let T_(q,r) be the test in Section 2. The ordinary sum

    H0 = sum_(q,r) w_(q,r) T_(q,r)

has H0=s modulo Q, and 0<=H0<a0 Q since just one r
is selected per modulus. As 0<=s<=L<Q, strict majority
is the OR over 0<=j<a0 of the intervals

    j Q + floor(L/2)+1 <= H0 < (j+1) Q.                        (M2)

This is exact even at a tie and when all votes are one.

There are <=a0^2 summands of O(a0 log(a0+1)) bits.
Use bitwise carry-save triples to reduce their number
to two in O(log(a0+1)) bounded fan-in Boolean depth,
allowing enough guard bits even for the sum of all
unselected weights. At each bit of the last addition
the incoming carry is the OR over earlier generators
of that generator AND all intervening propagates;
balanced trees compute these simultaneously. Constant
comparisons use the first differing bit with a prefix
equality, also in parallel. Including (M2) this uses
O(log(a0+1)) depth. Expanding one output by the fixed
A5 NOT and commutator AND rules now uses only
poly(a0) copies of the residue programs. Those outputs
all fix the complement of the five labels, so the
same is true at every completed Boolean gate. This
proves (M1). A single vote may of course be passed
through unchanged.

## 4. Paying for the labels on the same n wires

Let the final target have d0>=3 bits and a prescribed
ordered set of five distinct target points. For a common
alphabet of size a0+7 take

    k=max(0,ceil(log2(a0+7))-d0)

further free address bits. Enumerate their 2^k=O(a0+1)
assignments u. In a copy for u substitute those bits
as constants in **all** instructions. Embed the five
output labels into the five requested points with
selector u, then embed the rest injectively at any
unused points of the d0+k bit space. The additional
points can have other selector values. Extend each
instruction by identity outside its five acting labels.
Only unborrowed bits are now used for the choices.

For fixed remaining address, this whole copy acts
only on the five requested points at u, fixing every
other extended state, even those used as workspace
inside that copy. Thus the completed copies have
disjoint possible supports and their product realizes
the correct action for every original address, including
the selected bits, with those bits restored. One must
not gate individual counter steps by the current
borrowed bits. Charge the full 2^k replication.

For an unconditional instruction decompose its even
permutation into constantly many triples. For a
one-bit choice, on the d0+k bits **plus that bit**
use the even action restricted to each bit value.
It is a constant number of triples again. Each such
triple has the poly(n) positive same-wire NCT
implementation of [array Section 4](../binary-route/array.md):
affinely move the three points to all ones and two
different single-bit neighbors, put their differences
in opposite halves and commutate the two flips each
controlled on the opposite half. The two supports
intersect only at all ones. Either half supplies the
dirty bits for the other's multi-control ladder.
Small halves with <=2 controls need just a literal
flip; reverse the commutator for the other orientation.
Undo the affine changes. All choices restore the
selecting bit. This accounts for every instruction
on the original n wires.

## 5. Where to substitute

At Q161 first keep the calibrated votes with their
existing setup, external terms and corrections in the
stated order (the final repair uses the eventual majority).
Expand each vote's control flags into literal lists as
in [two holes Section 7](../constructive-resume/report.md).
The macro uses precisely the same copies of the same
flags under fixed inversions and renamings. In particular
its cost is additive in the expanded vote costs times
polylog(L+2); it does not multiply the size of one
vote by the size of another. Batch flags remain batch
flags; transformations of points are fixed syntax.
When the counts use uniform option bounds per vote,
replace the majority multiplier by

    L (log(L+2))^O(1).

The word has the required five-state semantics before
the next Boolean operation, including when a vote is
wrong. One can compose such macros by identity
extension, inverse, relabeling and concatenation with
ordinary five-state lists. Substitutions of input bits
act on the individual instructions. All work labels
can be reused **between** consecutive completed macros.
In particular in the array handoff the scalar lists
are used for controlled triples. Keep the macro until
the array entry's pins and the desired target triple
are fixed; use the two renamed controlled cycles there
and expand as in Section 4. The array comparison uses
the entire supplied scalar objects including the
macro internals; no intermediate counter state is an
input to the comparison. A proof requiring a syntactic
width-five scalar list must explicitly allow this
extension or use the literal alternative. This is
not a rewrite of every intermediate letter into an
action on the original five points alone.

The circuit skeleton, pin choices, inversions, copies
and padding are bounded deterministic postprocessing.
One joint draw of L votes suffices, not new independent
votes per copy or per residue. In particular this
replacement does not multiply the L vote changes in
the comparison by the number of copies. It changes no
majority, tie, overflow, or verification event. It
adds no address variable to the problem and makes no
assertion about the other hypotheses in the transfer.
