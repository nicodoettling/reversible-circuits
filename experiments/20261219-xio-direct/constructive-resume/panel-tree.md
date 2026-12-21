# A constructive issuer for panels by directed cuts

Role 2, 146675c with direct drafts. [Assembly](slice-assembly.md),
[checkpoint](slice-assembly-checkpoint.md), [contract](../plan.md).
**Table-only construction and a restricted coverage theorem.**
The procedure runs on every endpoint. It needs no weak learner,
private shear, cryptographic premise, or supplied tree. I do
not have the error bound on arbitrary endpoints.

Use the actual surviving contexts of each switch separately,
*before* any rounding to J-subsets. A point z is its m=n-r
context bits with label f(z) (the bit to XOR), r=3 or 4.
Use all the parameters of the assembly, in particular

    B=2^floor(3n/4), J=2^floor(23n/32),
    d=floor(21n/32), D=2^d, t=2^floor(n/16), D t<=J.

## 1. What can be issued

Choose two public tokens i(z),j(z) in [D]. For concreteness
try all pairs of coordinate subsets of size d in increasing
wire order, with or without a side bit (for a side bit use
d-1 coordinates on each side and prefix zero or one). Also
allow any specified polynomial-in-N menu of pairs with
uniformly generated fan-in-two Boolean formulas of depth
O(log n) for their bits. Tokens can be equal. There is no
requirement that the two maps together compress the address,
or that one determine the other.

A rule is a binary affine form on the **whole** m-bit context
including its constant term. More generally one may use any
fixed public rule table of poly(N) names of O(n) bits with
an O(log n)-depth fan-in-two evaluation circuit in the name
and the context. The affine case uses parity of selected
bits and a constant. Negative literals have ordinary NOTs.
No large rule table is left as free reader advice.

Consider any rooted ordered binary tree with the D tokens
as its leaves. Each internal node has **two** rule names.
A point goes to the first node separating its two tokens.
Use the first rule there if i goes left, the second if i
goes right. Equal tokens use one rule at that leaf.
Depth and shape can be arbitrary.

**Claim.** If for one token choice there is such a tree with
<=t errors at each internal node among points first separated
there (both orientations combined), and <=J total errors
at leaves, the following algorithm supplies a conditional flip
with <=2J errors on the entire panel, at price D poly(n).
Zero errors in the antecedent give zero errors in the output.
The tree, rule choices and error positions need not be known.
The actual algorithm can instead just use its measured number
of errors. Trees, token choices and even the local rules may
be completely different at consecutive switches.

## 2. Learning without a depth bound

Fit equal-token points separately by minimum disagreement
at their leaf, trying all rules. For the other points start
at the full token set. At a nonsingleton current set S take
the points with both tokens still present and distinct.
For each ordered pair of rules g,h make a directed multigraph
on S:

* Add arc i -> j for a point with g(z)!=f(z).
* Add arc j -> i for that point if h(z)!=f(z).

Take a nonempty proper left set A minimizing the number of
arcs from A to S minus A, also minimizing over g,h. Use
these rules and recurse on A and the complement; lexicographic
ties or any fixed canonical algorithm suffice. A point with
both rules wrong pays just one if separated, and none otherwise.
The cut cost is therefore **exactly** the current node's error.

For a polynomial implementation try all ordered distinct
source and sink tokens. For each, use unit arc capacities
and repeatedly send one unit on a residual path, with a
reverse arc to cancel each used unit. After at most twice
the panel size augmentations there is no such path.
The vertices reachable from the source then give a cut
whose exiting arcs are all used and whose entering arcs
carry no flow. Flow conservation gives its cost equal to
the flow value, a lower bound for every separating cut.
Taking the best ordered pair covers every nontrivial split.
For empty data the costs are zero. No real optimization,
nonconstructive graph decomposition or unbounded search
is needed.

For the guarantee, fix the witness tree only in the proof.
For **any** nonsingleton S appearing in the algorithm, take
the lowest node containing all leaves of S in that tree.
Its child sets split S nontrivially. With this split and
that node's two rules, the separated points are a subset
of those originally charged to this one node. Thus the
algorithm's cost is <=t, even if its own earlier splits
were entirely different. The restrictions to the two
children satisfy the same statement. There are D-1
internal nodes, and the equal-token cost is optimal. Add
the costs. In the exact case this also decides existence:
any strictly positive cost rules out an exact tree at this
token choice, including when that cost is observed on a
set S deep in a greedily chosen tree.

A useful refinement is to compute the direct sum of the cut
costs, with no common t test. For a fixed token choice a
positive minimum on a visited S means every tree has at
least that many mistakes on points with both ends in S.
Such lower bounds add for *disjoint* S only; there is no
claim that the greedy sum minimizes global error.

## 3. Printing without following a long path

At an internal node mark a child with more leaves as heavy,
breaking ties to the left. The other child is light and
has at most half the leaves. A root-to-leaf path has at
most d light edges. Store for each token the following
list, padded to d+1 entries:

* Starting at the root or just after a light edge, count
  the successive heavy edges until the next light edge
  or leaf. Record this integer in d+1 bits.
* For a light exit record which side it takes and the two
  rules of its parent. For a terminal exit store a terminal
  flag and the rule of the leaf.

The lists have poly(n) bits even for a tree of depth D-1.
Read both token lists. At the first unequal counts the
shorter run ends at the separating node, because both
paths were on the same heavy chain. It cannot end at a
leaf while the other continues. Use its recorded rules;
the other token takes the opposite side. Equal counts
before then imply the same light exit, as a binary node
has only one light child. Equal tokens use the terminal
rule instead. Thus all needed rule names come from the
two lists; **no subsequent lookup by node number** is
charged or needed.

For each list bit, OR the token equalities on which the bit
is one, implementing the disjoint OR as XOR into a fixed
local flip. Each equality uses depth O(log n) in the public
context. A controlled flip or triple on r>=3 wires costs
poly(n) per equality by [Q109 Section 3](../weak-reversible.md);
a fixed even flip can be converted back to a controlled triple
by the same constant-alphabet operations. Concretely, on the
target alphabet one can instead XOR as double swaps, and
commute the resulting double swap with a triple meeting just
one of its four points to get a conditional triple. Affine
relabeling moves the three points to any desired triple.
There are D possible equalities per bit. Above the list bits,
compare all counts and find the first unequal one by balanced
prefix conjunctions in parallel. Select its fields, or select
the terminal fields in the equal case. Rule evaluation and
orientation selection still have depth O(log n); expansion by
the conditional triple rules costs only poly(n) copies. Use
the resulting predicate to flip the required wire on *all*
local settings. This proves the claimed price on n wires,
counting the label data and actual gate repetitions. No
initialized registers or tree oracle are used.

## 4. Composition and limits

Try the specified token choices on the actual tables with
common ties, keeping the lowest measured error per switch.
Use these conditional flips directly instead of Sections
3-4 of the assembly; no private questions are needed in
this version. It is enough on each X that the measured
sum over switches be <=2nJ. Then the sparse repair there
costs poly(n)((16k+8)B^2/N+2nJ+1) and the word before
repair costs poly(n)D. Section 5 still pays
N^(31/32+o(1)) per translation conjugate, with the same
Q24 transfer, epsilon=1/12800, exact positive same-wire
words on every tape and bounded poly(N) generation at any
fixed polynomial source bound. One may even sum these
budgets across X before the length check. On endpoints
meeting the bound this algorithm is deterministic with
**identical full words**, including with unequal input
lengths and any number of fresh calls. On a budget or
verification failure use the prescribed padded original;
this preserves functionality but gives no general comparison.

The construction permits nontrivial off-panel behavior:
for disjoint tokens an arbitrary subset of ordered pairs
may be missing, and an affine rule at a node is only
charged on the pairs actually separated there. For a
boundary check fix tokens i,j distinct and constant and
take four contexts forming an affine square, with three
labels zero and one label one. Every affine rule has even
label sum there, so the node separating these tokens has
positive cost. A union of disjoint such squares gives a
proportional error for that token choice. This example is
for the fitting identity, not a claim about all available
token choices or actual endpoint panels.

**Open.** I cannot ensure the measured aggregate cost on
the true switch panels for general polynomial sources.
Adaptive tree fitting is a positive construction, not a
reason that the two full projection lists will admit the
required low-error cuts. There is no comparison assumption
on the labels and no progress claimed on the old column
comparison.
