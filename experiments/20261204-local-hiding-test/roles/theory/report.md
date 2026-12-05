# Analytic audit of stronger local hiding

Date: 2026-12-04. Verdict: **reject broad polynomial statistical mixing unless
NP=coNP; retain computational hiding as unresolved.** This report independently
audits a sharper certificate obstruction found by the coordinator. It does not
supply an efficient distinguisher against the computational assumption.

## Target and conventions

For n-wire positive-control NCT gate words, products act rightmost first. K is
half-lazy; otherwise it selects a feasible length r uniformly from {2,3,4,5}, a
nonwrapping window uniformly, and an exact same-product length-r replacement
uniformly. Padding preserves the implemented all-state permutation. Dimensions,
padding length m and update count T are polynomial in the Boolean circuit size
and security parameter, not in 2^n. The public object is the complete word.

The supported broad class contains common-size canonical guarded-XOR lifts
L_C(x,y,z,b,a)=(x,y xor ([z=0]C(x)),z,b,a), as constructed and algebraically
verified in the preceding building-block audit. The finite-time laws, rather
than an unspecified global stationary law, are the target.

## 1. Polynomial overlap implies NP=coNP

**Proved implication (coordinator discovery, independently audited):** suppose
there are fixed polynomial padding and time schedules such that, for every pair
of equivalent supported canonical lifts W0,W1, the laws K^T(Pad(W0)) and
K^T(Pad(W1)) have overlapping support. Then NP=coNP.

Proof. Given Boolean circuits C0,C1 with common input/output sizes and a common
size bound, deterministically compile and pad their lifts. A certificate consists
of one finite gate word W and two histories, each of at most T updates, from the
two padded lifts to W. Encode each update by its window, length and replacement
word. This is polynomial information: a gate takes O(log n) bits and at most five
gates are specified per step; even encoding every intermediate word remains
polynomial in mT.

Every transition can be checked exactly in polynomial compact time. The old and
new windows together mention at most 2*5*3=30 wires. Outside those wires both
windows are the identity; checking at most 2^30 assignments therefore verifies
all-state equality exactly. This constant is enormous but independent of n and
input size. The verifier also checks boundaries, lengths, every unchanged gate,
and the common endpoint. Holding transitions can be omitted. Correct local
transitions imply equal endpoint permutations. By the canonical lift formula,
equal permutations imply C0 and C1 compute the same Boolean function, because
setting z=0,y=0 reveals that function. Thus the certificate is sound.

Conversely, support overlap supplies two legal length-at-most-T paths for every
equivalent pair, proving completeness. Boolean circuit equivalence would then
belong to NP. In particular, compare a Boolean formula F with the constant-zero
circuit: F is unsatisfiable exactly when their lifts are equal. UNSAT belongs to
NP, hence NP=coNP. This argument uses existence of certificates, not an algorithm
finding paths, and does not assume efficient mixing diagnostics. QED.

**Identity-endpoint sharpening:** the completeness hypothesis is needed only for
canonical lifts of UNSAT formulas against the common-size zero lift. All these
words compute the identity. Thus merely restricting the endpoint to identity
does not evade the obstruction if the supported start class includes all such
compact compiled words.

**Statistical consequences:** TV(P,Q)<1 implies support overlap. Therefore the
same NP=coNP consequence follows if every equivalent pair is even a constant
amount away from statistical disjointness. A common endpoint law at error
 epsilon<1/2 is sufficient, since pairwise TV is at most 2 epsilon. Negligible
error is much stronger than needed. Likewise, a polynomial upper bound on the
local graph distance between every pair of padded equivalent lifts would imply
NP=coNP without any mixing argument at all.

Under NP!=coNP, for every such fixed polynomial padding/time schedule there must
be equivalent supported pairs with disjoint T-step supports (unless coverage
itself fails). This permits two explanations: disconnected components or paths
longer than 2T. It does not distinguish them.

## 2. Scope and implementation details

The claim concerns uniformly computable fixed polynomial schedules with
worst-case coverage of all indicated canonical lifts. Typical starts, an average
case class, or equivalent pairs restricted to an efficiently generated subclass
need not give an NP verifier for all UNSAT formulas. A restricted family whose
full equivalence problem is already known to have short certificates escapes
this particular obstruction, but that is not evidence that it mixes.

The theorem is stated for the exact K laws. If an implementation truncates
rejection sampling and emits a shared abort symbol, overlap only at abort is not
a certificate. A constant statistical-overlap guarantee with negligible abort
still forces valid-word overlap; alternatively formulate the guarantee directly
for the exact laws. The certificate itself never permits an abort symbol.

The proof generalizes to other local rewrite systems whenever an update's
semantic validity is polynomial-time checkable and the compilation faithfully
encodes a coNP-hard equivalence problem. Locality is what makes that verifier
possible. It does not contradict a bound polynomial in N=2^n for the explicit
all-transposition model, nor does the compact Boolean compiler expand into only
polynomially many arbitrary point-transpositions in general.

The all-state canonical compiler is a dependency, proved in the previous audit.
No literature theorem beyond the elementary coNP-completeness of UNSAT is needed
for this implication. A direct reduction F versus zero supplies that dependency.

## 3. What is not refuted

**Unresolved: computational equivalent-description hiding M_R.** Computational
indistinguishability does not force overlapping supports. Public polynomial-time
samplers can generate disjoint computationally indistinguishable distributions;
efficient sampling alone gives no efficient support-membership test. Here the
candidate hard task would be identifying the origin of a word in distinct local
reachability neighborhoods. The history witness is an NP relation and need not
be efficiently discoverable or decidable.

Consequently, do not report the preceding implication as an attack proving that
our computational iO candidate fails. Instead it defeats the proposed generic
proof strategy of establishing broad M_R by worst-case polynomial statistical
mixing, under NP!=coNP. Any surviving broad computational conjecture must allow
instances whose descriptions remain statistically disjoint at the claimed
polynomial time while hiding that distinction computationally.

**No unconditional local invariant found in this role.** Sign, endpoint support,
fixed points and cycle type coincide for equal all-state permutations. The
canonical dirty workspace does not itself produce a syntax distinguisher once
only the final exact word is public. Finite relation invariants and exact-kernel
chosen-pair tests are owned by the other roles; their results are not inferred
here.

## 4. Schur-cover branch: unresolved, not evidence

A suggested additional branch uses the Schur double cover of A_(2^n). Large-wire
NCT generators have swap multiplicities divisible by four; a suitable lift may
preserve all short local relations while distinguishing some raw identity words
built from a double-transposition circuit A (for example A A versus A A^-1).
This would require a verified four-copy splitting lemma and globally compatible
choices of gate lifts; restriction of a cover to a subgroup being split does not
by itself establish that arbitrarily chosen lifts satisfy its relators.

Moreover, raw NCT disconnectedness would not automatically affect the canonical
image. Its QVQV construction is a commutator; differences between equivalent
computations lie in the dirty-z sector disjoint from Q's clean-z support, and V
has a controlled compute-copy-uncompute form. These features may neutralize a
central spin invariant. No claim is made without checking those algebraic
obligations, and no polynomial-wire algorithm for evaluating such an invariant
has been established. This branch is explicitly **unresolved**.

## 5. Initial weaker route and named source check

Before receiving the coordinator's sharper witness proof, I checked a generic
statistical-obfuscation obstruction: efficient samplers for compiled C0,C1 are
close when equivalent and have disjoint semantic supports when inequivalent.
This reduces equivalence to Statistical Difference (up to complement). Sahai and
Vadhan, *A Complete Problem for Statistical Zero Knowledge*, Theorem 3.1 and
Section 1.2/closure discussion, establish SZK completeness and containment in
AM intersect coAM:
https://web.cs.ucla.edu/~sahai/work/web/2003%20Publications/J.ACM2003.pdf

That route yields only a standard PH-collapse consequence. It is superseded here
by the project-specific, self-contained NP=coNP certificate implication. The
lookup discharged this named obligation only; no broad literature survey or
unverified impossibility theorem is being imported.

## Claim ledger

| Claim | Status | Assumptions/dependencies | Independent check | Action |
|---|---|---|---|---|
| Every <=5-gate local update has an exact polynomial compact verifier | proved | NCT gates touch <=3 wires | union <=30 wires; exhaustive local evaluation | retain |
| Broad polynomial support overlap implies NP=coNP | proved implication | correct canonical compiler, faithful padding, worst-case class coverage, fixed polynomial T | reconstructed two-history certificate and UNSAT reduction | reject statistical route under NP!=coNP |
| Identity-only broad compiled-start coverage suffices for obstruction | proved implication | includes every UNSAT lift and common-size zero lift | L_F=id iff F is identically zero | retain |
| Computational hiding forces support overlap | refuted inference | none | computational indistinguishability does not imply statistical overlap | do not conflate |
| Exact local-mixing computational M_R is broken | unresolved | would need efficient syntax distinguisher | none obtained in this role | retain open |
| Schur-cover invariant breaks canonical-image M_R | unresolved | splitting, compatibility, scope, efficient evaluation all unverified | explicit missing obligations above | do not promote |

No computational experiment was run in this role; there are no random seeds or
raw measurements to report. The finite truth-table bound is a completeness
argument for a hypothetical verifier, not a practical test implementation.
