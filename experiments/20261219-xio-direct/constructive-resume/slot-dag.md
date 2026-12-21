# Q182 audit and reversible conditional graph reader

Role 2 on 146675c with direct drafts.
[Checkpoint](slot-checkpoint.md), [Q182](../phase-labels.md),
[Q121](../universal-graph.md), [Q130](../formula-products.md),
[Q24](../orbit-copies.md), [contract](../plan.md).
**No blocking issue in Q182 Sections 3-5.** Below is also an
unconditional different use of the slot: an additive compiler
for branching computations with shared tails, including a
counter implementation not requiring initialized wires on
other slots. [Slot fitting](slot-fitting.md) addresses actual
question tables. I have not established general coverage.

Use the December B contract: for each fixed polynomial source
bound on n wires, positive distinct-wire NOT/CNOT/Toffoli,
unordered controls, rightmost first in products, N=2^n, bounded
poly(N) generation, same permutation everywhere on every tape,
same wires, common length Theta(N^(1-eps)), constant eps>0.
Compare the entire words and public data given both equivalent
descriptions even at unequal lengths, uniformly at nonuniform
poly(N) size and poly(N) fresh calls with negligible-in-N gap.
Use Q121 Sections 1-4's actual law and direct conditional printer,
not an oracle for the answer in the physical computation.

## 1. Audit of Q182 Sections 3 and 5

Write k=floor(n/3), H=2^k, m the number of classes after
identification. Constants cover m=1, including all ties. For
m>=2 each outstanding pair has its own summand whose two
possible contributions to the difference are separated by
>=1/3 on the circle. The open radius-1/6 arc about zero
cannot contain both. Thus the failure probability for a
specific pair in p independent sums is <=2^-p; independence
between different pairs is unnecessary. The union bound with
p=n^2+2k+2 suffices.

For the deterministic version, J=binom(m,2)>0. In the
cosine potential the own free factor has absolute value
|cos(pi x)|<=1/2 for circular distance of x at least 1/3.
Fixing a bit using approximate means of the two branches
loses at most twice the approximation error relative to
the smaller exact mean, hence at most 1/(16J) relative
to the old mean. With the stated approximations the
telescoping product error is at most
(1+1/(256 J^2))^J /(256J)<1/(32J).
Exact rational sums of polynomially many factors remain
polynomial-bit: each product uses the sum of factor bit
lengths, and common denominators for the average can
likewise be bounded by summing bit lengths. The elementary
integral and Taylor bounds permit rational approximation
to this precision in poly(N) work even with J exponential
in n. No equality oracle on real cosines is needed.

After a full choice the mean is <=1/2+1/16<5/8. If an
outstanding fraction r stays unseparated, the mean is at
least (3/4)r-(1-r), giving r<=13/14. For p=32(k+1),
2^(2k)(13/14)^p<1 since log(14/13)>=1/14 and
32/14>2 log 2, using natural logs. Separation testing
itself is exact on rational differences. Early termination
can use the original p in the choice of Q.

For Q>=1024p(w Hcol+1), Hcol bounding column entries,
delta=w Hcol/Q. The rounding error is measured on the
circle; 1/16+2 delta<1/12 even at the deterministic
threshold. Two points from the same class may straddle
a boundary, including the wrap at zero. The 16 closed
danger arcs have at most 16(2 delta Q+2) offsets on
the denominator grid, so their probability is <=1/p.
The entry offset is common to the class, and the bound
still holds after fixing all earlier offsets. Count prefixes
**with** their class for this expectation. A dangerous
class can at most double its current count; a safe class
cannot split any prefix. Thus some offset increases the
count by a factor at most 1+1/p, and the scan finds it.
The count starts at m, not one, and is <3m throughout.
At the end no two classes share a string. There is no
requirement that a class give just one string. In the
application split into signed bit columns first (negative
weights can carry fixed signs); Q is then poly(N) and the
classes used for the price must be those for that layout.

## 2. Audit of the physical slot

At Q121's boundary put b=floor(floor(alpha n/10000)/16)
and z=n-b or n-b-1. In linear coordinates there are k input
bits u, s=z-k slot bits i and n-z pile bits. The extraction
of u is reversible since the retained literal i includes
the Toeplitz tail. The chart and coordinate conventions of
the earlier transfer must be used on both sides. A response
which only needs u has exactly the required marginal on
uniform (u,unused). The common unused-input shift has no
role in its Boolean value.

On the specified slot, entry NOTs turn the known pattern
into zeros. For a fixed next nibble each observed prefix
name maps to a unique next name, and deleting the nibble
proves injectivity. This is a partial permutation **for
that nibble**, not a reversible simultaneous erasure of
the nibble. Completing the injection by ordered unused
names is legitimate. Keep the high nibble until after
the controlled name permutation. An inverse phase pass
uses only u and restored scratch, so it remains valid
for a changed prefix. The final answer toggle uses the
names of all observed strings. At most 16 times 2^c
transpositions per step suffice, where c=ceil(log2(3m)).
Each adjacent step of a transposition path is a controlled
flip; walk out and reverse all but the last step. A spare
outside the controls and target is available, even if the
completed name permutation is odd on its register. Q24
requires this spare; no single transposition localized to
all n bits is asserted.

For a=log2 Q, a constant addition can be implemented by the
stated high-to-low suffix increments. The lower bits in
each test have not yet been modified in that increment.
The formula routine of Q130 sends a destination to its XOR
with the formula times a separate bank bit and restores
the latter on all inputs. On the specified slot set that
bank bit to one, use the result to control additions, and
reverse before resetting it. Signed contributions are
ordinary constants modulo Q. Durations and repetitions
are additive in the column-bit programs. Off the specified
slot these operations need only compose to a permutation.

For clarity, let Zc denote the whole reversible computation,
including the entry NOTs. Borrowing pile bits inside Zc
is harmless **only** when the net effect is a permutation
of (u,i) independent of the pile and the pile is restored.
Use an extra slot spare if desired. Define A by running
Zc, applying the answer-controlled local pile cycle, then
running its inverse computation. Equivalently, on each
address A acts on the pile by a bit-dependent fixed cycle
and fixes that address. This statement holds for every
initial i. It would be insufficient to check A on the
initialized slot alone. Let B apply the second cycle on
i=i0. Then A B A^(-1) B^(-1) fixes all other slots, and
on i0 gives the desired gated triple: (123)(345)(123)^(-1)
equals (145), whose product with (354) is (143). Relabel
the five distinct pile strings in the requisite orientation.
There are eventually at least eight pile strings. The
answer-controlled cycle can use controls on the answer and
pile alone, independent of other address bits; likewise the
second cycle can act on the subregister of slot and pile.
Use Q24's sparse even rule on the relevant subregister, or
its spare-bit expansions with spares restored. The other
cycle must be gated on the **original** slot. Invert the
public coordinate change after localization. This gives
identity on the entire complement and fixes all pile labels
not in the requested triple, including at a false answer.

For (182.6), a,c <=(1-alpha-beta)k+O(log n), with beta
Q182's exponent slack, not Q121's score. Since
s>=2k-b-1 and b<=alpha n/160000, room remains for the
constant bank of Q130, answer and spares. For fixed eta>0
the p passes, inverse passes and commutator leave the price
poly_eta(n)(m+sum S_l^(1+eta)) below
2^floor((1-alpha)k) eventually. Here use a fixed rational
eta (or a smaller fixed rational exponent in Q130).
The class rule gives (182.4) exactly; it does not prove
that this score is large on the Q121 distribution. I
used the earlier Q121 transfer, not an independent audit
of its whole decoder and sweep.

## 3. Additive conditional paths

There is no need to have a prefix code or an injective
transition at each node. Here is a different sufficient
representation. Provide a finite rooted acyclic deterministic
branch graph. Each outgoing edge has a predicate of u; at a
nonsink exactly one is true on each reached question input.
Sinks carry answer bits. Multiple edges and merged suffixes
are allowed. Charge a bit routine for each edge, and use
only the charged predicates at evaluation. Put

    p_v = number of syntactic root-to-v paths,  p_root=1,
    P   = sum of p_v at sinks,   l=ceil(log2 P).

Remove unreachable graph vertices using graph edges alone.
Count even incompatible paths in this definition; no
multiplicative estimate on their actual frequency is used.
One can also first delete edges that are never used by a
real u, by full simulation. It suffices that

    l + workspace for one predicate + O(1) <= s.               (S1)

There is an exact Q121 direct conditional printer of price

    poly(n)(#vertices + #edges)
            + O(1) sum_e cost(predicate_e),                    (S2)

where predicate cost includes reversible preparation on clean
slot bits with unpreparation, and this calculation need only
give the correct answer at entry i0. For supplied formulas
use Q130's cost and constant scratch. For an explicit bit table
on d specified question bits use <=poly(n) 2^d gates. A
predicate may itself use a slot routine within (S1); keep the
outer counter untouched, and count the inverse pass. Zero
counter bits suffice when P=1. The proof covers exponential
graphs within the stated work and wire caps.

**Reversible routing.** Use an l-bit rank initially zero.
At a frontier, give each waiting vertex a consecutive interval
of ranks, one unit per path reaching it so far. Live units
count *all prefixes on the frontier*, including those waiting
at sinks. The initial interval is [0,1). The total live
count is at most P: each prefix can be extended to a full
path and no two frontier prefixes extend to the same full
path. Process vertices once in a fixed topological order.
When v is processed all its incoming prefixes are present
and its interval length is p_v.

For d outgoing edges bring (d-1)p_v unused ranks immediately
after that interval, by a rotation moving the unused block
past later live intervals. The count bound holds since the
new frontier includes every extension by one edge. The d
equal adjacent blocks are now ready for disjoint routing.
For each nonfirst edge, conditionally on its predicate swap
its block with block one, keeping the offset in the block.
At a reached v the input rank moves from block one to the
unique correct block. An input waiting elsewhere cannot be
in any of these d blocks; its future answer is independent
of these predicate values. No rank test is needed in the
predicate preparation. The unused copies need no prescribed
meaning. Assign each resulting block to its edge's destination.
Move that block next to the destination's waiting interval
by one rotation past the intervening blocks, coalescing
without forgetting any offsets. One may keep unprocessed
outgoing blocks distinct until their turn. Each edge needs
at most a constant number of rotations even when the new
order crosses many other waiting intervals. The compiler
tracks the deterministic list of blocks; no lists on wires.

An adjacent interval rotation uses three interval reversals.
On [a,b) reverse x to a+b-1-x, leaving all other indices
alone. Prepare its membership bit, use bitwise complement
and a constant addition mod 2^l under that bit, then clear
membership by the same test since the set is invariant.
Comparison with a constant is a disjoint list of O(l)
prefix tests, each available via Q24. For a conditional
rotation use the edge bit as an additional control and
restore it. A swap of equal nonadjacent blocks on A|B|C
can be made by reversing each of A,B,C and then the whole
interval, leaving B in place. Empty and full intervals
have the evident conventions. These operations cost poly(n)
with constant additional clean bits and a restored spare;
their implementations are still permutations on dirty
inputs. The sink answer toggles the designated bit using
one interval test per accepting sink. The entire graph
computation is then localized as in Section 2. This proves
(S1)-(S2).

In particular, a graph of binary tests with any-path depth
<=s-O(1) meets the path count when the tests need constant
scratch. More generally the log is of the number of paths,
not the sum of the bit lengths of node identifiers along
the path. Thus downstream visits do not multiply their
price by their number of predecessors. In a block decision
graph consuming successive chunks of the k input bits once,
there are at most 2^k full paths even if every chunk-to-node
map is many-to-one.

**Conditional changes of the remaining argument.** A useful
extension during each outgoing block move is to apply a
prescribed reversible transformation of the unconsumed u
bits controlled by membership in that block. It can depend
on the source node and on the chosen edge, with the original
spent bits left untouched. Similarly one may toggle a sign
accumulator there. Do this **after** the predicate routine is
unprepared and before joining the block to its destination.
Compute membership and clear by the unchanged rank. This
costs the controlled transforms once each, not once per path
entering the node. In particular affine invertible maps cost
poly(n), by elimination and one more control. If several
nodes have been assigned ranks in a future interval, keep
a particular edge's block separate until this operation.
Although u itself can now move during Zc, the localization
proof used only restoration after Zc, the gated pile action,
and the reverse of Zc. It is unchanged. This extension is
used for the learned readers in the companion note.

All compiler manipulations of intervals, path counts, ties
and graph simulation are deterministic and bounded poly(N)
with explicit polynomial input caps. The construction is
conditional on the fixed slot, never on a clean pile.
