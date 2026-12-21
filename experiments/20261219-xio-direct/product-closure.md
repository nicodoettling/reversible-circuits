# Q222. Saturating subcircuits instead of waiting for a walk

21 December, 146675c with direct drafts. [Contract](plan.md),
[nonadjacent paths](arc-balls.md), [flat transfers](
discovery-resume/moving-bridge.md), [two-name proposal](
discovery-resume/two-name-refresh.md). **Author result.** A deterministic
word-to-word construction with an exact proof of agreement on all
connected starts when its tables fit. It handles arbitrary numbers
of noncommuting names without an inverse probability of guessing
the other spelling. This is a different cost measure, not a bound
on it for unrestricted comparison B. In fact Section 5 rules out
a universal bound for one natural layout.

N=2^n, positive NOT/CNOT/Toffoli on distinct wires, rightmost gate
first. Count the whole string, including all deterministic copies.
The grammar exists only during compilation. No new assumptions.

## 1. Product grammar

Take an ordered rooted tree on the fixed slots of a word. Internal
arity is between two and a constant, so the tree has fewer than
2l nodes for l leaves. Children partition the interval of
their parent, in order. At a node u store a set of productions

    p <- (p_1,...,p_k),       p=p_1 ... p_k,

for actual permutations on N points. At a leaf store p <- a
for a permitted letter a with that permutation. Different nodes
have different tables. All tables start with the one production
at that position in the **given** word, not with a global dictionary
of reachable endpoints. Only one action is permitted at the root.

A word is represented when all its productions are present.
The family can be exponentially larger than the tables. Any two
subwords giving the same action at the same node are interchangeable
inside represented parse trees. This operation need not be a legal
move in the chosen walk; it always preserves the full product. Each
literal word has a unique parse since the action is determined
by its letters. In particular both the lexicographically least word
and the exact count follow by ordinary bottom-up minimization and
sum-of-products, with O(l log(A+1)) count bits for l leaves with
at most A choices each.

## 2. Add exactly the consequences of an edit

An edit gives a partial token map at every leaf (default identity),
can require equality of old and new action at specified nodes, and
always requires equality at the root. Use a public list closed under
reversal; partial injections suffice here. The following update is
implemented in [product_closure.py](product_closure.py).

1. Work with the old tables frozen. For each node u and old action p
   form the possible new actions q with all their possible **new**
   productions. At a leaf apply its map. At a parent join a single
   old production to one possible new action for each child of that
   production. Multiply the new child actions and apply the guards.
2. Keep only entries used by some complete accepted edit. Start
   at the identical old and new root actions. For each retained
   (u,p,q), take every old and new production pair at that node
   whose child correspondences are possible, and mark all those
   child correspondences. Add the new productions for the retained
   entries to the original tables, including all retained leaves.

Inductively upward the computed correspondences are exact for the
subtree: any chosen child witnesses combine independently.
Downward, a marked correspondence can use **every** witness with
those old and new actions: replacing both children of the old/new
calculation together leaves all ancestor decisions intact. This
proves that exactly the productions of all accepted images of
represented words are added. New recombinations may be accepted
too, always with the correct action.

Run through the edits repeatedly until no change. Each update is
monotone in the input tables and only adds records. Hence the final
tables are the least closed extension of the seed, independent of
the order of complete passes. For starts w,z connected by edits,
the closure from w contains the productions of z, by induction on
the path. Minimality gives inclusion of z's closure; the reverse
path gives equality. In fact a directed derivation of the other's
productions in each direction suffices. Thus the literal least word
is identical, not just its distribution. The algorithm is given
neither the path nor the other spelling.

Write K for the maximum number of actions at any node of the final
tables and D for the maximum number of new actions per old action
at any node in the **upward** phase, before the downward pruning.
There are O(l(A K+K^k)) permanent records for maximum arity k>=2.
Every nonfinal pass adds at least one, and each pass has cost
polynomial in N,l,A,K,D and the edit count, by bounded arity and
explicit permutation arithmetic. Cap tables at a fixed polynomial
in N, returning the original correct word on overflow. When D has
a public polynomial bound, permanent overflow occurs exactly when
the least closure is too big, since no temporary upward record is
charged to K. In particular overflow at that cap is simultaneous
for connected starts. **This does not compare the fallback words.**

Adjacent two-letter updates have D<=A^2+1 per fixed edit: when
the changed pair straddles a subtree boundary, only an end letter
changes; require the pair product fixed syntactically. The next
example permits separated changes as well. A small D alone does
not bound K.

## 3. Two mirrored blocks with a moving center

In Q220 notation let J have m fixed nonidentity involutions, with
binary optional slots. Let W=J(w) denote the given word. Use
Q217's T on the last three bits, (0 1)(3 4) at each high row.
There are r=N/8 rows. Let U_j apply T on rows <j, V_j on rows
>=j, j=0,...,r, and D_j on just row j. The line at cut j is

    J(v)^(-1) U_j J(v) J(b)^(-1) V_j J(b).                     (222.1)

Start with v=0, b=w, j=0. The root has two children. In each
block start with the center leaf and repeatedly surround by one
pair of mirror leaves, innermost first, as a ternary node. Use
the following fixed list, with the root equality guard:

* Flip both mirror bits at any one index of a dormant block,
  requiring the center label 0 on the left or r on the right.
* Increment or decrement the two centers together by one, with
  their common previous index specified. In implementation both
  centers store the index, with distinct left and right alphabets.

In any represented word the two mirror bits at every stack level
are equal. Dormant changes and center edits preserve this. To
see it also under recombination, a ternary production fixes the
two outer bits by their actions (the optional gate is not identity).
The equality of the center indices is preserved as well: conjugation
preserves the support size 4j or 4(r-j) of the corresponding block.
So a center change is legal precisely when the conjugated atom
on the two sides agrees. In fact writing P,Q for the two block
products before an increment, their new product is

    P (J(v)^(-1) D_j J(v)) (J(b)^(-1) D_j J(b)) Q.

The inverse step has the same condition. This reasoning does not
require that any other changes commute.

For D, on an edit of one mirror pair the completed changed node
is dormant, so its action stays identity. Unchanged nodes have
one image per old action and each affected leaf is deterministic.
On a center increment or decrement each enclosing block changes by
a **conjugate of a double swap**. Thus there are at most
3 binom(N,4) possible images per old block action at every level,
even before testing the opposite block. At the root discard
unequal products. This gives a polynomial bound on D and a
polynomial list of edits, with no enumeration of J's masks.

## 4. Path, conditional comparison and cost

Suppose J(w)=J(z). Fill the empty left with z, sweep all r
rows, change the now dormant right directly from w to z, sweep
back and erase the left. Each sweep has the required equality
at every row. As in Q220 one can fill the shorter of w,z on
the left. The length is <=2m+2r. The argument allows arbitrary
different gate names; it does not require the group of all
transported names to have polynomial size. The path is not a
sampling instruction. The closure operates on all legal moves
without a probability cost for this one path.

Consequently if K fits, the two roots produce exactly the same
line. Its length is 4m+2 in optional slots and markers. When
W has the conditional-triple shape C of Q217, append T to
implement C by (217.1). For arbitrary equal W actions this
connects their **wrapped** lines, not necessarily words for W.
Use Q217 Section 1 and the interval decomposition in the flat
transfer to print every label in poly(n) positive gates on the
same wires. For any supplied polynomial-size ordinary words a
common optional template has m at most O(n^3) times their public
length bound. Q134's actual conditional probes and affine changes
fit m=2^o(n). One successful uniform polynomial bound at that
interface would save all the further amplification in Q217:
the probes would already be identical for equivalent inputs.
Use Q217 Section 3 and Q185 for the outer cost and correctness,
including both orientations, exact verification, fallback,
padding and finite-tape conventions. **Do not assume this bound.**

## 5. Loss of compression for the unrestricted sweep

An idle subtree has one action whatever the masks below it.
That is an exponential saving for inactive stacks. It fails
on some active ones, even for short words that cancel completely.

Use d=floor((n-3)/3), d>=2, high registers x,y of d bits
each, d dirty high bits and the three low bits. Let S_A add
A x into y for an arbitrary binary d by d matrix. This is a
fixed list of d^2 optional CNOTs. Let C flip the lowest bit
iff y is all ones. It is an ordinary polynomial length positive
word. For example, on dirty bits b_0,...,b_(d-1) toggle b_0
by y_0 using E. In increasing order i=1,...,d-1 toggle b_i by
b_(i-1) y_i. Call the latter cascade L. Let F=L^(-1) X L
where X adds b_(d-1) into the lowest bit. E F E F realizes C:
changing b_0 changes the propagated last bit by y_0 ... y_(d-1)
and the two contributions from the old dirty values cancel.

Put P_A=C S_A in displayed order. The common template for
P_A P_A^(-1) has length O(d^2) and all these words are identity.
In their initial right stack, at the end of the first half, the
grammar must keep the node action

    P_A^(-1) T P_A.

All 2^(d^2) such actions are distinct. On high row (x,y) the
action is T unless y+A x is all ones, when it is the conjugate
of T by the lowest-bit NOT. These two low actions are different
(e.g. on label 2). Distinct matrices differ at some x; choose
y accordingly. By Section 4 **one** closure contains every such
start, so K>=2^(d^2). This also works with a one-hot template by
aligning every primitive slot and allowing blanks. It is not a
lower bound on arbitrary trees, arbitrary precompilation or B.

The issue is intrinsic to the current all-mask sweep, not
just the cost of the proof. In particular additional edits alone
cannot shrink its least closed grammar. The next step would
need a genuinely different representation of the variable
actions (e.g. joint changes of coordinates), or a different
set of commands with a proof of comparison on the original
roots. Falling back to reconstruction from the public endpoint
alone is not the proposed solution.

## 6. Reproduction

On 146675c with direct drafts, Python 3.14.4, no dependencies or
randomness, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_product_closure.py

[Results](product-closure-results.json). The script compares a direct
search on every mask of the indicated four templates at n=4 and
5 with the saturated tables. Across 120 starts it verifies every
reached word, compares the count and selected action, checks
equal tables on starts of the same J action, and exercises the
cap and reverse pass order. No extra words occurred in these
examples; the theorem does not require this. The inactive test
counts 2^80 words with one action per internal node. See also
[review](discovery-resume/q222-q223-audit.md) and [Q223](frame-closure.md).
