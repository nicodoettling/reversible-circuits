# Four slots and simultaneous window refresh

20 December 2026. **Author proof, partial.** Internal finite-word
transport for [Q37](../patch-certificate.md), [Q36](../reblocking.md)
and [Q35](../local-matrix.md). Rightmost acts first; products are
written in list order. No distributional premise. The target here is
(36.1), not uniform sampling on a full product fiber.

* **Refuted:** the four-slot Q37 certificate, even with arbitrary
  couplings of the position mixtures. Merely allowing all pair
  factorizations instead also fails for a common pair rule.
* **Proved:** overlapping window refresh gives strict contraction with
  variable supports. Only the products of shared intervals need
  prescribed group alphabets. Interiors can include arbitrary Q35 words.
* **Unresolved:** unrestricted (36.1). The positive modification
  changes which paths are covered.

## 1. A four-slot inequality

Use constant letters b=I+E_12 and e=I+E_23. Write D for I and the
allowed elementary letters (including literal controls). Each of be
and eb has a unique ordered two-factor spelling in D. Pointwise, two
different matrix units contribute both their entries and possibly one
more distinct entry from the cross term. For be the three off-diagonal
entries 12,23,13 force 12 then 23; for eb the two entries 12,23
force 23 then 12. Equal units cancel and a blank cannot work. Thus
the pointwise choices must be constant.

Let q_b be the probability to leave (b,b) upon its selection, and
similarly for e. Consider the middle clique edge

    X=(b,b,b,b),                 Y=(b,e,e,b).

On the union of the one-update outputs give value 1 to X and 2 to

    XL=(t,t,b,b),    XR=(b,b,t,t),           t in D, t != b .

Give value zero elsewhere. These values are 1-Lipschitz. Indeed a
pair update changes at most one interior prefix product. Central
outputs other than X are (b,s,s,b), s != b, differing from XL
and XR in at least two prefixes. The two outside updates of Y give

    YL=(be s,s,e,b),             YR=(b,e,eb s,s),       s in D.

XL versus YR and XR versus YL differ in at least two prefixes.
XL versus YL differ in prefix 2, and equality of prefix 1 would
require t s=be. For XR versus YR prefix 2 differs; adjacency would
require t=s by the last slot and eb s in D by the right letter of
the central clique pair. This would give (eb s)s=eb. Both are
impossible by uniqueness. This last adjacency check is needed:
prefix disagreement alone need not detect the third case.

With one unit of mass per position the expectations are

    X:  3(1-q_b) + 4q_b = 3+q_b,
    Y:  K((e,e),(b,b)).

The difference is a lower bound on the cost of *every* transport
by the pointwise Lipschitz inequality. Hence cost <=3 requires

    q_b <= K((e,e),(b,b)) < q_e,                               (1)

the strict inequality using the positive transition to (I,I).
Interchanging b and e gives the contradiction. The witnessing
inputs are constant and work at every h. This does not address the
original star metric: X and Y there need not be adjacent.

**Position dependence.** In fact even position-dependent pair kernels
and fixed positive position weights do not suffice on long lists.
Incorporate the position probability in each rate K_i and q_i. In
the calculation for middle pair i use the available neighbors only
and set missing rates to zero. Extend a patch by identical outside
slots: give value 1 to disjoint updates of X and zero to disjoint
updates of Y. This is still Lipschitz since a disjoint update of Y
leaves the central and neighboring prefix differences from XL or XR
intact. The preceding adjacency argument uses just the one changed
pair, so also works in the full graph. The necessary inequality is

    q_(i-1)(b)+q_(i+1)(b)-q_i(b) <= K_i((e,e),(b,b)).           (2)

Use the three letters at 12,23,31, for which the same uniqueness
argument holds in both orders for every pair. Sum over the six
ordered choices, and let S_i be the sum of their three exit rates.
Then S_(i-1)+S_(i+1) < (3/2) S_i. Multiplying by sin(pi i/M) and
summing over 1<=i<M gives 2 cos(pi/M)<3/2, impossible for M>=5.
At an endpoint one omits the missing side, with the same central
and remaining side checks. This extension assumes proposals depend
only on the selected pair and its position, not on surrounding data.

## 2. Enlarging to the full pair fiber

This natural modification also fails, even after fixed reblocking.
Allow one slot to be **any product of t original slots**, t>=1.
Make all same-product pair replacements edges and require positive
rates throughout these fibers. Let h>=6t. For the three letters
above use disjoint sets of 2t bits, with each letter now

    I + E_ij sum_(k=1..t) x_(2k-1) x_(2k)

in its own coordinates over F2. These involutions fit one slot.
For distinct letters b,e, every two-slot factorization of be is
now (b C,C^(-1) e) for a constant matrix C. Indeed expand into
2t original factors. All 4t bits are essential, so the supports
are disjoint pairs. Move all constant values at zero to the right
by conjugations; the terminal constant is identity. Setting other
bits to zero recovers each normalized factor. Splitting any intended
AND pair between supports would lose that dependence, so the
normalized factors are precisely the individual controlled additions.
Each b factor must precede every e factor by setting just those
two controls true and using noncommutation. Undo the constants.
The same holds in reverse order.

Record each interior prefix modulo **right multiplication by
constants**. A pair update changes at most one recorded coordinate.
Use q_b now for the probability that a refresh of (b,b) changes
the class of its first factor modulo right constants. The preceding
values 1,2,0 can be
assigned on projected outputs: 1 at the projection of X, 2 at the
outputs with just an outside coordinate changed from X, zero
elsewhere. Both outside updates of Y preserve its projection by
the factorization fact. The 2 and 0 classes thus differ in at
least two coordinates. The same calculation gives (1), with the
middle term now the mass from (e,e) to the b coset; there is still
positive mass to the identity coset. Equation (2) also applies.
For t=1 this is precisely the unrestricted two-support alphabet.
This proof does not cover arbitrary longer-window updates.

## 3. A modification that contracts

Take overlapping windows covering the list in order, successive
windows sharing exactly their endpoint slot and no others. Use at
least two slots in each window and no triple overlaps. At each
shared slot j use the group H_j of all tables on a prescribed
set S_j of at most two bits. Different S_j may be disjoint;
there is no common address restriction on **any** of the private
slots. For example take windows of length three, with every other
slot unrestricted, or lengths growing as O(n/log(n+2)). The ends
of the entire list need no restriction.

Take as edges all same-product pair replacements respecting the
slot alphabets. This includes every (35.1) move whose two endpoints
respect them. Choose one of m windows uniformly and refresh its
entire **component under its internal pair edges** uniformly.
This is not a claim that the component is the product fiber.
Alternatively make arbitrary same-product window replacements
edges and use the whole window fiber for the refresh.

For either choice, a discrepancy edge belongs to one window W.
Choosing W coalesces. Disjoint windows use identical outputs. For
a neighboring window on the right, the inputs there differ only
at their first slot A versus B. Left multiplication of that slot
by B A^(-1) is a bijection of local state spaces carrying one
refresh set onto the other: it preserves equality of products and
is a graph isomorphism for the pair version. Couple by that map.
If the refreshed first slot on one side is A', the other is

    B A^(-1) A' = B (A^(-1) A').

Thus on the original discrepancy the common operation was **right**
multiplication of the shared slot by A^(-1) A'. This preserves the
original edge (or equality), including when it was just a pair.
If A=B nothing changes in that comparison. On the left interchange
left and right. Closure in the shared group is exactly what makes
these bijections legal. No commutation of underlying matrices was
used. Consequently

    E d(X',Y') <= 1-1/m.                                        (3)

In fact each window kernel alone is nonexpanding. With the window
fiber version one can also replace a shared H by a fixed double
translate U H V: the maps above preserve it by cancellation of
the translates, as do the pair graph isomorphisms when using
the component version.

Each original slot has at most C(h+1)^2 choices at fixed matrix
dimension. For window length w=O(n/log(n+2)), the local state count
is <=2^O(n); enumerate products or use graph traversal in poly(N)
time. Both self and every edge have mass >=1/(m 2^O(n)), as
required in (36.1) at M=2^o(n). Use the ideal law for (3) and
n^2-bit residue rounding for bounded sampling. Products are exact
on all tapes. The pair version with the indicated H_j still has
Q35 slots and the Q36 output price. For two-slot windows the result
reduces to independent prefix refresh when all alphabets coincide
as a group. Longer windows allow genuine changes of the private
supports, even to bits absent from both incident palettes.

One can even use a **single sweep** at this scope. For any edge,
the above coupling keeps it in its original window until that
window is refreshed, then coalesces permanently. Thus a deterministic
order visiting each window once gives exactly equal ideal output
laws along every connected path. Bounded sampling incurs only
poly(N) 2^(-n^2) loss. No diameter bound is needed here.

## 4. Shared intervals, not fixed individual slots

For the window-fiber version replace every shared slot j by an
interval of l_j ordinary **unrestricted** Q35 slots, shared in its
entirety. Constrain only their product to lie in a prescribed group
H_j of matrix functions, all of whose elements have a spelling in
l_j slots. Assume membership computable in poly(N) time. For example
take H_j to be the functions on up to two prescribed bits, or all

    I + E_12 (c + sum_(i in S_j) c_i x_i)

with binary coefficients and |S_j|+1 <= l_j. Any cancelling pair on
any bits can occur inside an interval of length at least two with
blank padding. Keep the **expanded** window length O(n/log(n+2)).

Edges are arbitrary legal equal-product replacements in one window,
now requiring that all affected shared interval products remain
legal. Every Q35 pair move within this state space is included.
Compress shared intervals to group elements; refresh a chosen
window uniformly in its compressed product fiber, then independently
give each shared element of that window a uniform spelling from
its own list. Use enumeration with duplicate products removed in
the compressed alphabet, not multiplicity-weighted sampling.
All lists can be built by bounded poly(N) enumeration. Each legal
window output has probability at least 2^(-O(n)) conditional on
selecting the window: there are at most 2^O(n) compressed choices
and at most 2^O(n) lifts of any one.

For an edge in W, refreshing W coalesces even if its only change
was the spelling of an overlap. Refreshing a neighbor uses the
compressed bijection in Section 3, with identical lifts outside W.
On the shared interval any coupling of the two uniform lifts works:
the difference stays within W and equality of its whole product
depends only on the compressed calculation. This proves (3) and
the single-sweep result without prescribing any individual slot's
support. A change only on an overlap can belong to two windows;
fix either as W. The proof needs just one such choice.

**Scope.** The shared product constraints must be common, not
inferred separately from two spellings. A transfer across an end
of a blank shared interval can introduce a bit outside its palette,
even when both slots of the move fit Q35. The argument does not
assign that edge positive mass. Taking the full two-bit-slot
**union** at a shared position would not justify the group
bijections. The missing step is a way to cross changes of these
shared alphabets while preserving the transport bound, or a root
path construction respecting them. Neither obstruction above
excludes such an update.
