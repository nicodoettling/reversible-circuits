# Q218 independent audit

21 December 2026 on 146675c with direct drafts.
[Q218](../rewrite-balls.md), [Q217](../marker-bath.md),
[contract](../plan.md). **No blocking error found for the
specified two-letter alphabet and edit metric.** Positive
n-wire NOT/CNOT/Toffoli, distinct wires, rightmost acts first,
n>=12 here. This is a label accounting proof, not a result
about arbitrary issuers. I did not perform any security tests.

## 1. The lift and the two-letter cases

Identifying equal letters is important. A one-row marker is
erased, not treated as a sheet-zero marker. Larger markers
move a multiple of eight points and change all three low
coordinates somewhere, so are neither double swaps nor
ordinary gates. At n>=12 ordinary nonidentity gates move at
least N/4, also disjoint from the sparse letter category.
The lift assigns a bijection of the two-sheet set to every
letter, so disagreements are unchanged by arbitrary common
left and right words.

* Ordinary actions of length at most two: the increment
  polynomial of the second gate can substitute a quadratic
  into at most one control, giving degree at most three.
  At a top monomial of a nonzero bit difference the parity
  over its free coordinates stays one for each fixing of
  the rest. Hence >=N/8 disagreements. The coarser original
  control-set argument works too. Two NOTs or a sole NOT
  give the translation vector. With a NOT and a non-NOT
  the result is not a translation; zero goes to the NOT
  direction, or to two ones precisely for NOT then a
  CNOT controlled by that direction. The linear part in
  that case identifies the NOT. Without NOT, zero stays
  zero. This proves the claimed parity assertion for the
  ordinary part, including blanks and cancellations.
* Erase d>=1 sparse letters on both sides in total. The
  base disagreement is <=4d by bi-invariance. With only
  ordinary letters left this forces equality, including
  sheet parity. With only markers left only sheet zero
  contributes, and d<=2 suffices; d=3 leaves at most a
  single marker, so the multiple-of-eight argument improves
  twelve to eight. At d=4 nothing remains.
* In the mixed erased case one gate approximates a product
  of markers to <=4d, or a marker approximates a product of
  two gates to <=4 with d=1. These comparisons follow by
  multiplying the equality on both sides, including when
  the isolated letter is between two others. A coordinate
  not targeted among the three low bits changes at 3 and
  4 in each active row. Hence at most 2d rows of that
  marker product are active; the gate product moves <=12d
  points. For one gate this contradicts N/4. For two gates
  it forces identity, still at distance >=8 from the
  remaining larger marker. Thus no such mixed edit exists.
* With d=0 one marker cannot equal three positive gates:
  three distinct low targets are necessary, and the first
  changed bit on all ones cannot be restored. One gate
  cannot equal a marker product. With two of each, both
  markers on one side or the same mixed order on both
  sides forces marker equality and gate equality: a
  nontrivial product of the two markers needs all three
  targets. The equalities lift, including the case of two
  identical X gates. Only the crossed order remains.

## 2. Crossed order

In g A = B h, on all ones, h changes one bit and B can
only move the resulting low label at 3 (to 4). That would
give two changed bits rather than one. Thus g,h have the
same target. For a low target the active-row proof checks
direction, not just the supports. For each transposed edge
of h, the two endpoint displacements by T must agree if
T h T is to flip that same target. Displacement 111 occurs
only at 3 and 4, not neighbors. Displacement 001 occurs
only at the neighboring 0 and 1, so any such edge is fixed
as an unordered pair. The other edges are pointwise fixed.
Thus g=h, and X is excluded by its edge (2,3) on any active
row. A row with exactly one active marker is impossible.

For a high target fix the other high bits, not the target.
The low controls on 2,5,6,7 give respectively, for the zero
function and then the seven allowed monomials by bit mask,

    0000 | 1111 0101 1011 0001 0111 0101 0011.

The only collision is masks 1 and 5, differing on 1,3.
As the two high-target gates commute, D=g h is involutive,
and g A g=B D implies B D is involutive too. Thus B and D
commute. A D-moved point fixed by B would be sent only to
its opposite high target by B D, impossible for g A g:
any movement there changes a low label. Hence every point
of support D must be B-active. Commutation forces B to
preserve that support. This excludes 1,3 since their
partners 0,4 are absent, even allowing the activation of
B to depend on the high target. So g=h, necessarily not X.
The crossed equality therefore holds on sheet zero by its
original action and on sheet one by equality of the gates.

## 3. Consequences and change of moves

The two identity spellings are indeed identical on the base,
with unequal sheet shifts. In a wrapped line the nontrivial
marker acts on opposite sheets, for distance 2(N/2)=N.
The proof gives the stated N/8 edit lower bound. On a
fixed padded line a midpoint exists exactly at distance
<=2s for intersection of radius-s balls. The ideal walk
can hold and so reaches every point of the ball with
positive probability; this alone gives no useful rate.

The three-slot identity X_c CNOT_(c,j) X_c = CNOT_(c,j) X_j
is valid because it changes the control to its complement
and restores it. Its reverse ordering is also a legal triple
replacement. Thus a full triple refresh really can perform
the proposed shortcut; it need not decompose into pair moves.

The [binary nonadjacent update](arc-issuer.md) goes further:
there is an O(m) path for every pair of wrapped m-slot
templates, not just the two identities. In the example the
simultaneous toggle of the two centers has lifted cost N
when the separating subword has odd X parity and identity
base action. This explains exactly why the eight-point
charge does not apply: the held word between the two edited
letters is part of the equality being used. There is no
conflict with Q218's result for adjacent replacements.

## 4. Mass bound and scope

The added Section 4 checks out for the ideal Q217 kernel.
There is no extra lazy coin. At a specified position and
class of size h the transition to a specified pair has
probability at least 1/((l-1)h), including the old pair.
Thus D=(l-1)|alphabet|^2 suffices for every step and hold.
Pad a connecting path of length <=L to exactly 2r,
r=ceil(L/2), and follow the first half from one end and
the reversed second half from the other. The **same** state
has mass >=D^(-r) in each law; take the minimum, not the
product. Further common steps contract TV. This statement
does not require a uniform distribution on either ball or
a reversible implementation of the capped integer draws.
The numerical bound is on the ideal fixed-step laws; a
generic negligible-error coupling need not preserve such
a tiny lower bound. Conversely a variable path length
strictly below N/16 on every tape still places the two
example supports in disjoint preprinting sets, by adding
the two actual lengths. Nothing here compares printed laws.

For the distinct nonadjacent rule [Q220](../arc-balls.md)
Section 1 improves the path in the role note by changing
the dormant right mask directly. Its shorter midpoint
similarly gives a lower bound, but not a polynomial rate.
The audit uses the proofs, not the finite checks in Q218.
