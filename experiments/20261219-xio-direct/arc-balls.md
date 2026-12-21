# Q220. Length of the nonadjacent path and size of its balls

21 December 2026 on 146675c with direct drafts. [Problem](plan.md),
[nonadjacent moves and alphabet](discovery-resume/arc-issuer.md)
Sections 1-2,6, [older adjacent moves](rewrite-balls.md).
**Proved at author scope.** These are connectivity and set results,
not a bound on the time to sample a random point in a ball.
No new assumption. Rightmost acts first; N=2^n.

## 1. A path of at most 2m+2 edits

Let J be an ordered list of m nonidentity involutions, and let
J(w) denote the product with the binary mask w selecting which ones
to include. Include positive NOT, CNOT and Toffoli with distinct
wires as needed. A mirror block has form

    J(w)^(-1) T^e J(w)

where T is the nonidentity involution of Q217, e a bit. Use two
blocks, one active (e=1), one dormant (e=0). A root for w starts
with the left block dormant with mask zero and the right active
with mask w. In one edit flip two bits of the line, not necessarily
adjacent, if this preserves the product. For positions i<j of
respective types g,h with intervening product G, the test is
g G = G h. It can be evaluated in poly(N,m) time, even without
knowing the second spelling. A flip is its own inverse.

Suppose J(w) and J(z) are equal. More generally only equality

    J(w)^(-1) T J(w) = J(z)^(-1) T J(z) = B

is needed. Write |a| for Hamming weight and d for Hamming distance
between w,z. Choose a to be whichever of w,z has smaller weight.
Starting at the w root:

* Put a on the left by flipping |a| mirror pairs. Each intervening
  product is identity since its center is off and the mask is
  mirrored. The right block is untouched.
* Flip the two centers. This is legal because the two possible
  conjugates are B. In ordinary terms, the product between
  centers commutes with T.
* Change w directly to z on the now dormant right, by flipping
  exactly the d different mirror pairs. No intermediate mask has
  to implement either input.
* Flip the centers back and turn off the |a| mirror pairs on
  the left.

Consequently, for different starts the graph distance satisfies

    d <= distance <= 2 min(|w|,|z|) + d + 2
                   <= 2 |supp w union supp z| + 2 <= 2m+2.     (220.1)

Indeed the two lines differ in 2d bits; one edit changes two.
For the upper bound use 2 min(p,q)<=p+q. For identical starts
the distance is zero. In particular with one ordered list of all
ordinary gates for each of s original slots, each spelling has
weight <=s even though m can be much larger. This bounds the
path by **4s+2** for arbitrary equivalent words in this encoding,
including unequal lengths. A midpoint is within 2s+1 steps of
either start (also within m+1). The bound is of linear order
in the worst case, since different masks selecting disjoint
adjacent equal-gate pairs can have distance in bits linear in s.

Scope matters. This connects the **wrapped templates**, not the
raw circuits. It works for all equal actions, but the line followed
by T realizes the original action only under the special identity
(217.1), e.g. for the conditional triples of Q217. Do not equate
s at that stage with the original input size before the front end.
The route through a is a mathematical path using knowledge of
both endpoints, not an instruction to an algorithm given only w.

## 2. Exact overlap for a restricted arc graph

First allow just the m mirror arcs in each block and the center
arc, as in the final section of the role note. Put

    F_B = {v : J(v)^(-1) T J(v)=B},     h = |F_B|.

The entire component consists of an orientation, an arbitrary
active mask in F_B, and an arbitrary dormant mask. Indeed these
properties are preserved by every allowed flip. Conversely,
from a right-active root fill the left with any desired active
mask, transfer, and adjust the right to an arbitrary dormant mask.
This costs <=2m+1 and reaches all left-active states. To reach a
right-active state, fill the left with the desired right mask,
transfer, adjust the right to that mask, transfer back and adjust
the left. The cost is <=3m+2. Thus for **each** radius r>=3m+2
the two balls coincide and have size exactly

    2^(m+1) h.

Even at 2m+1 both balls contain every left-active state.
The sets count binary lines before a possible noninjective printing.
In particular the component is not a virtual path with just
one common vertex.

This statement by itself gives no algorithm for drawing the
uniform law on F_B. For example, a uniform dormant mask has
chance h/2^m of meeting the transfer condition; the calculation
of the actual transfer rate for one update schedule is in
[the arc note](discovery-resume/arc-issuer.md). Connectivity and
the common mass of algorithmic output laws are different issues.

## 3. Almost complete set overlap for a random radius

If more arcs are allowed, both balls may grow. Here is a bound
that does not require the structure of the enlarged component.
In any finite undirected graph write M for the component size,
D for a path bound between centers x,y, and b_j=|B_j(x)|.
Let J_r be intersection size divided by union size for the
two closed radius-r balls. For integer R>=2D, draw r uniformly
from ceil(R/2),...,R. Then

    E[1-J_r] <= 4D log(M) / R,                                   (220.2)

with natural logs. For r>=D both balls contain B_(r-D)(x)
and their union lies in B_(r+D)(x). Thus

    1-J_r <= 1-b_(r-D)/b_(r+D)
           <= log b_(r+D) - log b_(r-D).

Sum: every nonnegative increment of log b occurs at most 2D
times. Divide by the at least R/2 radii. The same bound applies
to the mean TV of the two uniform-on-ball laws, since their
overlap is intersection size divided by the larger size.
The radius distribution is public and independent of the centers.

For all arcs on the same line use M<=2^(4m+2), D<=2m+2,
so the expected missing fraction is O(m^2/R). For instance
if m=2^o(n), R=N^(1-epsilon) with fixed 0<epsilon<1
(rounded up), the bound is N^(-1+epsilon+o(1)), not a
negligibility assertion in N. R counts edits, **not** printed
gates. The estimate neither guarantees this overlap at every
specified radius nor samples a ball uniformly. Q218 exhibits
the opposite behavior at sublinear edit budgets for a different
move set. No global mixing or complete-word comparison follows.

## 4. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or
dependencies, run from the project root:

    python3 -B experiments/20261219-xio-direct/check_arc_balls.py

[Results](arc-balls-results.json). At n=3, five templates with
m=1,2,3 were checked by computing the entire line action for
each mask and enumerating the smaller and larger components
from each root. Both distance bounds and the exact smaller
component size passed; 184 specified edits for 32 ordered
different pairs (16 of unequal weights) preserved the action.
The checks are on the binary graph, not the outer compiler.
