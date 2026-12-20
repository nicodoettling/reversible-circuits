# Which four-gate changes survive a split challenge?

**Verdict.** Keep the proposed modification for further testing. The original
asymptotic cubic assumption and the modified one remain unresolved. The
chosen diagnostic has measurable conditional leakage on reduced instances.
Its unconditional advantage is tiny because the public event is rare.
The modified compiler eliminates the tested relay examples exactly, including
an overlap that defeats a simpler preprocessing rule.

## Original game and the issue with averaging

Use the [split game, §2](../20261218-123555-decomposable-toffoli/proof.pdf).
Products act rightmost first. All gates are ordinary positive Toffolis.
Write H = U⁻¹V for a public uniform eight-letter identity on the n−1 data
wires. P,Q are arbitrary public data words and D implements T(7,2→0) by
the four-letter relay with intermediate wire 1. Compare scrambling of

    W(U,V) = (P U Q)⁻¹ D (P V Q)

with scrambling after one uniformly chosen side is privately resampled
at its four-gate product, including self. The input length is κ, and
|P|+|Q|=(κ−4)/2−4. Scr appends κ copies of T(0,1→2). Each of M³ attempts
at M=2κ holds with probability 1/2, else redraws a uniform nonwrapping
window among M−3 from its complete same-product fiber on all n wires.
The full ordered word is released. No noise, thinning, burn-in or history.

The intended regime is even n≥26, κ=n⁴. At the smallest such instance
a full trajectory costs 763,431,653,293,457,408 attempts. The checks
below use n=26 and smaller κ, with the full cubic duration for those lengths.
The code samples unbiased integers under the independent-bit model.
As in the original proposal the bounded-time version can cap each uniform
integer draw at κ² attempts and hold on exhaustion at negligible TV cost.

Let A=T(3,4→5), C=T(6,5→7), u=ACAC. Fix Q empty. In written order the
gates of P are T(1,2+j→3+j) for j from zero to κ/2−7. Accept just when
H=u⁻¹u and A or C occurs somewhere in the released word. This uses only
the public challenge. Since H has the same marginal in both worlds and
the test rejects every other H, its **exact** signed advantage equals

    (hit probability before hidden update − hit probability after it
     conditional on H=u⁻¹u) / J,

where J=174,870,761,752,854,600 is the number of eight-letter identities
on 25 data wires. We estimated the numerator by sampling this conditional
law directly. We never supplied the secret side or replacement to the test.
In the comparison arm the challenger redrew an actual uniform half.
The self cases were retained. This is different from comparing two
arbitrarily selected diagrams.

| κ | Trials per world | Original hits | After update | Conditional gap | Estimated public gap |
|---:|---:|---:|---:|---:|---:|
| 26 | 1,024 | 313 | 167 | 0.14258 | 8.15 × 10⁻¹⁹ |
| 40 | 256 | 90 | 52 | 0.14844 | 8.49 × 10⁻¹⁹ |

The independent-trial simultaneous 95% Hoeffding intervals for the
two conditional gaps are [0.0772,0.2080] and [0.0176,0.2793].
The factor J is polynomial in n because the first seven letters determine
the last. Thus inverse-polynomial leakage on this event at the intended
asymptotic scale would matter. The finite examples do not establish that
hypothesis. Ordinary random sampling is poorly powered for this detector.

## A short-time result at the intended dimensions

**Proved by the following argument.** With the same public event, test
only whether the first output gate is C. For t≤M attempts this gives
advantage Ω(1/J) for all sufficiently large n, even at κ=n⁴. Choose P
of the required length, Q empty. Let h=(1−1/(2(M−3)))^t, the probability
the first window was never active. On the original input the first letter
is C. When the left half is refreshed, the probability q that the new
first letter is C is at most 1/3. Permuting the three controls 3,4,6
preserves the product and acts transitively on three distinct choices
for that letter. Hence the difference of the original and left-refreshed
acceptance rates is at least h−(1−h+qh) ≥ 5h/3−1.

For a right-only refresh the initial differences are in the last four
input slots. Couple all windows and random coins. A disagreement can
advance left by at most three positions through one of at most three
straddling windows, with probability ≤3/(2(M−3)) per attempt. Reaching
slot one takes at least (κ−4)/3 advances. Their expected number through
time M is O(1), so the probability is O(1/κ) by Markov's inequality.
Average the two sides. The conditional gap is at least
(5 exp(−1/2)/3−1)/2−o(1)>0.005−o(1). Divide by J. The truncation
error is negligible. This argument gives no bound at M³.

## Modification and the failed alternatives

**Keep the output length fixed.** Normalize each data word without the
hidden location. A relay is XYXY or YXYX with X=T(a,b→r) and Y=T(c,r→t)
on five distinct wires. Both words add abc to t and restore r. For
fixed controls and target, three choices for c, d−4 choices of r on d data
wires and two orders give R=6(d−4) representations. The 25-wire fiber
has size exactly 126 by the prior [audited conditional sampler](../20261218-113701-public-identity-test/report.md)
and all 126 distinct realizations are checked explicitly. The construction
only relies on the stated replacements.

1. A single-target algebraic rule in normalize.py passed all tested relay
   replacements at its protected wire but can leave different words at
   another target. It also incurs substantial padding. Moving the tested
   target to 9, with P as in shifted.cpp, gave 358 versus 213 hits out of
   768 each on the original walk. We did not run that test on the enlarged
   padded circuit.
2. A greedy contraction of relays on every target, followed by cancellation
   and reordering of commuting gates, misses overlaps. With F=T(10,11→3)
   and P ending in F A F, the word P u has two possible contractions that
   share A. For this test C targets 9. On the three starts W(u,u), W(u,v),
   W(v,v), where v uses intermediate wire 8, presence of C after the
   greedy pass and walk gave 307, 118 and 14 hits out of 512 per arm.
   The first two differ in one window before preprocessing. Adding
   three-letter contractions covers this example but fails on prefix A F.
3. **Recommended candidate.** Use the exact bounded search in regions.py
   before the greedy pass. Start with one part per letter, each storing its
   reachable words. If a length-four window crossing parts can be a relay
   for some concatenation of stored choices, merge the touched parts,
   exploring all relay replacements within the merged substring of the
   original word. Search breadth first. At more than R² distinct words
   freeze that part unchanged and exclude it from later merging. Always
   choose the leftmost crossing first. When done, replace each completed
   part by its lexicographically least reachable word. Apply compact.py,
   which contracts relays, cancels equal letters through commuting ones,
   orders independent operations and re-expands with a fixed intermediate
   wire. Fill unused slots with equal pairs. Denote the result by B(A).

**Why the search is valid.** Each completed part is the complete orbit
under the allowed internal substitutions. Disjoint parts can realize all
combinations independently. If no search overflowed and no crossing is
possible, the product of those orbits is closed under every relay edit.
It contains the starting word and every member is reachable. Therefore
the concatenation of the separate minima is the minimum of the entire
orbit. This is independent of the starting representative. In fact if
one such partition completes, a run from any word in that orbit cannot
cross its part boundaries or exceed its cap, by induction on merges.
Any internal orbit embeds into the corresponding completed part orbit by
holding the rest fixed. Frozen cases have no general equality guarantee.
Three repeated relays already allow R³ independent implementations before
accounting for overlaps. The cap deliberately leaves a residual problem.

Every substitution, reduction and padding operation preserves the action
on arbitrary wire assignments. The canonical output has the original
length. At most L−1 merges occur for L letters. Each crossing test uses
at most four parts with R² choices each. The search visits at most R²+1
words per merge and has at most LR immediate edits per word. This is
polynomial in n and L, though the reference implementation is costly.
It has no input telling it which position or pair is being challenged.

## A security assumption with a constant hybrid cost per edit

On a promised input W, select one data half fairly, undo its syntactic
inversion if necessary, obtaining A. Use B(A)⁻¹ D B(A) as the new start
for the same padded cubic walk. Both halves originally have equal product,
so this cannot change the permutation. On compiler outputs the halves agree.

For any public P,Q,u,v with u,v four data gates each and identical product,
ask whether a polynomial-size nonuniform distinguisher can tell the
modified output from W(u,u) from the output when exactly one uniformly
chosen copy is changed to v. The sign of the comparison can be chosen
by the test. The changed side stays private. The obfuscator sees only W.
Require advantage ≤ ε=2^(−κ^α) for some fixed 0<α<1, for all sufficiently
large even n, uniformly in the public data and polynomial advice independent
of fresh coins. If B(PuQ)=B(PvQ), the laws coincide exactly at any walk
duration. Only the remaining pairs need an assumption.

**Conditional implication.** Let μu, μv be the two diagonal output laws.
The single-switch law is exactly (μu+μv)/2. Hence every diagonal gap is
at most 2ε. This avoids the large J factor in the earlier random challenge
by asking for a stronger, directly testable worst-case guarantee. Using
the earlier [compiled path argument](../20261218-110716-four-gate-hybrids/proof.pdf)
and [conjugated readout](../20261218-123555-decomposable-toffoli/proof.pdf)
gives iO conditionally with loss 2·2^k poly(S,κ) ε for k inputs, size S.
Polynomial enlargement of n absorbs the exponential hybrid count. The
path argument awaits independent review. This is a new assumption, and
the exact preprocessing guarantee covers only part of its domain.

## Validation and remaining risks

All 126 alternatives at both target wires, every cut of the chosen paths
at κ=26,40,52, and the 251-word overlap orbit reduce to the same respective
representatives. The 11,088 path instances and the overlap checks compare
literal words before scrambling, so the resulting distributions agree for
every later schedule. Exact small-orbit comparison passed on 3,604 words.
Independent truth-table checks also passed on 1,500 random contexts and
all 128 initial assignments each for the final normalizer.

The controlled-swap relation ABA versus BAB with A=T(3,4→5), B=T(3,5→4)
and a common fourth gate survives the normalization. At reduced κ=26,
presence of at least three A letters fired zero times in both arms of
1,024 trials. A fresh presence-only test gave 5 versus 8 hits in 1,024
per arm. Both are inconclusive. The remaining weak point is hiding for
surviving non-relay relations and deliberately oversized regions at κ=n⁴.
Sign, cycle structure, support, fixed points and characters of the product
agree identically across each challenge. Naive meet-in-the-middle history
search remains exponential in the general schedule. These tests read syntax.

| Claim | Status | Assumptions | Evidence | Separate check | Action |
|---|---|---|---|---|---|
| Original split game through M steps | Refuted | Original schedule shortened | First-letter proof | Both sides bounded separately | Reject |
| Conditional relay leak on short inputs | Empirical | Independent seeded draws | 313 vs 167, 90 vs 52 | Shifted target | Keep scoped |
| Greedy prepass sufficient for overlaps | Refuted for equality | Explicit overlapping words | Two outputs | Finite walk signal | Reject alone |
| Completed-region equality | Proved | No overflow | Orbit argument | Exact small orbits | Keep |
| Modified construction gives iO | Conditional | Compiled path and new assumption | Mixture argument | All-state checks | Review |
| Either full-scale cubic security claim | Unresolved | All sufficiently large n | No full-scale proof | Shorter tests only | Open |

## Reproduce

Run in this directory at f6918c46e048339aa330fb67e978da69df5bcb6e with
Python 3.14.4, g++ 15.2.0 and C++20. No external runtime libraries.
The scripts use the project pattern library and independent mt19937_64
streams. The plan identifies which follow-up tests were chosen after
examining earlier diagnostics.

```sh
bash stratum.sh
bash shifted.sh
bash overlap.sh
bash residual.sh
bash presence.sh
bash verify.sh
```

[Results and hashes](results.jsonl) include source hashes, exact checks
and aggregate statistics. Raw files are conditional.jsonl (8311–8314,
18311–18314), shifted.jsonl (8401–8404), overlap.jsonl (8501–8504),
residual.jsonl (8701–8704) and presence.jsonl (8801–8804).
No burn-in or thinning. Large-width whole-word comparisons use 16
deterministic inputs alongside exact local product preservation.
No existing sampler or manuscript was edited. [File inventory](changed-files.md).
