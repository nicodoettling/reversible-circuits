# Q16 selected views: independent review, 2026-12-20

**Keep, conditional on utility.** Reviewed [Q16](../selected-views.md)
SHA-256 `d06044c2e16f692855c0f9dcf087b22a5a4190a98fed85394f683eedaca6703d`.
The mixed-square compiler, length and fresh-call bound check out.
The first open step remains (16.1) uniformly over the allowed tables.
This is the [December B](../plan.md) scalar stage only. No new premise
or result about the outer conversion.

## Mixed winners and price

At 24-46 take a common bounded-fan-in Boolean decoder of depth o(n)
as in [Q9](../common-affine.md), not arbitrary unbounded gates.
Pad the H heights to a common public bound, zero-extending unused
coefficient entries. Use a fixed offset layout, padding to a power of
two if needed. The rule at 81-92 assigns labels only to independent
columns; skipping a dependent inconsistent label is harmless because
the compiler tests the actual decoded table, not a consistency claim.

**Proved (114-142).** For fixed S, the row lookup on i precomputes
the winner indicator times its coefficient for each (v,L). The column
lookup precomputes the H_v monomial. Only v=t(i) contributes. The
line bits then multiply this entire XOR, giving precisely the selected
functional, even when labelled tables differ between trials. Compile
the C table by copying the winner's *whole square* of line XORs, not
by recomputing from corrected bits. Its address count per slope is
(I/B) Q M = IM/Q, with a binary linear line index. No trial index
enters that lookup. There are at most 2^127 slope subsets. Using
[the binary report](../binary-route/report.md):181-229, parity takes
constant copies of the concatenation via involutions, and the outer
products take constant depth. Thus C has neither the A factor nor
the monomial factor. All products act on all five states, rightmost
first. Global (square, local row, original column) live matches are
disjoint and flip the decoded bit by parity, costing poly(n)(I/B)T.

With decoder copies the three terms at 136 are correct. Relative
to IM the first saves at least min(a,log2 M)-512dm-m-O_d(1)
>=511m-O_d(1); the second saves floor(m/2). Also
(I/B)T <= IJ 2^(-m/4)+I/B. Since M=J 2^o(n), m=Theta(n) and
m>=8 xi h-1, the stated log bound and padding fit. These price
bounds and all-tape correctness do not require (16.1). Generation,
basis extension and full verification are bounded poly(N) for fixed d.

## Conditioning

* **94-112.** For fixed f couple the entire trial sequence, including
  list selection, using common coins. Each fixed square sees independent
  trials, so its all-miss probability is <=exp(-2^(m/2)) by (16.1).
  Squares can be correlated within each trial. The first-winner choice
  need not preserve any unselected law. The common failure event alone
  permits different direct fallbacks. Union over squares and q0 fresh
  calls gives the displayed TV bound, with no factor two. Equal inputs
  here means equal tables with the same public parameters. No private
  length, topology or source-dependent tie breaking may enter a trial.
* **150-195.** Fix the pre-sample data satisfying both conditions
  simultaneously and choose the proof witnesses there. With s iid
  draws shared across rows the expected number of sampled disagreements
  is <=s B 2^(-223m)<=2^(-2m). When none occur, the retained labels
  agree with the witness throughout the sampled span. Separately, among
  s+1 draws, indispensable occurrences in the chosen subspace are
  independent as vectors and number <=r_i; expected outliers number
  <=(s+1)q_i. Exchangeability gives the stated miss bound even with
  duplicates. Markov on the average miss fraction costs <=2^(1-m/2).
  Union these errors, without conditioning the second estimate on the
  first event. A decoded error needs some wrong bit in its own disjoint
  block, and E(2^(-223m)+2^(-m/2))<=2^(-m/4) eventually. Conditional
  pass probability exceeds 1/2, sufficient after the pre-sample factor.
* **199-218.** Replace "only if" by "it suffices that": this is a
  sufficient transfer with slack, not a necessity. The displayed
  B(eps_L+eps_G) applies to a square-local pass rule as in that example.
  Keep A0 in the joint draw, generate H0 from it, switch each light
  row seed using that same A0, then switch the uniform-seed generator
  arrays, and use Q9's exact simulator on the fixed outputs. Do not
  condition an outside comparison on a realized A0, sample or winner.
  For a rule using other squares' G as allowed at 43-46, transfer the
  entire needed array instead (I rows suffice in this example).
  Either polynomial loss times negligible in N is o(2^(-m/2)).
  This compares the one-trial pass predicate, not selected releases.

## Row qualification

At 143-146 the smaller per-row cap needs a **row** success bound.
A square can pass while all its errors concentrate on one row,
since T>=J eventually. If a random common G is reused across trials,
marginal success alone does not give a product tail; use deterministic
G or a conditional bound given all shared randomness, charging any
exception once. With common C one can instead minimize each row's
decoded errors independently and retain the original pooled square
cap: the sum of the minima is no larger than any trial's square total.

**Optional extension, proved.** Even for different G, partition each
square into R=2^floor(m/4) fixed equal groups by row bits. Pick a
minimum-disagreement trial per group, breaking ties by index. For
each group copy its winner's line data for the *entire* square,
including contributions of rows outside the group. Query by group
as well as square, line and column. The C cost becomes R IM/Q,
still saving m/4-O(1) bits. The coefficient formula uses the group
winner with no additional factor. Keep one pooled T per square and
fall back only if a sum of group minima exceeds T. This event implies
that no single trial passed that square, so the original bound holds.
Alternatively it suffices to have (16.1)'s probability per group at
cap floor(T/R), taking a union over (I/B)R groups. This permits
complementary winners; no general success estimate is inferred.
