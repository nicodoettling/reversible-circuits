# Q27: review and invariant polynomial centers

20 December 2026. **Keep, restricted.** Reviewed [Q27](../packet-labels.md)
at SHA-256 34b40b642bbe90aceb79d4739bb28b438dd2e4701caecec7e6e8519f7309d8dc.
Same parameters, positive NCT conventions, known tables, and December B
target. I see **no obstacle** to the count-and-position result. For the
abstract statement (24-27, 316), specify that center candidates come
with their AND/NOT circuits constructible deterministically in poly(N)
from the table. Bare existence of a shallow circuit for a tabulated
indicator would not give the compiler its formula. The Toeplitz case
already supplies this. At line 52 read "all proposed center candidates"
for "all proposed h".

## Checks

* Sections 1-2: the ceiling loss in the middle count is <=1. In
  F1-normalized coordinates the equation for the inverse difference
  indeed has a unique solution, depending only on the same input forms.
  Permutation indicators separate each witness edge at **both** ends.
  Label compression on unequal pairs preserves these two distinctions.
* Section 3: while the loop runs the exact witness score attains the
  strengthened objective by pigeonholing (i,v), using the whole i-th
  indicator for invariance. The weights proof gives mean normalized
  constraint score >=-gamma-log(2N^2+1)/(t gamma)>=-2 gamma.
  Rescaling loses <=delta/2. With gamma=R^-166/16 the round count is
  O(n R^332), below R^340 eventually; clearing common denominators
  gives polynomial bit lengths even across all rounds. Coverage costs
  at most R^11 scores, each contributes <=16 R^9 shifts by absolute
  norm. The max is delta-stable, so averaging over the threshold gives
  <=32 N R^-136 mismatches, including shifts whose partners leave S.
* Section 4: a marked destination receives <=|S| eligible edges. Thus
  marking its neighboring sources once suffices; no propagation through
  their other neighbors is needed for the two uniqueness tests. Both
  stars at each relevant edge correspond for an unaffected source.
  Discarding the lists and their partners costs <=2 R^44 B points
  eventually. Applying transport in both directions gives bijectivity
  on the retained lists, including fallback keys.
* Section 5: the remaining coordinates of an unseparated nonzero
  difference are uniform nonzero strings under invertible completion.
  Cauchy-Schwarz costs sqrt((N/R^40) N R^22)=N R^-9. Low rank bits
  suffice only forward on kept sources; the inverse's full rank check
  handles overflow. The formula depth budget has slack: the monomial
  bound has log2 <=(110+o(1))a, and 24 times 4 times 400a fits the
  counting bound. Two assignment stages and the rank/multiplex stage
  fit 300000a+O(log n); 600000 eta<1/16. In PS the slices partition
  one whole side per stage, not once per tag; corrections can be made
  before specializing the tags. The limiting saving b0/2=eta n/96-O(1)
  exceeds k.
* Section 6: clipping keeps prefixes, hence their common length loses
  at most twice the total overflow. A self-partner list is fixed
  pointwise by order preservation. The two-image parity adjustment
  costs at most four further disagreements by conjugation. Q24's
  assembly with d=floor(k/100) has d=eta n/25600-O(1), enough for
  (27.2). These checks use the earlier deterministic routing and
  sparse even repair as in Q27; no new premise.

## A weaker sufficient position test (proved here)

For the same price one may replace **both** occurrences of the
center/miss allowance N R^-1/4 by N R^-1/128 throughout. Stop the
cover at twice this new allowance. The half-mass pigeonhole and every
score and mismatch estimate are unchanged. Only the list count and
interval price increase, to O(N R^-1/128) and poly(n) times that,
respectively, still below the required scale since k<=a/256.

Compute the binary space of all degree <=4a functions p on the input
with p(Cx)=p(x), by solving the homogeneous evaluation equations.
Compress its vector of basis values to <=3n linear combinations by
Q27 Section 2's deterministic halving on <N^2 unequal pairs. Call
the resulting invariant signature L(x). Suppose for all but at most
N R^-1/128 / 2 points the values L(S_i x) include at least
2^floor(a/32) distinct signatures. No S_i is needed in the algorithm.
Try the inverse images of zero under all biased Toeplitz hashes of L
to floor(a/64) bits. For each such good x take one representative
per distinct signature. Pairwise independence and the variance bound
of Q27 give expected missed fraction on those points at most
2^(floor(a/64)-floor(a/32)). Expected center fraction is
2^(-floor(a/64)). Their sum plus the exceptional fraction is below
R^-1/128 eventually. Thus one listed candidate meets both bounds.
Its indicator is invariant. Computing the signature monomial sums by
balanced XOR trees and then hashing has depth <=1000a+O(log n)
(one XOR costs <=6 AND/NOT levels). Allow this in place of a+O(log n)
for the center test: even adding 1000a per assignment to the final
chart depth retains 2(302000)eta<1/16 and all the routing margins.

In the split application let C'=F1 C_b F1^(-1) in the normalized
coordinates. It now suffices, separately for d independent b, that

    dim ((K+U(C'))/U(C')) >= floor(a/32).

Indeed choose an a-space of K attaining at least that projection
rank. Every linear form l annihilating U(C') gives the invariant
p(x)=l F1(x) of degree <=4a by the common control forms. Together
these distinguish that many bits among F1(x)+u, so L also distinguishes
them. No coordinate change is sought. This weakens (27.3) since
U(C') is contained in E+U(C_b) after normalization. It can also use
nonlinear invariants through the direct signature criterion.

**Still open:** no argument that K projects nontrivially even in
these coordinates or that sufficiently many signatures must occur
for every short spelling. In particular hashing all raw x instead
would lose the invariance needed in Section 4.
