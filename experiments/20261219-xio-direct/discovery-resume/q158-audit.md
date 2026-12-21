# Q158 review: bands, joint fixing, and transport

21 December 2026 on 146675c with the experiment delta.
[Q158](../load-bands.md) SHA-256
f9e0c6af98b82d60ecc5a399ac389323c16d008033316099b8ecb36764d85154.
**Keep: no blocking error found.** Independent single-reader
algebra and implementation review, not a check of the scripts.
Use Q158's December B parameters and hypotheses. No discovery
conclusion. This review uses the deterministic interfaces in
[Q142](../frequency-transport.md), [Q144](../local-winners.md)
and [local load](local-load.md).

## Rate and signal

* The empty probability at load <=H/2 is >=exp(-1/2)>3/5.
  At load >=H the cross terms in the denominator are
  nonnegative, giving <=1/2 even for a single large weight.
  With the inclusive 11/20 rule the bad tail has gap at
  least 1/20. The log moment exponent per draw is at most
  -(1/40)(1/20)+(1/40)^2=-1/1600. Thus K0 suffices over
  N times O(n) requirements. Include the literal-piece count
  in the same objective before any fixing. Its expected
  normalized contribution is <=1/4; the 1 in the denominator
  also pays for empty draws.
* With factors four there is at most one ambiguous band.
  At equality h=H/2 the pass is mandatory, and h=H
  forces failure. Thus the local predecessor test really
  finds the first pass, without scanning all cheaper-rate
  predecessors. The maximum h<=B ensures a final pass.
  Its predecessor costs only O(1+B/H). At H=1 a routed
  input has R=1; above that a failed predecessor gives
  h>H/8. No assumption of exact load estimation is used.
* A unique report's signed mean is the stated multiple
  of F; one factor applies even for opposite signs. The
  true lower bound is (1-rho)/(sqrt(8) D W sqrt(H)),
  at least 1/W_H for D>=4. A positive wrong score is
  bounded by 1/(16 D W sqrt(H)); negative scores already
  pass. These are simultaneous on the fixed routed class.
  The votes must be fresh relative to the pilots, as stated.
  Empty routed bands cause no problem.
* Exact checks of (158.1) must retain the sign before
  squaring. For the cap variant H_x/4<=R_x<=H_x gives
  sqrt(H_x)/32<=sqrt(R_x)/16; H_x<=4 needs no positive
  lower constraint on h_x. This is a sufficient linear
  test for supplied caps, not discovery of the caps.

## Joint accounting

Conditional on a unique reporter j, each other piece
through x is off. Unfixed pieces have their original
laws. A collision with the same j at a different input
is impossible. Sum the resulting bound rho b_(P(x))/H
against the mutually exclusive choices of first true
report. Their probabilities sum to at most one, without
conditioning on the list meeting any frequency guarantee.
Summing on X_H costs <=rho N/H since the pieces are
injective and P is bijective. This argument allows the
right side at an individual x to exceed one.

Write S_l=sum_(i<=l)(1+J_i). Every comparison charges
its candidate and list entry, so the scale cost is
q_r S_(t_r)+t_r S_(q_r), not just the first term.
Their expected sum is bounded by
2 K^2 W_H^2 (1+rho B/H) regardless of overlap. The
single joint objective in Section 4 starts below
o(1)+1/4+1/4 with the factor two included in Z0.
Products of conditional activation probabilities, and
per-pair convolutions on separate draws, suffice.
In particular the first-true event depends only on
earlier absences for that pair. No cross-input
independence or division by a zero reporter probability
is necessary.

There are <=2 K W_H candidate positions across scales.
One band predicate per position therefore adds only
the second term in (158.5). Indeed

    W_H^2 (1+rho B/H) = 16 D^2 W^2 (H+rho B),
    W_H (1+B/H)       = 4 D W (sqrt(H)+B/sqrt(H)).

Both fit O(D^2 W^2 B) for 1<=H<8B. Copying that
predicate per active piece would not be covered.

## Physical checks

The Q144 equality test is valid on the affine context
(c,z) for both guarded and original words. It has
linear-in-L price up to 2^o(n), and is applied **also
to unselected pieces**. An accepted safe edge has
unique primary labels and no other retained triple
can hit its destination. On a conflict, the conjugated
outer action is still just a triple; delete that
triple in the ideal comparison. This avoids assuming
the entire product is correct on the other primaries.
For fixed c all good outer triples are disjoint, and
the ideal product sends f to the right images. The
helpers are chosen only after selection. The sum of
4 rho N/H over bands is <=16 rho N/3. The four-helper
trajectory charge has no factor for either bands or
active pieces. Restoring deleted triples and their
inverse copies costs <=6e points; bad suffix pairs
add <=4e. Parity is even for the final repair.

The main term has exponent at most
1-6 eta+3 eta+eta/4=1-11 eta/4; the trajectory term
has exponent 1-3 eta/4 and dominates. Q142's assembly
parameters and finite conventions apply with slack.

**Interface detail.** Section 6's one-band version
can use the approximate feasibility output of local
load Section 2 directly: after halving, the true
bound 31/(64W) times (1-rho) still exceeds 1/(4W)
eventually and the wrong bound 3/(64W)<1/(16W).
This uses H=1, W_H=4DW directly; those rounded weights
need not literally pass the stronger input test (158.1)
at the original W. No comparable slack should silently
be assumed for a new nonlinear band search.
