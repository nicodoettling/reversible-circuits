# Exact-version review of proof-b.md and proof-c.md (u1-reviewer-bc)

Date 2026-11-20. **Partial review, cut short by the coordinator.** Verified hashes:
proof-b.md `b3a9f6a8…cbf7`, proof-c.md `1247409e…3f76`, blind-report.md
`88bbf28d…5577` (all match). Every verdict below rests on my own line-by-line
reading. Where I did not finish, the entry says "not verified". Machine checks are in
`rev_quick.py` → `rev_quick.json`, which runs in under a minute and passed all
assertions. `rev_c_transp.py` is a complete independent δ pipeline that was written
but **not run** (wrap-up order), so none of its results are claimed.

## 1. Verdicts, proof-b.md

| Item | Verdict | Note |
|---|---|---|
| B1 (incl. sharper (1)-(3), sharpness) | accept | checked |
| Lemmas 2.1, 2.2, Cor. 2.3 | accept | checked |
| Theorem B2 | accept | The root condition f(e)=e' is superfluous for the conclusion (referee is right). Only the uniqueness clause of B2' needs it. |
| Theorem B2' (i)⇔(i')⇔(ii) | accept | checked, including the injectivity argument |
| Prop. B2'' (path ball, m ≤ 2r) | accept | checked |
| B3(a) radius optimal, B3(b) | accept | Both witness families are valid: author's Z vs C_{2r+2}, and the referee's Z_{2r+2} vs Z_{2r+3}. |
| B3(c) converse for inverse-closed | accept | checked |
| B3(d1)-(d4), incl. F_2 vs Z*Z/2 witness | accept | checked by hand (free-product normal form). Not re-run by machine. |
| B3(e) directed balls, B3(f) | accept | checked |
| B4(1)-(5) | accept | checked |
| B5(1)-(4) | accept after correction | Prose: "the same data are encoded by the ball of radius floor(m/2)" must read "are **determined by** the ball". The converse fails in two cases: for m=2r the ball is not determined (Z vs C_{2r+1}), and for non-inverse-closed libraries R_m does not determine the ball ((Z/n)^2 vs Z/n). |
| B6(1)-(5) | accept, with a minor correction | In B6(4), take Lmax ≥ 1 (Lmax = 0 gives radius −1). The "how to certify" bullets are informal remarks, not proved. |
| §6 worked-instance table, §7 E4 tables | not verified by me | Supporting evidence only; no proof depends on them. |

## 2. Verdicts, proof-c.md

| Item | Verdict | Note |
|---|---|---|
| §0 games and contracts | accept | FIND: uniform A on (1^λ, desc). DIST^q; efficient = worst-case poly. |
| C1, Lemma C2.1, Thm C2(1),(2) | accept | identities checked |
| Thm C2(3) | accept after correction | "no sampler meets F" must read "no **uniform** sampler". |
| Uniform vs nonuniform remark | accept | Nonuniform FIND-HARD(η<1) is false whenever δ>0 infinitely often. |
| Amplification (§2) | accept | Correct for exact-identity samplers. In §4 item 3, "FIND-HARD self-amplifies" is wrong for general FIND adversaries unless Ω is efficiently decidable. |
| C3.1, C3.2 | accept | σ may be taken over T∩Ω (sharper). |
| C3.3, C3.4 (oracle model) | accept | proofs checked |
| C3.5 | accept | |
| "C3 unresolved for concrete libraries" | correction | See §3. |
| Thm C4(1)-(3) and the dichotomy | accept after correction | The finder is infinitely-often (on Λ). It is uniform only if the sampler is. |
| C5.i (1)-(5), dictionary | accept | Uses only audit-accepted A1, A3 (identities and expectation) and the scoped A6, and no rejected item. LCS-hardness ⇒ FIND-HARD, but not conversely: FIND needs weight ≡ m (mod 2). Table n=3, M=6 recomputed exactly. |
| Lemmas T1, T2, T3, T4, T5 | accept | checked; c(3,4)=24, c_T(3,4)=12 recomputed |
| Lemmas T6, T7, T8, T9 | accept | All steps checked, including the double-factorial identity and every numeric constant (α_3 = 9/20, ratio ≤ 3.9(j+2), h(1/16) < 1.85, 13.6 ≤ 14, 10.93). |
| Theorem T10 (a),(b),(c), (7/24, 5/8) | **accept (proved)** | See §3. |
| Cor. T11(1),(2) | accept | The limit 2m(m−2)/3 is consistent with the referee and the reference. |
| §6.6 E5 grid | empirical | All 66 cells (N ≤ 12, even m ≤ 12) equal the exact reference as exact fractions. |
| Lemma H1, Prop. H2, H3 | accept | H3 rechecked over Z |
| Remark H4 | accept as conditional | Sanov follows from the standard ping-pong argument: a^n maps {abs(x)<abs(y)} into {abs(x)>abs(y)}, and b^n the reverse. |
| §7.4 table | not verified | evidence only |

## 3. Points of difference, settled

- **C3.** Efficiency of T is not needed for C1 or for the single-test inequality
  p ≥ δ − a − f (proved). The strongest correct positive form is the author's C3.2
  (equivalently the referee's T′ form):
  - Statement: for every efficient test V, p ≥ β_V − σ_V − a_V − f, with σ_V taken over T∩Ω.
  - Special case: for an efficiently decidable T′ ⊇ T∩Ω, p ≥ U(Ω∖T′) − a_{T′} − f.

  The C3 question as posed is answered **yes for a concrete library**, conditional on
  PRGs: the referee's Model 2 is the transposition library with D-SAMP driven by
  pseudorandom bits, and I checked its argument. It is also answered unconditionally
  against fixed-size circuits. Both referee models have FIND easy, so they do not
  touch C2's second sentence. For that sentence, only the author's oracle model
  (C3.4) shows the hypothesis is needed. The non-relativized version (FIND-HARD plus
  an indistinguishable sampler plus noticeable δ−η) is **unresolved**. The author's
  "unresolved" is correct only for that stronger version. By C3.5(2), any such example
  must have U not statistically samplable, which excludes the transposition library.
- **C5(ii) bounds.** Proved. I also tested them exactly on the exact-reference
  polynomials at about 470 values of N ≥ 16m² for each m = 4..12, up to N ≈ 10^18;
  all hold, and so do (a) and (c).
- **B5.** The author's formulation is correct and the more useful one: the laws up to
  length m are determined by R_m, the universal model is Γ_m, and the fibre consists
  of the marked quotients with sys⁺ > m. The referee's caveat "fully visible when
  diam ≤ m/2" is **refuted**:
  - Z vs C_{m+1} (m even) have the same R_m although diam C_{m+1} = m/2.
  - Z vs Z/(2r+1) have the same single law at m = 2r+2.

  Corrected caveat: if φ(S) is inverse-closed and diam ≤ floor((m−1)/2), then R_m
  determines the marked group.
- **C2/C4.** Fixed library: FIND-HARD must be uniform. The sampler must be uniform,
  with the same input and no trapdoor. D_T is uniform. q = 1 suffices for the
  distinguisher, and q enters only through the qδ terms and amplification. The
  finder is infinitely-often, which suffices to refute an eventual FIND-HARD.
- **C5(iii).** Library {a, b, A, B}, T = freely trivial words. Words of Ω∖T are
  exactly the collisions between distinct reduced words, with total length ≤ m and
  parity of m (Lemma H1). C2 says: uniform collision resistance at level η forces
  advantage ≥ δ_m − η − f. It says nothing about the positive-word hash. For
  [[1,1],[0,1]], [[1,0],[1,1]] the free group is the wrong model (H3).

## 4. Statements of record

Only the statements certified above, as corrected:

- **B1, B2, B2', B2'', B3, B4, B6**: as in proof-b.md, with the B6(4) correction.
- **B5**: as in proof-b.md, with the corrected prose.
- **C1, C2(1)-(3)**: as in proof-c.md, with "uniform" made explicit.
- **C3**: in the form of §3 above.
- **C4**: requires T decidable in poly(λ), a family indexed by λ, and an i.o. finder.
- **C5(i)** and **T10**: as stated.
- **H1-H3**: as stated.

What they give in the run's setting (bounded or poly(λ) alphabets, m = poly(λ)): the
comparison law is a function of R_m. For S_{2^λ} the ball B_{m/2} has at most
(2|S|)^{m/2+1} elements, a negligible fraction of the group, so B5 never sees global
parameters. C2/C4 give an obstruction only for an efficiently decidable T, and only
under uniform FIND-HARD. For the transposition library, δ ≤ (5/8)m²/N is negligible,
so it falls in branch (I).

## 5. Closing list

- **Certified proved**: B1; B2; B2'; B2''; B3(a)-(f); B4; B5(1)-(4); B6(1)-(5); C1;
  C2.1; C2(1),(2); C3.1-C3.5; C4(1)-(3); C5.i; T1-T9; T10; T11(1),(2); H1; H2; H3.
- **Needs correction**:
  - B5 prose: "determined by", not "encoded by".
  - B6(4): Lmax ≥ 1.
  - C2(3): uniform samplers.
  - §4 item 3: amplification only for exact-identity samplers.
  - C3 "unresolved": scope it to the FIND-HARD version.
  - C4: the finder is infinitely-often.
- **Not verified**: the §6 worked-instance table and the E4 tables (proof-b); the
  §7.4 SL_2 table; H4 beyond the ping-pong remark; my unrun `rev_c_transp.py`.
