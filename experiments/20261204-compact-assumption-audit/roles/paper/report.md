# Audit of Zhandry's split-circuit attack

## Scope and evidence

Source: Mark Zhandry, *Distinguishing Split Random Reversible Circuits*, ePrint 2026/3120, <https://eprint.iacr.org/2026/3120>. Read the locally supplied full text `/tmp/zhandry-2026-3120.txt`, principally pp. 1–8 and 12–19, and the proof of incompressibility on pp. 9–12. The supplied PDF's SHA-256 was independently checked as `c5d3e63416029e2dd9d33e6d10c482a00da55560454a355424df41f031fd8e62`. This audit checks what the paper states and the relevant argument; it is not an independent formal verification of its cited spectral-gap theorem or of online publication metadata.

**Verdict:** the paper refutes the split-to-global sampling assumption SCP used in the Canetti–Chamon–Mucciolo–Ruckenstein analysis. It explicitly does not provide a direct attack on the actual local-mixing obfuscator. It does not, without an additional reduction, refute either of our exact previous assumptions (whole-word random-planted bridge sampling at one specified budget, or recovery of any generating tape). It decisively invalidates an attractive but stronger intermediate claim that would justify global identity sampling by independently perfectly randomizing two prescribed semantic halves.

## Exact experiments

A circuit is a gate list `(g_1,...,g_s)` computing `g_s ◦ ... ◦ g_1`; equality of lists and equivalence of functions are distinguished. The paper's convention is first-listed gate applied first. Translate accordingly if using our rightmost-first word convention.

Let `R_{n,s}` be a distribution on length-`s`, `d`-local reversible circuits. Let `F_{n,s}` be a distribution on permutations whose support is contained in the functions represented by `R_{n,s}`. Let `P_1,P_2` be prescribed circuits and `Γ` a sampled intermediate permutation.

* Split: sample `Γ` from `F`; independently sample `C_1` from `R_{n,t_1}` conditioned on computing `Γ ◦ P_1` and `C_2` from `R_{n,t_2}` conditioned on computing `P_2 ◦ Γ^{-1}`; release the concatenation computing `C_2 ◦ C_1`.
* Global: sample `C` from `R_{n,t_1+t_2}` conditioned on computing `P_2 ◦ P_1`.

Assumption 9, pp. 15–17, permits the defender to choose some supported family `F` and polynomially bounded padding functions `V,W`; it then requires indistinguishability for **every** admissible polynomial set of lengths and **every** prescribed circuit family. Support conditions and `t_b ≥ max(V(n,s_b),s_b+W(n,s_1+s_2))` are explicit. Thus this is substantially more general than a claim about a single padding length or a single random planted family.

## Exact hypotheses and quantifiers of the attack

Definitions 1–5 require:

1. The first-gate marginal at any sufficiently long length dominates one fixed reference gate law by factor `2^{-δ(n)}`.
2. The joint first-gate/suffix-function probability dominates the product of its first-gate marginal and the length-`s-1` endpoint probability by factor `2^{-α(n)}`.
3. For every polynomial starting length `s`, for sufficiently large `n`, and every endpoint already supported at `s`, its probability by length `u(n,s)>s` falls by a factor at least `2^{-β(n)(u(n,s)-s)}`.
4. Supported endpoint sets increase with each increment of length (monotonicity).
5. A polynomially bounded common longer length supports inverses and composition with any fixed-locality gate (closure).

Theorem 8, pp. 12–15, uses properties 1–4, `d`-locality, polynomially bounded `u`, and `β ≥ α+δ+1/p(n)` for a polynomial `p`. Fix an arbitrary intermediate permutation family `Γ_n`. Let `S` be a uniform `(d+1)`-wire subset; let `Λ` be uniform on even permutations acting on `S`; assume every `Γ_n ◦ Λ` is supported at a common polynomial length `a(n) ≥ 2`. Choose `t` uniformly in `[a(n)+1,u(n,a(n))]` and sample a length-`t` circuit conditioned on this endpoint.

For its first gate `g_1`, choose a uniform `d`-wire set `T` containing the gate's *minimal actual support*. Then

`Pr[T ⊆ S] ≥ (binom(d+1,d)/binom(n,d)) (1 + ln(2)/p(n)).`

This statement averages over lengths, sets, and local permutations; it does not assert the same sign or bias for each chosen length. The random completion to a `d`-set handles gates of smaller actual support, including identity.

Theorem 10, pp. 17–19, adds closure and refutes Assumption 9. It chooses `P_1 ≡ Λ`, `P_2 ≡ Λ^{-1}`, hence the total function is identity. `t_2=a(n)` and `t_1` ranges over the interval in Theorem 8. In the global experiment the circuit is independent of `S`, so the baseline probability is exactly `binom(d+1,d)/binom(n,d)`. The advantage is at least this baseline times `ln(2)/p(n)`, which is inverse polynomial for constant `d`.

Averaging fixes a successful `t_1,S,Λ` for a nonuniform attack: hard-code `S`, inspect only the first gate, complete its support to `T`, and test `T ⊆ S`. The uniform version lets the adversary itself choose random `S,Λ,t_1`, retain `S`, and then receive its challenge. It requires the interval bound to be efficiently computable. Neither version requires the adversary to recover an unknown planted set from the challenge alone.

For `d=3`, the distinguished set has four wires, and the baseline is `4/binom(n,3)`. The identity *function* is used, but the semantic halves are generally nonidentity `Λ` and `Λ^{-1}`. This should not be confused with choosing both halves to be the literal identity circuit.

## Proof mechanism checked

Write `P_t(Π)=Pr_{C←R_{n,t}}[C≡Π]`. Bayes' rule expresses a conditioned first-gate probability through the ratio `P_{t-1}(ΓΛg^{-1})/P_t(ΓΛ)`. When the gate's support lies in `S`, its action as a permutation on `d+1` wires is even; multiplication by it preserves the uniform law of `Λ`. Jensen's inequality converts the expected ratio into an endpoint logarithmic-probability difference. Averaging over `t` telescopes. Incompressibility makes this difference positive by more than the weak-independence errors. Averaging over `S` yields the explicit baseline above. This establishes location leakage despite exact sampling within each semantic fiber.

The source's Lemma 6 supplies the properties for iid, wire-symmetric, universal, bounded-local gate distributions whose supported gate types have inverse-polynomial probability **and include identity**. It uses a cited spectral-gap input to prove endpoint incompressibility in the polynomial-circuit regime. This is not a theorem that polynomial-size circuits become statistically uniform among all permutations.

## Relevance and limits for our two assumptions

### Whole-word planted sampling versus a uniform identity word

Our stated generator picks iid random `C`, starts from the literal word `C C^{-1}`, and repeatedly resamples windows of the **entire** word, including those crossing its midpoint. Its endpoint-preserving updates can change the function of either half. SCP instead fixes each half's endpoint relative to the sampled `Γ,Λ` and samples the halves independently. These laws are not identical.

Moreover, our claim concerned a specified random seed distribution and specified polynomial budget `T(n)`, whereas SCP quantifies over adversarially chosen semantic halves and all sufficiently padded polynomial lengths. The paper's known/chosen set `S` has no directly supplied counterpart in the iid whole-word planting experiment. A reduction or separate output distinguisher is needed.

A helpful exact distinction for iid symmetric gate laws: under a global bridge of total length `t_1+t_2`, the midpoint endpoint `h` has probability proportional to `P_{t_1}(h)P_{t_2}(h^{-1})`. Independently sampling semantic halves with an externally chosen midpoint law preserves that externally chosen law. Perfect within-half randomization does not repair an incorrect midpoint distribution. Whole-word updates can, in principle, change that law.

Thus any proposed proof that 'randomize both halves independently, then identify the result with a global random identity circuit' is refuted in the setting of Theorem 10. Our full-chain sampling claim remains unresolved; it does not become plausible merely because this theorem does not directly cover it.

There is also a literal model mismatch: the previous proposal's NCT alphabet omitted the identity gate. Lemma 6's ready-made applicability therefore cannot be asserted without modification or additional proof of the required support properties. Adding an identity gate is a changed candidate. The original paper's actual gate distribution does include identity and is covered. This technical mismatch is a limit on a direct theorem application, not evidence of security.

### Any-generating-tape recovery

The paper gives a distinguisher, not an algorithm recovering any circuit seed or local-rewrite history. Leakage of a chosen four-wire set is not a generating preimage. Thus it gives no direct break of the proposed one-way function. Likewise, statistical closeness to a uniform bridge would not itself establish preimage hardness. These are logically separate claims.

No hard problem is reduced to recovering our generator's tapes. Calling it a 'one-way-function candidate' is syntactically valid once its deterministic polynomial-time implementation and parameter schedule are fixed, but no security evidence follows from the transposition mixing results or this paper.

## Secondary attack and status caution

Section 1.2, pp. 5–6, discusses a distinct first-two-gate cancellation attack on the stronger original SCP variant: literal identity halves, equal lengths `|C_1|=|C_2|=|Γ|`. The paper explicitly says it does **not** supply a formal proof of this secondary attack. It also notes the bias can flip for different padding lengths and a support-definition issue in the strongest assumption. Treat this discussion as a useful diagnostic direction, not as the main proved theorem or as a universal first-two-gate attack.

SPCP (the original Assumption 7) is refuted conditional on the original pseudorandomness premise: without that premise its universal quantifier can be vacuous. Original SCP (Assumption 8) is the directly refuted assumption. Do not merge these statuses.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Original SCP split-to-global justification fails | Proved in cited paper | Lemma 6 gate model; Theorem 10 hypotheses | Theorem 10 and original-model translation, pp. 16–19 | Read statements and first-gate proof; did not reprove cited gap theorem | Use, with exact scope |
| The paper directly breaks actual CCMR local-mixing obfuscation | Refuted as an attribution | None | Abstract and pp. 3–4 expressly exclude this conclusion | Compared experiment definitions | Do not claim |
| Independently perfect semantic-half sampling always yields global random identity descriptions | Refuted in covered family | Arbitrary prescribed splits and polynomial padding as in SCP | Theorems 8 and 10 | Midpoint weighting calculation | Reject as proof route |
| Our exact iid `C C^{-1}` whole-word sampler is distinguished by this theorem | Unresolved | Would require a reduction to its actual output law | No such reduction in source | Compared seed, midpoint, length, and side-information quantifiers | Do not promote |
| Our any-tape inversion assumption is broken by first-gate test | Unresolved; implication unsupported | Requires actual preimage-recovery algorithm | Paper only supplies distinguishing | Logical task comparison | No security claim either way |
| Secondary cancellation attack is proved for every padding schedule | Refuted as an attribution | None | Section 1.2 calls it unformalized and notes sign changes | Read exact limitations | Use only as a proposed diagnostic |

Only worker-owned `checkpoint.md` and `report.md` were written. No other repository files were edited by this worker.
