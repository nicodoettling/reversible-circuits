# Q151. Private training columns and a public refit

21 December 2026, 146675c plus the current drafts. Scope: the
four-stream leaf, not a new bridge law or a change to comparison B.
[Contract](plan.md), [asymmetric bank](constructive-resume/omission.md),
[four-stream reduction](constructive-resume/four-stream.md).
Author argument. **Proved:** utility and a finite, static comparison
bound. **Unresolved:** the small price of the middle change needed
for unrestricted B. No comparison for the objects below is assumed.

## 1. Two fits instead of an order of row updates

Use exactly Sections 1-4 of the asymmetric bank through its (4).
All arithmetic below is binary. There are r actual slots, M addresses,
T projections, and d public features per projection. The initial
coefficient rows are Z_i and their targets Y_i. At m a teacher picks
the first projection l in fixed order with

    Z_il H_l(m) = Y_i(m)  for all actual i.

If any m has no such projection, declare failure. Equivalently, test
the r nonomitted individual projections against their own targets,
including helper 0 when available. Indeed, once all companions are
correct the parity completion is correct exactly when the helper is.
In particular no omitted projection coins are required. The order can
also be a separate public order per m, fixed before generating noises.

Draw h independent uniform addresses with replacement (M is a power
of two), called anchors. Fit new rows from scratch with common fixed
ties: for each i solve

    z_il H_l(m) = Y_i(m)      for l = teacher(m), m an anchor.     (151.1)

The incumbent witnesses consistency; the chosen solution does NOT
use it. On *all* addresses now compute the first l satisfying all r
rows of the new fit. Where none works, put a fixed column and restore
all r answers at this address by an override. Cap the number of such
addresses at B. Failure or excess uses a bounded common dummy. Real
can replace it by the clear evaluation for all slots. Only Real is
required to be exact on every tape. The simulated operation, including
the check for excess, uses the supplied answer string, not its key.

Keep only the ordinary shared fields, refitted rows, final column
choices, ordered overrides from Y including live flags, and output
instructions. In particular do not print the teachers, raw rows,
an elimination transcript or an initial cover. Keeping the anchor
locations themselves is harmless. Fixed wiring, field sizes and
zero-filled unused positions are mandatory. Final column choices
can be one-hot T-vectors. Thus this variant is within the price of
Section 9 plus its Section 8.1 repair term at B=ceil(M 2^(-v)).
All fits and address scans are polynomial in N=2^n.

## 2. Utility, including unused addresses

Put q=(r+1)Dp as there. Failure of any simultaneous clean projection
costs at most M q^T for each initialization and also for their joint
fully populated comparison. Conditional on the initial fields and a
successful teacher, each fixed tuple of fitted rows which fails at
more than B addresses even when allowed to pick the best common
projection has probability at most (1-B/M)^h to satisfy (151.1).
Every failed address would violate a training equation. There are
at most 2^(rTd) tuples; hence a bound for excess, without making
any independence claim about addresses' errors, is

    delta = min(1, 2^(rTd) exp(-h B/M)).                         (151.2)

Take h=ceil((rTd+2n) M/B) at the stated B>0 for delta <= exp(-2n).
This is a fixed-power saving on M at Section 1 parameters:
rTd <= 2^((8D+5)v+O_D(1)), v=floor(b/(1024(D+1))).
Alternatively take every address as an anchor once, with B=0,
delta=0. Clear fallback then still covers the initial failure.
One may replace rTd by the sum of the ranks of the row evaluation
maps on all teacher choices, or by a deterministic upper bound on
that sum, since equal teacher readings give identical training
constraints and any failure implies a wrong teacher reading.
For this refinement count the possible teacher-reading vectors
that are wrong on more than B addresses, not individual tuples.

## 3. Exact change-of-teacher probability

Use the middle coupling of Section 3: all r+1 independent slots
populated with their true projection coins. For each anchor m and
each projection l let

    S_ml = {j in {0,...,r} : P_jl H_l(m) != Y_j(m)}.

On joint success define c_m as the first l with S_ml empty. Let

    J = union over anchored m of { j : S_ml={j} for some l<c_m }.

Under omission o, the teacher chooses the earlier of c_m and the
first singleton {o} at m. Therefore for **distinct** o,o' the
entire anchor teachers agree iff neither o nor o' is in J. In the
only delicate case two different singleton holders can each
advance the same m, but then they select *different* projections.
The assertion is about teachers, not necessity for the final fit.
On agreement the fitted coefficients are identical, hence so are
the recomputed columns, excess decisions and complete unchecked
publications. This includes addresses not used for fitting.

Let R=r+1 and let G be the joint success event. In the genuine
comparison all r+1 keys are iid and anchors are independent. The
test defining S uses only individual readings; its joint law and
G are invariant under permuting the slots, despite the distinction
between parity helper and actual slots in the publication. Thus
for t uniform independent in 1,...,r (even for any fixed t here)
the unconditional charge on G is exactly

    rho = E[1_G (1-(R-|J|)(R-|J|-1)/(R(R-1)))].                 (151.3)

Equivalently this averages conditional couplings given the actual
keys, as required at this leaf; it does not assert exchangeability
after fixing their values. In particular the comparison continues
to include those keys. Ordinary changes outside this coupling
are the same as in Section 3: program the pad before installing
the helper masks and erase the selected masks only after changing
the teacher. Each stage can run the relevant postprocessing with
no coins for the omitted slot. Including Real's fallback, the
averaged gap is at most

    E eta_R + 2 T eps_L + 2 M q^T + delta + rho.                 (151.4)

Here E denotes the frame count in the first term. The ordinary
terms have exactly the parameters and nonuniform quantifiers in
Section 1. No averaging over a hidden target is used to suppress
the test's knowledge of its index. This is a leaf bound, not a
claim that an inverse-polynomial error suffices for the final
fresh-call experiment without the outer amplification.

## 4. What is still needed

For q<1 each fixed slot has probability at most Dp/(1-q) of
advancing a fixed address: projection l must hit the slot and
every earlier projection must be dirty. Hence rho <= 2hDp/(1-q)
for sampled anchors, usually vacuous at (151.2). Another bound
uses the input positions actually touched. Conditional on anchor
locations, let U be the union of their public input lists. To
change a teacher, some input error of one of the two named slots
must meet U in some projection. Thus rho <= 2pT E[|U|]. Neither
bound needs independence of addresses. In particular distinct
copies of the same address do not add holders to (151.3).

For a general incidence pattern even o(M) samples can see all
slots as singleton holders. We have **not** shown that (151.3)
is below the required constant, e.g. 1/(32 C0). It suffices to
control the actual probability of distinct refits instead. A
joint solution alone is insufficient. Unlike the sequential
criterion, (151.3) involves no evolving choices or proposal
rank histories. This is a possible entry point for a different
training rule, not a new hypothesis.

## 5. Checks and subsequent improvements

At 146675c plus the experiment delta, standard Python 3.14.4,
no randomness, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_anchor_issuer.py

[Script](check_anchor_issuer.py), [counts](anchor-issuer-results.json):
528,860 ordered pairs of omissions on small arrays admitting a clean
projection per column, with duplicate patterns allowed. All advance
sets and exact pair counts agreed. The 8,704 small refits use the
same deterministic first map on each training system; 448 needed
more than one repair, within the reading-class calculation. Checks
of binary identities, not of security or the asymptotic charge.

[Static review](discovery-resume/q151-static.md): the fixed public
orders above are independent of keys and errors. Choosing them before
sampling noise alone would not ensure symmetry for key-dependent
rules. [Second review](constructive-resume/anchor-audit.md) proves
that one shared rank suffices in (151.2) with the modified constants,
and that programming the helper at the start reduces the middle
event to a single designation. [Q152](last-fit.md) gives a different
adaptive selection in which not even teacher equality is required.
