# Q225. An actual narrow bridge between two short spellings

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q217](marker-bath.md), [minimal arc rule](discovery-resume/arc-issuer.md)
Sections 1,2,6, [Q220](arc-balls.md), [Q222](product-closure.md).
**Author proof.** A superpolynomial-in-N bottleneck for the
minimal two-block walk, including separation from its actual
initial states. No lower bound on an arbitrary sampler or on
the all-arcs walk. This concerns the ideal intermediate line,
not a test of a cryptographic scheme. No premise.

## 1. Two ordinary circuits and the layout

N=2^n, rightmost gate first, positive NOT, CNOT and two-control
Toffoli, all wires of a gate distinct. Choose d=floor((n-5)/3)
with d>=2. Use d-bit high registers x,y, d+2 dirty bits and
three low bits z, labeled by weights 1,2,4. Any extras are
untouched. Let T apply (0 1)(3 4) on z. Our circuit is

    C = (0 1 2) on z if y=1^d, otherwise identity.

It is a legitimate Q217 shape; B=C^(-1) T C is its required
wrapped action and B T=C. Implement C as the product of the
two y-controlled swaps (0 2)(0 1). The left swap has the form

    X_1 X_4 M_2 X_4 X_1

where X_a is NOT at weight a and M_2 flips bit 2 if y and both
other low bits are all ones. The right swap has the analogous
form X_2 X_4 M_1 X_4 X_2. Both M's have d+2 positive controls;
use Q222 Section 5 with d+2 in place of d (a dirty linear
cascade and its inverse repeated twice). This is O(n) literal
gates, restores all dirty bits and uses no constant wire.
Take R_0 as displayed and R_1 with just the leftmost two NOTs
interchanged. These words are different, have equal length
s=O(n), and give exactly C. The first two letters commute.

Use the Q220 optional template J: for each source slot list
every ordinary gate once, in a fixed order. In each list put
all d^2 CNOTs from x to y last. No role for a secret ordering.
Select the actual gate at each initial source slot and leave the
others off. During the walk any mask is allowed. Write m for
the total optional length, D=d^2 for the last bank size, and
H_j(v) for the conjugate of T by the first j selected slots
of J(v), using the displayed prefix including disabled slots.
More precisely H_0=T and H_j=g_j^v_j H_(j-1) g_j^v_j.
The two histories first differ at an optional slot carrying
X_1 or X_4 in the first list since neither commutes with T.

As in Q220 use two consecutive mirror blocks. A block with
mask v and center bit e is J(v)^(-1) T^e J(v). Start with
the left block off with mask zero and the right center on
with the selected mask. Hold a final T outside. In the
**minimal** graph allow just the m mirror pairs per block and
the pair of centers. A pair edit toggles both bits if that
preserves the product. In the random scan select uniformly
from these 2m+1 pairs, with a fair activation coin, otherwise
hold. This is the exact conditional two-bit heat bath for
that pair: no individual toggle is legal. The two starts have
a path of length <=2s+6: use a copy of the first mask on the
left, transfer to it, change the now dormant right mask at its
four differing slots, transfer back and erase the copy.

## 2. At most one completion out of 2^D

Put F_B={v:H_m(v)=B}, h=|F_B|. Write the last D bits of
a mask as a binary matrix A; the suffix applies the shear

    S_A:(x,y) -> (x,y+A x).

With all previous mask bits fixed and prefix action P, membership
is exactly

    P^(-1) T P = S_A B S_A^(-1).

The right sides are distinct for all 2^D matrices. Indeed on a
row (x,y) this acts on z by the nontrivial conjugate
(0 1 2)^(-1) T (0 1 2) precisely if y+A x=1^d, and by T
otherwise. The two low actions are different. For two distinct
matrices take x at a column where they differ and choose y to
activate just one. This argument requires **nothing** of P,
even when P uses all wires. Consequently

    h/2^m <= 2^(-D) = N^(-Omega(log N)).                        (225.1)

The same uniqueness holds on every subcube obtained by fixing
any of the last D bits as well. This is why the estimate below
works before the unused block has randomized.

## 3. The cut is between the specified starts

A dormant mirror flip is always legal. In the active block a
mirror flip at j is legal precisely when g_j commutes with
H_(j-1). In that case it preserves the entire history. A center
flip is legal precisely when the dormant mask also belongs
to F_B. These facts follow by canceling the unchanged portions
of the word; no stationary assumption.

The component consists of both orientations, one arbitrary
active mask in F_B and any dormant mask, by Q220 Section 2.
Uniform measure pi is stationary and reversible. Take A0 to
be the right-active states with history equal to that of R_0.
It contains the first start and not the second. Its mass is
positive and <=1/2. Every edge leaving A0 changes orientation.
Exactly the fraction h/2^m of its states allow this, since
the unused block is unrestricted there. Thus for random scan

    flow(A0,A0^c) / pi(A0) = (h/2^m) / (2(2m+1)).              (225.2)

In particular testing the spectral-gap variational formula on
the indicator gives gap <=2^(-D)/(2m+1), since its variance
is pi(A0)(1-pi(A0)). The cut has not been inferred merely
from the length of one particular path.

## 4. Bound from the actual two starts

Drive the walk up to its first center flip by the same coins
as a process that never flips centers. When a dormant mirror
is chosen its bit may equivalently be reset to an independent
fair bit. Conditional on the site schedule, all touched dormant
bits are independent fair bits. Put K_u equal to the number
of **distinct** final-bank positions touched in the dormant
block before step u. Even fixing all the other bits, (225.1)
bounds eligibility by 2^(-K_u). Use the process without
transfers and a union bound, not a claim that conditioning on
no prior transfer leaves the bits uniform.

At K_u=k<D the mean number of steps until the next fresh
position, including the successful step, is (2m+1)/(D-k).
A center flip attempt needs its particular site and the fair
coin. Hence for either start, at all t,

    Pr(first transfer by t)
      <= (1/2) sum_(0<=k<D) 2^(-k)/(D-k)
          + t 2^(-D)/(2(2m+1))
      <= 2/D + 2^(-floor(D/2)) + t 2^(-D)/(2(2m+1)).          (225.3)

Split at floor(D/2) and use the geometric sums. Without a
transfer the histories remain different. Apply the event A0
to the two laws, losing at most the sum of their transfer
probability bounds. Thus even for t=2^floor(D/2) their TV
distance is 1-O(1/n^2). This includes any fixed polynomial
in N and the literal length. The statement concerns the
ideal line, not all possible subsequent noninjective maps.

For the other update schedule of the arc note, completely
refresh both sets of free mirrors before a fair center attempt
and refresh them once more at the end. Section 6 there gives
exact TV (1-h/2^(m+1))^t, hence at least 1-t 2^(-D-1).
Here the active sequence determines exactly its set of free
bits. On the first transfer the new active mask is uniform
on F_B and the old mask is forgotten at the next full dormant
refresh. Without transfer the two remaining laws are disjoint.

## 5. What changes the answer

* The all-arcs rule of Q220 **bypasses this cut**. In the
  right half of the active block move each of the two NOTs
  to its other slot by toggling the two copies of that same
  gate. The intervening enabled gates in the first two
  lists are only commuting NOTs. Repeat in the left half.
  Four legal nonadjacent edits suffice without any transfer.
  This provides a path, not a mixing theorem for all arcs.
* The ordinary heat bath on raw words allowing two adjacent
  gates to be replaced by any equally acting pair can swap
  the two initial letters directly. The old Q217 auxiliary
  walk, Hurwitz moves on transposition tuples and the
  transposition block chain in the project map are different
  graphs. No new asymptotic verdict on them follows.
* A recursive sampling algorithm is not itself a graph of
  transitions. To discuss its conductance one first needs
  a specified chain. A direct sampler need not cross a cut.

The minimal walk is therefore not a sufficient one-round
comparison rule in this parameter range. This does not rule
out rewrapping, nonlocal updates, a different initializer,
or a direct issuer. In particular neither the lower bound
nor its comparison proof is a claim about all of comparison B.

## 6. Reproduction and scope of review

On 146675c plus drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_narrow_transfer.py

[Results](narrow-transfer-results.json). The two example sizes
(n,d)=(11,2),(14,3) use respectively 40 and 48 gates. Checked
the literal words on all inputs, the two distinct initial histories,
all four bypass edits, and 16 and 512 distinct sheared marker
patterns. The geometric-sum estimate was checked by exact fractions
for d=2,...,8. The asymptotic conclusion is from the proof,
not simulation. [Review](discovery-resume/q225-audit.md) confirms
the argument, including the initially blank block. As noted there,
Q134 need not produce either of these starts.
