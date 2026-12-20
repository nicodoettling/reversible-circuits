# Q28. Removing invariant centers by separating the tag differences

20 December 2026. **Author proof, restricted, unconditional.** Same
positive NCT model, source promise and conventions as [Q27](packet-labels.md).
Keep eta,a,R from there. Put s=floor(a/1024), H=2^s. We use a
different sufficient condition. No requirement that C preserve
any particular subset or linear form.

## 1. Statement

Let C be an even involution on n-bit strings. Suppose a surjective
binary linear map h to s bits occurs in a deterministic poly(N)
list from the table. For each s-bit i suppose a permutation S_i
exists with

    C S_i = S_i C,          h(S_i x+x)=i for every x.               (28.1)

Its displacement takes at most R^2 values and is a function of
at most 4a linear forms of x. The forms and S_i need not be given,
nor need there be a composition law on i. Then C has deterministic
table-only exact synthesis on n wires at cost poly(n) N/H, in
poly(N) work.

Apply this to C_b=P^(-1) T_b P for floor(s/100) independent b
using Q24 Section 2 with k=s. This gives the full December B
conclusion on the qualifying endpoints, including identical words
for unequal lengths and any number of fresh calls, with eventual
public length for example 2^floor((1-eta/200000)n). As in Q27
verify, cap, pad with fixed conventions and fall back on the
other endpoints without the comparison guarantee. The slack
from s/100=eta n/102400+O(1) suffices for the stated exponent.
The finite exceptions include the n=1 parity convention.

For instance in the Q27 Section 1 split, let E0 contain E and
be available in a polynomial table list. It suffices that

    dim ((K+E0)/E0) >= s.                                         (28.2)

Try all s-subsets of a basis of the annihilator of E0. One has full
rank on K. For it select a u in K over each i in the proof and use
S_u there. This does **not** quotient by U(C_b). In particular,
if E itself is available then dim K-dim E>=a/2-2 suffices for
(28.2) at the count n+floor(a/4) from Q27. The same holds for
any available superspace of dimension <=2a+floor(a/4) at that
count. Examples include arbitrary affine gates with the normalized
initial target directions concentrated on that many ordinary
coordinates: enumerate coordinate subsets. The controls may use
all wires. Neither E nor K must be reconstructed from the input.
This does not show a universal list when both are arbitrary hidden
subspaces.

## 2. A transport to each tag

Compute the separating labels of Q27 Section 2 once. For each i
perform the score construction of Q27 Section 3 with these changes:

* No center condition in D_v. Require h(v)=i and full row and
  column uniqueness. Restrict **all** dictionary atoms to shifts
  with tag i.
* Cover **every** source, stopping only on the empty set. At each
  step the single indicator of S_i is a witness; one shift covers
  at least 1/R^2 of what remains. The Q27 parameters are enough.
  In particular C-invariance is required of the scores on the
  full edge space, not just where both shifts have tag i. The
  witness itself has support inside the allowed shifts.
* Define eligibility by the threshold alone. The maximum is zero
  off the allowed shifts. Thus the same averaging argument gives
  at most N R^(-130) ordered mismatches, even though C can change
  a displacement's tag. Eligibility implies tag i without further
  filtering.

Apply row and column uniqueness among eligible labels and take
the least remaining in the row, just as in Q27 Section 4. Every
source has one and none needs fallback. Call the resulting map
q_i with key l_i. It is not necessarily a permutation. It has

    h(q_i(x))=h(x)+i

exactly. Its displacements are in a list of size <=R^21. Within
each destination the keys are distinct. Off a C-stable set of at
most N R^(-100) sources,

    q_i(Cx)=C q_i(x),            l_i(Cx)=l_i(x),                    (28.3)

by the same incident-star argument as Q27. Unite the exceptional
sets over i to get a C-stable set B of at most H N R^(-100)
sources.

## 3. Which intervals to swap

In the compiler compute the table

    g(x) = h(x)+h(Cx).

This is C-invariant by involutivity. It is **not** a bit predicate
used in an assignment formula. For each public tag difference g,
separately, use the assignment and keys

    i_g(x)=min(h(x),h(x)+g),     z_g(x)=q_{i_g(x)}(x),
    key_g(x)=(i_g(x),l_{i_g(x)}(x)).

Use a fixed lexicographic order. The destination has tag 0 or g,
and the keys are distinct within a destination. Each assignment
has at most H R^21<=R^22 possible displacements. Each bit can be
computed by the Q27 small formulas in parallel over i followed by
a multiplexer. The extra depth O(s+log n) fits the Q27 chart
bound (or use 400000a+O(log n), still sufficient).

At every x outside B put i=i_g(x), z=z_g(x). By (28.3),
Cz=q_i(Cx), so h(Cz)=i+h(Cx). Consequently

    g(z)=g(x).                                                     (28.4)

This holds **even if g(x) is not g**. If g(x)=g then
i_g(Cx)=i_g(x) and the assignment and key transport to Cz with
the same key. Thus a list at a center with g(z)=g contains only
the intended sources away from B. Every intended source off B
belongs to one of these lists. This prevents a false swap from
a trial for the wrong difference.

Use the Q27 bin chart independently for each g. In that chart
use only list pairs with g(z)=g, discarding lists hit by B and
their partner lists. The discarded mass is <=2 R^22 |B| per g.
On the other intended pairs take the common prefix surviving
clipping and swap the corresponding two intervals, acting by
identity elsewhere. They are equally ordered, by both directions
of (28.3)-(28.4). The g=0 case includes the possibility of a
list paired with itself; transport in that case fixes its members.
Conjugate by the chart. As in Q27 this agrees with the ideal
permutation acting by C on g(x)=g and by identity elsewhere up to
the discarded mass, twice the bin overflow, the possible four
parity points, and the interval implementation discrepancies.
For the bin calculation the maximum list size is still <=R^22.
The formulas enumerate at most R^22 shifts, still <=R^62 proposals
in one bin. Neither g(x) nor a lookup on C appears in the chart.
The decisions which intervals to swap are made in the compiler.

## 4. Total cost and errors

Crucially one does **not** pay H times the number of sources
in tag zero. A center z used for the difference g has h(z)=0
or h(Cz)=0, and g is forced to be g(z). Across all charts there
are at most 2N/H such centers in total by surjectivity and
bijectivity. The number of interval pieces is O(H+N/H), counting
the gaps. This bounds both their implementation cost and their
discrepancies up to polynomial factors by Q25 Section 2.

There are H charts and their inverses. Together their cost is
poly(n) H N/2^floor(a/256)<=poly(n) N/H. The other discrepancies
sum to at most

    H (2 R^22 |B| + 2 N R^(-9) + 4) <= O(N/H).

The ideal permutations have disjoint moved sets and product C.
Their individual parities are irrelevant; all actual words are
even. Add errors by bi-invariance and correct once, against C,
by Q24. This proves Section 1.

**Open step.** The affine gate count does not itself produce h.
This route allows arbitrary motion of the tags by C, but requires
short commuting witnesses with the specified tag shifts. In Q27
the opposite tradeoff is made: the centers are invariant and no
common tag action of their witnesses is required.
