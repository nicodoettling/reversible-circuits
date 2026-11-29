# R1 Exact-Version Comparison v1

Date: 2026-11-14 UTC. This is a separate, authorized post-freeze comparison,
not an amendment to the blind report. Scope: the original canonical definitions
and C-dense proof at `733b264`, and the supplied G1/G2 replacements. No other
referee report or proof was read. No PF0=>PF1 investigation or candidate
construction was undertaken.

## 1. Version And Exposure Record

The frozen blind report remains unchanged, SHA-256:
`8fa753e47a2483659cc4cafebb55b5eec766fbe909c5e7e2911524e496a96d89`.
Its initial input and all entries in `freeze.sha256` remain unchanged.

Authorized unblinding was limited to:

- `definitions.md` and `proofs/c-dense.md` at full commit
  `733b2649eabe9a59af5a000a614245023680a704`;
- `reviews/20261114-audit/r1-clarifications-v1.md`, whose SHA-256 was verified as
  `c624d81d04d49b3f8cf24ba1295e939522f8481241e88fa15f1a46c984e44680`;
- `reviews/20261114-audit/coordinator_regressions.py` and
  `reviews/20261114-audit/coordinator-regressions.json`.

Both canonical files were read using `git show 733b264:<path>`. A path-limited
`git diff 733b264 -- <definitions> <proof>` was empty: the actual current
original files match that commit. Their current SHA-256 values are:

| Artifact | SHA-256 |
| --- | --- |
| definitions.md | `6abcb4b74f0c065578508862dc3c5a1ec9ffc4dfe0c998f54bd9f4ef4850875a` |
| proofs/c-dense.md | `e10366fd88456ad7f3e7c42c5c13882f5e9eb4586a2fd8a2ae61556a07aa5f6d` |
| coordinator_regressions.py | `e97985aac43f642118590d64bed7beb899a6469bfe34a4f42f5f10dcdd6904f9` |
| coordinator-regressions.json | `0f8ebf23137ee51add6f319f2ef24ed818c5256f53caffd9b597d00141303336` |

A filename search used to locate the authorized coordinator output also listed
regression filenames in two other role directories. Their contents were not
opened or used. This was filename exposure only, after the blind freeze.
The authorized coordinator script/results contain additional integrated-scope
fixtures; these were visible as part of the authorized files, but their claims
are outside this comparison's verdict. References within the canonical files
to historical R1 corrections are not this review and were not followed.

## 2. Bottom Line

**G1 replacement: proved; targeted recheck passed.** It correctly restricts
perfect uniqueness to exact laws, or tests that determine those laws. It does
not retroactively make the original arbitrary-class reading true.

**G2 replacement: proved; targeted recheck passed.** Small succinct group size
is a necessary output-size eligibility condition, not a sufficient walk bound.
The cyclic support count and the lower bound `m>=4N/5-2` are correct with the
strict no-wrap condition and the separate wrap branch stated in G2.

The original finite C-dense proof matches the qualified blind results in its
core calculations. It does not match them without qualification in all its
surrounding interpretations. In particular the original perfect-uniqueness
sentence, if scoped to its preceding arbitrary test class, is false, and the
broad Track-A reachability inference is false. G1/G2 supply valid separate
replacements. The exact-version verdict is not blanket approval of every
sentence in `definitions.md` or an imported numerical table.

## 3. Comparison With The Original Finite Proof

| Original location | Comparison verdict |
| --- | --- |
| c-dense sections 1-2, Lemmas 1-2 and theorem | Matches blind T1/T2. The shared failure atom is accounted for with one sign, coset inversion is correct, and both displayed bounds follow. |
| Section 3, Lemmas 3-4 | Matches blind T3. The normalized convolution identity, Cauchy-Schwarz estimate, symmetric return identity, and Jensen contraction are valid. |
| Corollaries D/W and Proposition N | Matches blind T3/T4 with `epsilon>=0`, integer even m0, and `|S|>1` for division by `log|S|`. Length-zero and infeasible cases must retain the blind report's conventions. |
| Corollary N1 | The asymptotic counting obstruction is valid. The displayed transposition logarithm is for N>=3; at N=2 its denominator is zero. It proves necessity, not a density-onset upper bound. |
| Theorem C and Remark C1 | Matches blind T5 with the common failure convention; the computational comparison has an additive statistical error, not an unconditional negligible-error equivalence. |
| Proposition C2 | Matches blind T6 with a correct endpoint factorizer, independent tapes, efficient endpoint recovery, and closure under the randomized maps, coordinate projections, and swaps actually used. INV is sufficient but not needed for this game equivalence itself. |
| Remark C3 | Its corrected distinction Q versus U and its exchangeability statement are correct; they agree with blind T1/T6. It supplies no distinct hardness foundation. |
| Lemma F | The displayed transformed-test equality and forward indistinguishability implication match blind T8. They do not say advantage decreases for each unchanged test. |
| Lemma H quantitative bullets, proof, H1 | Matches blind T7 for a fixed common test class and state-uniform bounds. H1's constant-row and canonical-start identity is correct. |
| Lemma H perfect-uniqueness prose | Not valid for an arbitrary preceding fixed class. Valid with the exact-law or measure-determining reading now explicitly supplied by G1. |
| Lemma P | The dominated-start exit proof is valid and requires no reversibility. The invariant claim needs a kernel invariant on visited support; computational conclusions need an efficient event test and a nonnegligible gap. |
| definitions section 6, Track A reachability | Not a consequence of counting or small log group size. Rejected as a general inference; G2 gives a checked counterexample and proper replacement. |

The original chi bound is looser than the bound independently proved in the
blind report; that is not an error. The author proof's expansion and constants
are valid. Finite tests support implementation consistency but are not the
reason these general lemmas hold.

## 4. Fresh G1 Proof And Finite Check

Let Omega be a finite nonempty fiber. If all row laws R(x) equal one law Q,
then averaging the rows under U gives R(U)=Q. Exact stationarity R(U)=U implies
Q=U, so R(x)=U for every x. This proves the replacement directly, with no
computational premise or unseen dependency.

If the row equalities and stationarity are instead tested with zero advantage
against a measure-determining class, they imply the same exact distributional
equalities, so the proof still applies. A finite class can suffice: all
singleton indicators determine probability measures. An arbitrary finite
restricted class need not suffice. Nonzero/negligible computational advantage
is not exact equality and does not imply literal uniqueness of row laws.

Fresh check of G1's actual example: in additive Z2 the length-three identity
fiber is exactly `{000,011,101,110}`. Uniform U has four masses 1/4. The proposed
row law Q puts masses 1/2 on 000 and 101, both valid identity words. Its first
coordinate is fair, as under U, and its normalization agrees for constant
tests. All rows are Q, so Forget is exactly zero for every test, while Stat
is zero for the restricted class. The four absolute probability differences
are all 1/4, so TV(Q,U)=1/2. A second-coordinate test distinguishes. This is
the same failure mechanism as, but not the identical model to, the blind
report's trivial-group length-two fixture.

Thus G1 lines 9-25 are proved, including their counterexample. The quantitative
inequalities still hold for arbitrary classes with common pairwise errors;
they never required the class to determine laws. Adjacent original numerical
control values such as `1-1/|Omega|` are full-test sharp distances; for a
restricted class they remain upper bounds, not necessarily achieved values.

## 5. Fresh G2 Proof: Support And Density Necessity

Take N=2^n with n>=3 and additive G=Z_N acting regularly on N points. Symbols
are the two distinct steps +1,-1; their products are additions modulo N.
Uniform symbol sampling, application to a point, canonical product evaluation,
and inverse symbols are all efficient in n and the materialized word length.
G0 consists of even residues and has size N/2; both steps are in the odd coset.
The model satisfies the required symmetry and coset hypotheses and has
`log2|G|=n`.

For j steps with exactly ell negative choices, the endpoint is

    x_ell = j-2 ell mod N,       0<=ell<=j.

Every ell has positive binomial probability. If j<N/2, two such residues
coincide only if N divides 2(ell-ell'), hence N/2 divides ell-ell'. Its absolute
value is at most j<N/2, so it must be zero. Therefore support size is exactly
j+1, including j=0. This is a statement about endpoint support, not the 2^j
possible ordered words or equiprobability of those endpoints.

Symmetry gives the exact return identity, and Cauchy-Schwarz gives

    theta_(2j) = (N/2) sum_x p_j(x)^2 - 1
               >= N/[2(j+1)] - 1       when j<N/2.

If theta_(2j)<=1/4, necessarily

    j+1 >= 2N/5,    so    m=2j >= 4N/5-2.

For j>=N/2 one instead uses m=2j>=N, which also implies the asserted lower
bound. The support formula is deliberately not used at the wrap threshold:
when j=N/2, ell=0 and ell=j give the same residue, and support has N/2 points,
not j+1. The replacement states the correct strict inequality and separate
branch. No off-by-one or periodicity exception defeats the density conclusion.
The bound is only necessary and is not asserted tight or sufficient.

The necessary small-size statement also has a precise scope. For bounded
epsilon in the symmetric dense model,

    log|G0| <= (m/2) log|S| + log(1+epsilon^2).

If symbols have poly(log N)-bit descriptions and m is poly(log N), the right
side is poly(log N). Since G is generated by S and symmetry makes its quotient
G/G0 have order at most two, `log|G|<=log|G0|+log 2`. Thus small log|G| is
necessary here. It does not bound the speed of the chosen walk. G2's cyclic
family meets the size condition yet requires Omega(N) materialized output
length at epsilon=1/2, which is exponential in n=log2 N and not poly(n).

This refutes the inference from group-size eligibility to density reachability.
It does not refute any particular GL/Sp/transvection bound, and no such bound
was sought or imported in this recheck. A direct sampler that avoids density
is also outside this counterexample's conclusion.

## 6. Explicit Scope Qualifications Still Needed In The Original Prose

These are scope checks, not additional research targets or new repairs:

- **Security class alignment.** The default `approximately_c` in definitions
  section 1 is PPT, whereas Forget/HB explicitly mention nonuniform tests.
  Lemma H is proved for one fixed class. To claim a nonuniform HB equivalence,
  Stat must also hold for that class (with the common state quantifiers).
  Uniform Stat alone is not shown by this proof to imply nonuniform Stat.
- **Failure semantics.** Theorem C's displayed reverse-triangle inequality is
  valid on a common output space regardless of Comp. Identifying the PF ideal
  with Q in cases with infeasible prefixes requires the PF game to return the
  same shared failure atom there. The definitions' informal conditional B is
  otherwise undefined. In the no-failure regime this issue disappears.
- **Statistical versus computational error.** Theorem C's transfer loss is
  delta=TV(U,Q). A plain negligible-security equivalence requires delta
  negligible, or a separate explicit quantitative error budget. A constant
  epsilon-dense regime by itself does not prove delta negligible.
- **Free moves.** The definitions' phrase about not increasing any
  distinguisher's advantage must mean the transformed-test equality/supremum
  bound actually proved in Lemma F, with its time overhead, not monotonicity
  for an unchanged D. A stationary randomized map may erase a distinction;
  no reverse implication or mixing rate follows.
- **Computational nonmixing.** Lemma P's bound must be nonnegligible and its
  chosen A/event in I must be efficiently testable in the stated adversary
  model. Abstract low conductance or an untested invariant alone is not such
  a computational conclusion.
- **Boundary scope.** G1 assumes a nonempty fiber; D requires integer even
  m0 and nonnegative epsilon; the counting logarithm requires |S|>1. The
  generic definitions sentence declaring all N=2 notions trivial should not
  be read as eliminating label multiplicities or declaring arbitrary
  refreshes secure: the singleton transposition-library boundary is the
  specific trivial case checked in the original proof and blind report.

The clarification's security-scope paragraph supplies the nonnegative-error,
feasibility, coset/symmetry, and randomized-test/time-overhead conventions. It
does not prove a new security premise or remove the need to align actual
application quantifiers. PF0=>PF1 remains untouched, as requested.

## 7. Exact Regressions And Recorded Evidence

The authorized coordinator script was rerun without modifying it or its
recorded output:

```sh
python3 -B experiments/20261113-computational-moves/reviews/20261114-audit/coordinator_regressions.py --out experiments/20261113-computational-moves/reviews/20261114-audit/r1-blind/comparison-v1-coordinator-results.json
python3 -B experiments/20261113-computational-moves/reviews/20261114-audit/r1-blind/comparison-v1-checks.py
```

Both commands passed on Python 3.12.3, standard library only. No randomness,
seed, packages, or descendants. The coordinator rerun JSON equals the authorized
JSON as parsed data, including the corrected mirror distances 0, 2/15,
20/369; exchangeability without uniform equal-product pair masses; the S4
failure distance 4/9; and G1's restricted-test counterexample. Its additional
integrated fixtures were not used to certify any claim in this comparison.

The fresh independent comparison checker enumerates cyclic n=3,4,5,6 and
every integer j from 0 through N inclusive: 124 exact cases. It verifies the
support count for j<N/2, the separate wrap boundary, the return/chi identity,
the Cauchy-Schwarz lower bound, and the necessary length bound whenever the
density premise holds. It independently checks G1's specified fiber and
compares all the coordinator's cyclic sample values. Raw summary is in
`comparison-v1-results.json`.

In particular N=8, m=6 has theta=1/4 exactly, so the density premise is
nonstrict; this boundary is retained, not rounded into a strict inequality.
N=16,m=8 gives 19/16 and N=32,m=10 gives 47/16. These finite values are
regressions, not the proof of the asymptotic counterexample in section 5.

## 8. Disposition And Artifact Integrity

Accept the exact supplied G1/G2 replacements as proved in this targeted
recheck. Retain the original-versus-replacement distinction and the scope
qualifications above. Do not report unrestricted acceptance of the original
surrounding prose, and do not infer a secure sampler or a short walk theorem.

No canonical source, coordinator artifact, initial statement, frozen report,
or frozen regression was changed. New R1 files for this comparison only:
`comparison-v1.md`, `comparison-v1-checks.py`,
`comparison-v1-coordinator-results.json`, `comparison-v1-results.json`, and
`comparison-v1.sha256`. The separate hash manifest identifies this comparison
and its evidence; `freeze.sha256` continues to identify the blind artifacts.
Final Git status reports the shared audit directory as untracked and concurrent
tracked modifications in the parent experiment's `STATE.md`, `claim-ledger.md`,
and `report.md`. Those three files were not read or edited by R1; their changes
are preserved and are not part of this comparison. No commits or pushes.
