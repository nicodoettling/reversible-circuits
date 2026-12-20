# Can one Toffoli shift hide a four-gate change?

**Verdict — keep the two conditional reductions and the replacement masks for review. Reject short iid masks. Full-description security is unresolved.**

[Proof, 18 pages](proof.pdf) · [LaTeX](proof.tex) · [Plan and order of tests](plan.md) · [File inventory](changed-files.md)

The best target for a construction is the one-key experiment in §11. The
ordinary output-permutable PRP definition leaves the serialization of the
neighboring factors unspecified. Two explicit ways of addressing that gap
are available. Neither reduction calls an iO algorithm. Neither proves
that ordinary output-permutable PRPs alone imply iO.

## Results to use

1. **Eight key changes.** Place independent secret mask permutations
   at every internal cut. Release one executable encoding of
   Pᵢ₋₁⁻¹ wᵢ Pᵢ per slot with identity boundaries. Use a single key
   evaluating either P or gP, for any public ordinary Toffoli g.
   If a public operation satisfies the two string equalities on page 2,
   a change of four gates costs at most eight single-key advantages.
   The compiler receives one word. It never needs a location or the
   alternative word. The hard part is implementing the two equalities
   for compact secure keys.
2. **A specified key with two descriptions.** Let F(a,H,c) produce a
   randomized description of A⁻¹ H C given mask seeds a,c. Canonicalize
   four-letter blocks by their product. Draw independent seeds a,s,c.
   Reveal a,c and one public uniform gate g and a random literal word H
   of uniform length from 0 to 3 with iid gates. Keep s secret and use
   fresh F coins. The key consists of the following two strings.

   | Hidden bit | U | V |
   |---|---|---|
   | 0 | F(a,[g],s) | F(s,H,c) |
   | 1 | F(a,[],s) | F(s,[g]H,c) |

   With P the secret permutation the two evaluations are g A U = gᵇ P
   and V C⁻¹ H⁻¹ = P⁻¹ gᵇ. The only hardness assumption here is the
   indistinguishability of these **joint strings** for the specified F.
   With d ordinary gates, a gap at most ξ gives chosen four-gate hiding
   with gap at most 48 d⁴ ξ, by isolating g,H from the public experiment
   and making twelve transfers. There is no assumption on adversarial
   circuit contexts in this test. It is a specific implementation of
   a shift key. Security of a different implementation need not transfer.
3. **Which randomness is enough?** Uniform masks on small public sets
   of wires hide every allowed local rewrite perfectly under the fixed
   layout of §6. The prefix criterion gives an exact counterexample to
   the global version. On arbitrary wires a common polynomial-entropy
   distribution must have a constant statistical shift gap for some
   gate. Low-dimensional linear span of the inverse functions gives a
   polynomial-time test with polynomial advice.
4. **A proposed native experiment fails at short lengths.** Taking each
   mask to be L independent ordinary Toffolis, one evaluation already
   forces L = Ω(n² log(1/ξ)) for even L. No duration of scrambling repairs
   the key's function. The earlier cubic walk on a single padded input
   is a different compiler. Attacks on the proposed key are not attacks
   on that walk or automatically on this new compiler.
5. **Replace the masks.** At each pivot wire use a controlled uniform
   invertible binary map and two controlled triangular updates. For a
   preset polynomial query bound, small random tables give statistical
   security against adaptive classical forward and inverse queries.
   Composing two independent copies with one inverted converts a
   tuple estimate into a relative lower bound for all transcripts.
   With a low-depth PRF assumption, one fixed polynomial-size family
   works for all polynomial classical query bounds. The native circuits
   act on every assignment with no extra initialized wires. The reference
   is uniform on strings of weight at least two with the others fixed.
   These conclusions establish the oracle part of the key experiment.
   The proof cannot simulate released circuit descriptions using a PRF
   oracle.

## What is left for iO?

For the second route use the new masks in the two-description experiment,
with the same block preprocessing and gate scrambling as §12. Pad to a
common even length large enough for these masks. The two factor descriptions
are fully visible. The unresolved lemma is an advantage bound of
2^(−n^β) for some β>0 against polynomial-size nonuniform tests of these
strings. The mask PRF would need suitable quantitative security if used
to prove such a bound. Even ordinary oracle indistinguishability of the
new masks does not establish it. Test for residual syntax of the controlled
linear operations and for recognizable pairs of subwords across U and V.
The old short-mask trials did not test this new family.

Conditional on a bound of that strength and the [earlier compiled path
argument, Theorem 1](../20261218-110716-four-gate-hybrids/proof.pdf),
the total loss for k Boolean inputs is at most 2^k times a polynomial
times the key advantage. One can choose n polynomially large to absorb
the loss. This dependency is pending independent review. There is no
claim of universal iO from a PRF, an identity sampler, or a decomposition
of a gate into point swaps.

[Shmueli and Zhandry, Definition 37 and Theorem 39](https://opencryptology.org/2025/486/versions/20250716T143701Z.pdf#page=53)
supply the terminology and an existing construction under stronger
assumptions. Our arguments do not invoke that construction. The
[merged work of Gay, He, Kocurek and O'Donnell](https://arxiv.org/abs/2502.07159)
concerns random three-bit permutations. Its withdrawal notice about an
earlier computational claim is relevant to checking the scope of any
similar conclusion. Section 18 gives a separate conditional argument.

## Evidence and limits

Products act rightmost first. All gates are ordinary positive Toffolis.
The target is the full ordered output of a randomized compiler with no
noise. There is no claim of stationary or global uniform circuit sampling.

The [walk trials](trials.jsonl) used n=26 and iid uniform masks, four
seeds per size and 128 samples per seed per bit. Right-pad each middle
block to eight letters, using the five-letter identity if needed then
pairs. Use an initial uniform same-product redraw for length four.
Each link of length M=2L+8 has M³ independent attempts to move, each
holding with probability 1/2, else picking a uniform nonwrapping window
of four and resampling uniformly at the old product including self.
No thinning or burn-in. The code reuses the [previously audited small
window sampler](../20261218-113701-public-identity-test/report.md).
In addition to local correctness, whole words and the forward and inverse
recovery formulas were checked on 16 deterministic states.

| Mask gates L | Attempts per link | Left gate hits, bit 0 | Left gate hits, bit 1 | Empirical gap | Exact one-query gap |
|---:|---:|---:|---:|---:|---:|
| 12 | 32,768 | 503/512 | 1/512 | 0.98047 | 0.92787 |
| 22 | 140,608 | 508/512 | 1/512 | 0.99023 | 0.87282 |

[Summary and hashes](summary.json) include both sides, unwalked controls
and simultaneous independent-trial 95% Hoeffding bounds for four
comparisons. The exact gaps in [query.jsonl](query.jsonl) were derived
after these observations. They are for one fixed randomized test, not
optimal advantages. The lower bound at L=26⁴ has log₂ about −4154.68.
The cubic test was not run at that length. Asymptotically at L=n⁴ the
one-query obstruction rules out error 2^(−L^α) for α>1/2, leaving
smaller positive exponents open.

| Claim | Status | Assumptions | Evidence | Separate check | Action |
|---|---|---|---|---|---|
| One-key reduction | Proved implication | Two public string laws | §§2–3 | [Both schedules](results.jsonl) on 81 and 20,736 words | Keep |
| Two-description reduction | Proved implication | Specified joint test | §11 | Twelve-transfer schedule and both evaluation equations | Keep |
| Small layout | Proved | Fixed public supports | §6 | Exact 13,824-output laws and 6,561 subgroup comparisons | Keep scoped |
| Arbitrary statistical or low-span keys | Refuted for stated families | Common law and specified growth | §§7–8 | Cube check, rank tests and all 1,344 three-bit affine keys | Reject |
| Ideal shared labels | Proved in oracle model | Classical requests, fresh tables | §9 | 5,832 label identities | Keep scoped |
| Short iid mask security | Refuted | Even length, iid gates | §13 | Full-state propagation through 7 wires | Reject |
| New oracle masks | Proved for fixed budget, conditional for all polynomial queries | Low-depth PRF only for the latter | §§14–18 | [Sweep](sweep.jsonl), [triangular maps](shears.jsonl), [formula and reversal](formula.jsonl) | Review |
| Full key descriptions | Unresolved | Security at the intended scale | No proof | Prior finite attacks concern different masks | Open |

The whole product is constant across a local rewrite. Its sign, cycle
type, fixed points, support and characters therefore agree. Intermediate
factors and the key can leak. The single-swap variant is impossible if
sign is efficiently exposed. A split key with an efficiently removable
suffix can fail the inverse-span test. No generic efficient meet-in-the-middle
recovery was established. Full syntax security remains a separate obligation.
No existing sampler or manuscript was edited.

## Reproduce

Base commit f6918c46e048339aa330fb67e978da69df5bcb6e. In this directory
use Python 3.14.4, g++ 15.2.0 with C++20 and TeX Live 2025. No Python
packages are needed. All scripts except the seeded C++ diagnostics are
deterministic. The four short seeds are 9301–9304. The longer seeds are
19301–19304. The walk uses mt19937_64 with rejection for integer draws.

```sh
python3 -B check.py > results.jsonl
bash run.sh
python3 -B query.py > query.jsonl
python3 -B sweep.py > sweep.jsonl
python3 -B shears.py > shears.jsonl
python3 -B formula.py > formula.jsonl
bash build.sh
```
