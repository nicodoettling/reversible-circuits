# Team B: direct indistinguishability for reversible descriptions

Read the [shared contract](README.md) first. This is a proposed five-hour
research goal for four total Astra 6.3 Ultra agents. No launch authorization.

**Goal.** Produce exact n-wire randomized NCT descriptions of fixed public
length below the truth table, computationally indistinguishable for every
pair of equivalent short input circuits. No uniformity over all words is
required. Do not assume a bridge sampler or access to Team A. Seek a
positive construction under an independently formulated assumption; give
a concrete conditional compiler theorem if the Boolean ingredient is open.
Assuming general iO and padding its output is not the research goal.

## Coordinator: compose the theorem, not just the algorithms

Freeze epsilon and all security/size budgets for the first attempt.
Maintain a theorem for general R and a separately labeled theorem for
the restricted class below. Fit the workers' interfaces together: public
predicate list, exact Boolean representation, literal ancilla-free compiler,
fixed length, and full-output proof for equivalent pairs. Charge every
parameter-dependent loss. If the theorem depends on a primitive, state
exactly what the primitive must do and which part has a verified source.
Choose the extension offering the largest increase in expressiveness per
unit of output exponent. Do not let a general survey replace that extension.

## B1: make the intermediate *functions* semantic

Start with x of h=n-b bits and y of b>=3 bits. Promise only that the
permutation of R has the form

    R(x,y) = (x, pi_x(y)),    pi_x even on the Y=2^b target states.

R may change x internally; it need not supply a decomposition, an oracle
for a chosen labeling or a proof of equivalence. First take b of order
log n. Then budget b=floor(alpha n) for a positive constant alpha. The
family can move every input; it nonetheless preserves a partition. Do not
call it universal.

**Starting construction to prove or improve.** For symbolic x, evaluate R
at all Y possible y values in a Boolean circuit. Deterministically decompose
that permutation in a public order into even generators, e.g. 3-cycles.
Use a bounded list of positions, and for each position and each possible
generator form a Boolean predicate on x saying that this generator is used
there. Permit an unused position. Give explicit reversible execution order.
Use public topology or padding to equalize Boolean circuit sizes.
For equivalent R0,R1 the corresponding predicates must compute identical
functions, not necessarily have identical code. Show why the list length,
syntax and any side data disclose no choice made from the source spelling.

Bound the number J of predicates, each input size, circuit size H and depth
as functions of s,n,Y. Require constructive uniform bounds, not a lookup
table of length 2^h per predicate. Try to replace the one-hot list by a
fixed switch network with a provable size saving. Price every switch in
the B2 model. Give a clean semantic condition under which no description
of R besides the randomized Boolean outputs is retained.

## B2: turn a public Boolean output into in-place NCT gates

Specify the weakest useful interface with B3. A concrete first case is a
perfectly correct Boolean output that can be converted publicly to a list
of instructions, each reading one selector bit and applying one of two
even permutations on five designated target values. Its **whole product**
must be the identity for false and a prescribed 5-cycle for true. Checking
one designated start state is insufficient. Work out the conversion to a
specified 3-cycle, or use a decomposition into 5-cycles directly.
The target y is arbitrary data, never a clean program counter.

Prove how to implement each instruction on exactly n wires. For example,
first synthesize a constant permutation of b bits or a permutation of
b+1 bits controlled by one selector. Prove parity, a constructive bound
in Y and restoration of all other inputs. No gate may contain the original
source circuit as an opaque parameter. Confirm product order, arbitrary
initial values of every working bit and absence of garbage on the entire
domain. Give a small worked example and exhaustive tests on b=3 with
at least one selector and a nontrivial endpoint.

[Barrington's width-five construction](https://people.cs.umass.edu/~barring/publications/bwbp.pdf)
is a starting point for a fan-in-two Boolean circuit of bounded depth.
Verify the exact five-cycle version, uniform compilation and depth cost.
A length factor 4^depth requires a numerical depth budget. An arbitrary
efficient evaluator is not necessarily shallow. Seek an additional compilation
route with better size or depth dependence. If clean work bits are used as
a comparison, specify the enlarged domain and keep that result secondary.

**Second target: remove the even-slice restriction.** The parity bit
p(x) of pi_x has even total weight for an even whole permutation. Split
off a fixed transposition raised to p(x), leaving even slices. Explore
writing the odd slices as the boundary of edges of the selector cube.
On an edge, two copies of that transposition together form an even
permutation on y and the varying selector bit. Can the resulting edge
predicates be computed from the common permutation in small Boolean
circuits? A spanning tree proves existence, not a size bound. Account for
the cost of parity sums over subtrees. Try a balanced split and quantify
its overhead.

## B3: obtain a computational comparison with actual parameters

First derive a modular theorem. Given an algorithm turning two equivalent
equal-size Boolean descriptions of the B1 type into indistinguishable,
exact outputs usable by B2, give the security of the whole randomized
representation for q calls. Draw fresh coins per occurrence. Treat the
remaining outputs and both source circuits as side information; prove
the hybrid budget for the chosen observer model. If the reduction uses
nonuniform fixing, say so. Include all visible lengths, the public padding
rule, and any shared setup. Give results for concrete functions of N, not
just the phrase "subexponential security."

Write out and optimize the inequalities. For example, with J invocations,
compiled instruction count B per predicate, cost C gates per instruction
and fixed overhead F, show when

    J B C + F <= L - 4,        q J delta <= desired advantage,

with delta the one-use bound at the **required** test size. Include
costs of the construction and of compiling the Boolean challenge inside
the proof. The first inequality reserves enough space for exact padding.
Prove it at one numerical choice of b, epsilon and independent security
parameter, or state the first unsatisfied inequality. An uncompiled
polynomial-size Boolean circuit is not an n-wire word.

Then pursue a positive instantiation or a weaker sufficient primitive.
Compare a Boolean obfuscator with explicitly bounded evaluator depth,
a group-program interface, and a special class of semantic predicates
admitting short representations. Verify any cited theorem's actual
hypotheses and losses. Do not assume a hidden template, an uncharged
evaluator, xiO for general reversible circuits, or the desired conclusion
under another name. Mark logical benchmarks separately from reductions to
established assumptions. If only a canonical restricted example works, use
it to verify the compiler, then pursue the computational extension.

## Stretch target for all three owners: general R

[Soeken, Abdessaied and Drechsler, Theorem 1 and Corollary 1](https://arxiv.org/pdf/1407.5878#page=3)
give a useful starting point for decomposition into single-target updates.
The control functions can have truth-table size. Investigate recursively
making a selected block invariant by canonical input and output switches,
then applying the controlled-permutation procedure. Can the controls be
represented and evaluated from short R with a constant saving in the
exponent? Count both the descriptions of the controls and the cost of
their implementation. Look for an intermediate class defined by the
permutation alone, e.g. bounded component sizes of the routing graphs,
if the general result remains out of reach.

A different control case is a public sequence of distinct target wires
each updated only once. The intermediate values must be final values on
the processed wires and original values elsewhere. Determine when this
gives equal control functions for equivalent descriptions, and whether
those controls can be extracted from unrestricted R. Do not give the
observer a factorization promise absent from the theorem statement.

## Review and completion

B2 reviews B1's orientation, uniformity and size; B3 reviews B2's entire
permutation and padding proof; B1 reviews B3's side information and
quantifiers. The coordinator independently recalculates both budgets
and verifies the smallest examples, including two distinct descriptions
of the same permutation. Evidence from examples establishes correctness
only on those examples, not indistinguishability.

Deliver one end-to-end parameterized compiler theorem or the exact
unsupplied interface, a restricted construction with worked example,
a table of assumptions and costs, and the strongest justified extension.
The result must say whether the labels are merely indistinguishable for
equivalent inputs or actually distributed like uniform endpoint bridges.
Never promote the former to the latter without a separate proof.
