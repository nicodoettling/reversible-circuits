# Q218. How much do the balls around two circuits overlap?

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q217](marker-bath.md) Sections 1-3. **Proved at author scope for
the specified Q217 alphabet.** Distinguish storage, number of edits
and overlap of laws. None of these conclusions is a necessary
lower bound on comparison B by arbitrary samplers. Positive
NOT/CNOT/Toffoli, distinct wires per gate, rightmost gate first,
N=2^n. Use n>=12 below. No cryptographic premise.

## 1. Three questions

Fix a line length l; append identity slots to shorter words.
An edge replaces two adjacent letters with **any** two alphabet
letters of the same product. The alphabet is exactly that of
Q217: identity, the ordinary positive gates, all double swaps
on disjoint points, and the prefix markers. Identify equal
permutations. Work before final expansion, on the line itself.

* **Storage cap alone.** Allow any number of steps. For wrapped
  starts U^(-1) T U and V^(-1) T V of equal U,V actions and
  lengths <=m, the two reachable sets are identical as soon
  as l>=8(n+1)(m+1). The path of Q217 stays inside that line
  and can be reversed. Expansion uses <=l B(n) gates plus
  the held marker. Identical sets means Jaccard ratio one.
  For raw, unwrapped U,V this need not hold even with unlimited
  blanks: below there are equal-length equivalent examples
  with disjoint components.
* **Edit cap s.** On a fixed line let B_s(x) be the graph ball.
  They intersect iff the center distance is <=2s by taking a
  midpoint. For the same example after wrapping, they are
  disjoint when 2s<N/8, despite identical unlimited reachable
  sets. For general wrapped pairs they intersect by radius
  ceil(L/2), L as in (217.2). This last statement does not
  assert equality of the finite balls or a large overlap.
* **Probability mass.** For actual laws on the same strings
  the common mass is sum_z min(mu_0(z),mu_1(z))=1-TV(mu_0,mu_1).
  Before expansion the exact ideal walk has support the edit
  ball because every permitted move and a hold have positive
  probability. This does not make it uniform on that ball.
  A noninjective common final printing can increase overlap.
  Computational comparison alone does not demand near-one
  statistical overlap.

In particular, when S=poly(lambda) N^(1-epsilon) dominates
the printing budget of the connecting path but is o(N), e.g.
for polynomial lambda in n and polynomial m, these conclusions
go in **opposite directions** for a storage cap S and a limit
of S rewrites. The compiler may run in poly(N) time. There is
no claim S=o(N) for arbitrary growth of lambda.

## 2. A two-copy accounting device

Write a point as (u,z), z the last three bits labeled 0,...,7.
T_a applies (0 1)(3 4) at rows u starting with a, and otherwise
does nothing. Denote by T the empty-prefix marker. Count its
one-row variants as double swaps, not as the larger markers.
Let X denote the ordinary NOT on the **least significant** bit.
On points (x,b), b in {0,1}, define the following lifts:

    I         -> identity,
    gate g    -> (g(x), b + [g=X])     (addition modulo two),
    marker A  -> (A(x),b) on b=0 and identity on b=1,
    double swap -> identity.

This device is for the proof only. No extra wire in the
issuer. It is not a representation of the permutation group:
multiply the lifted letters in the actual order. We show that
a legal edit preserves the total sheet bit shift, and changes
the lifted permutation on at most **eight** of the 2N points.
Bi-invariance of disagreement count then makes the bound valid
inside any surrounding word.

### 2.1 Ordinary words of length <=2

Different actions of such words differ on at least N/256
points: at most four gates, so at most twelve touched bits,
but for the output discrepancy it suffices to assign the
**controls** of the four gates, at most eight original bits.
Gate increments are determined by these, including when a
control was targeted earlier. A discrepancy in the increment
vector persists on every completion. More sharply their bit
increments have binary multilinear degree <=3: after a
quadratic first update only one input of the next product
can be affected. A nonzero multilinear polynomial of degree
<=3 is one on at least N/8 points, by taking a maximum-degree
monomial and varying its variables for each fixing of the
others (the parity on that subcube is one). We use N/8.

If the two actions agree then their NOT-count parities
agree on **each** target. To see this, without NOT they
fix zero; with two NOTs they are a translation. With one
NOT and another non-NOT, the image of zero is either the
unit vector at the NOT target, or the sum of that unit
vector and a second one when a subsequent CNOT uses the
first as control. In the latter case the linear part tells
which is the control. Such a two-letter word cannot be a
translation: multiplying by a translation would make the
non-NOT a translation. The case of a sole NOT is itself
a translation. These alternatives determine the parity vector.

### 2.2 Edits involving double swaps

Erase all double swaps from the equality of pair products.
The resulting ordinary permutations differ at <=4d points
for d erased letters. Without a larger marker, Section 2.1
finishes the claim. With no ordinary gates, all surviving
actions are on sheet zero only. The difference is at most
eight if d<=2. For d=3 the single surviving marker moves
a multiple of eight points, and at most twelve, hence at
most eight.

In the remaining case d>=1 and both a marker and an ordinary
gate occur. With one ordinary gate it would agree, except
on <=4d points, with a product of prefix markers (move the
other letters to the opposite side using bi-invariance).
All these markers preserve u and together act by T on a
subset of rows. A single gate changes one coordinate. At
least the two inputs 3,4 in each active row change some
other coordinate under T. Thus there are <=2d active rows.
The gate would move at most 12d points, impossible since
it moves at least N/4. With two ordinary gates there is
one marker and d=1. The marker would agree off <=4 points
with a product of two gates. At least one of the three low
bits is not targeted and is changed on labels 3 and 4.
There are therefore <=2 active rows. The product of the
two gates would move <=12 points, hence must be identity
by Section 2.1. But a larger marker moves >=8 points.
These mixed cases do not occur.

### 2.3 Edits without double swaps

We show the lift now agrees **exactly**. All-gate and
all-marker cases (with blanks allowed) have been settled.
With one marker, it would equal a product of at most three
ordinary gates. It changes each low bit somewhere, so three
distinct targets are necessary. On the all-ones input the
first applied gate then changes its target for good, whereas
the marker fixes that input. With one gate it could not be
a product of markers for the same three-target reason.

This leaves two markers and two gates. If both markers occur
on one side, their product is either identity or changes all
three low bits somewhere. Only identity is possible, and
the two gates coincide. With one marker on each side and
both products in the same order, multiplying through gives
the same argument. In the remaining order write

    g A = B h,                                                   (218.1)

where A,B are larger markers and g,h gates. On all ones,
A fixes the input and h toggles one bit. If B moves that
result it must act on label 3, sending it to 4, leaving
two bits different from all ones. This cannot equal g's
action. So g,h have the same target.

If that target is low, fix u. Each of g,h toggles its
target by zero or a positive monomial on the two other
bits. A,B are each T or identity on this row. If exactly
one is active, T would be a one-target action. If both
are off, g=h on this row. If both are on, T h T=g must
preserve the direction of every edge swapped by h. An
edge incident to 3 or 4 cannot have this property: the
displacement of that endpoint under T is binary 111 and
no neighboring endpoint has the same displacement.
An edge incident to 0 or 1 must similarly be (0 1).
All other permitted edges have both endpoints fixed by T.
Hence T h T=h here as well. If the common gate were X
it would not commute with T on any active row, as it
swaps 2,3. Thus X does not occur in (218.1).

If the target is high, fix all other high bits. On low labels
2,5,6,7 both markers are off, so g and h agree there.
The possible control functions are zero and positive
monomials of degree <=2 on the three low bits. Their
signatures on those four labels, ordered by bit mask 0
through 6 after the zero function, are

    0000 | 1111 0101 1011 0001 0111 0101 0011.

The only unequal pair with the same signature differs
exactly on 1,3. But D=g h is an involution since the
targets coincide. From g A g=B D it commutes with B,
and every point moved by D must be moved by B: otherwise
B D would move that point only in the high target, which
g A g cannot do. Hence its support must be closed under
the active pairs (0 1),(3 4). The difference on 1,3
is impossible. Thus g=h.

It follows that (218.1) agrees on sheet zero by the actual
equality, and on sheet one by g=h. This proves the claimed
edit bound and the parity invariant in all cases.

## 3. Equal-length example and a cheap change to the move set

Take any high control c and two distinct low targets t=0
(the least significant bit) and t'=1. Use for each target j
the length-five identity

    W_j = X_c CNOT_(c,j) X_c CNOT_(c,j) X_j.

The first four letters toggle j by one. Only W_t has odd
X parity. Thus **raw** W_t and W_t' cannot be joined at
any length by the pair rewrites with blank padding. In
particular positive words of equal length and identical
action need not be in the same raw component.

For the comparison used by Q217, lift W_j^(-1) T W_j.
The identity is realized on the ordinary point but W_t
switches sheets, while W_t' does not. One lifted line
therefore acts by T exclusively on sheet one, the other
exclusively on sheet zero. Since T moves N/2 points,
the lifted distance is N. At <=8 per rewrite at least
N/8 rewrites are necessary. The upper path in Q217 also
applies, with m=5. This example concerns *permitted root
pairs*, not a claim about which histories are common in
the actual Q134 front end.

There is a direct constructive response. Add the reversible
local rewrite

    X_c CNOT_(c,j) X_c  <->  CNOT_(c,j) X_j I.

It preserves the permutation on every input. Apply it to
each identity above; by commuting the target flip and CNOT,
sliding blanks and cancelling identical pairs each word
reduces to blanks in O(1) edits. This works also inside
the wrapped line, with the reversed rule on reversed
subwords. One may sample a uniformly chosen adjacent triple
from all alphabet triples with the same product in poly(N)
time; this includes all such edits and the old pair moves
on lines of length >=3. This is the **full three-letter
fiber**, not the connected component under pair moves.
Consequently no pair-gap comparison is asserted for the
enlargement. It removes this particular distinction without
proving rapid comparison or connectivity in general.

## 4. A very small unconditional mass bound

At a fixed l in Q217 put D=(l-1)|alphabet|^2. Every legal
specified edit, and a hold, have probability >=1/D. The
Q217 path can be padded to even length 2r for r=ceil(L/2).
Both starts give its midpoint probability >=D^(-r) after r
steps. Hence the common mass is at least D^(-r) from that
time onward by contraction of TV under the same kernel.
This is much too small for the stated polynomial-time
goal. Equality of unlimited reachable sets is not a
quantitative solution.

The argument applies to the ideal walk with a fixed number
of steps. More generally the same disjointness for the
example holds if the number of steps is variable but always
<N/16. It concerns the lines before the common final
processing. As a basic separate convention, if a ball means
*all* words of the same endpoint of size <=S with no rule
of reachability, those sets are identical by definition.
An edit distance, a gate budget and a law must not be used
interchangeably.

## 5. Checks

On 146675c with direct drafts, from the project root using
Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_rewrite_balls.py

[Output](rewrite-balls-results.json). The script checks NOT
parity on every ordinary ordered pair with blanks at n=3,...,6,
the low and high row equalities in (218.1), and the example
identities, distances and eight-point charge for splitting
two rows at n=5,6,7,8,12. Small examples below the theorem's
threshold test the identities only, not the alphabet's full
classification. [Independent review](discovery-resume/q218-audit.md)
agrees. For a different move and a much shorter path see
[Q220](arc-balls.md).
