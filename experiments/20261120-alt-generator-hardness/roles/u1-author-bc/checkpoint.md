# Checkpoint: u1-author-bc (Statements B and C), final state

Date 2026-11-20.  Worker: Fable 5.2, role `u1-author-bc`, run
`experiments/20261120-alt-generator-hardness/`, unit U1.  Repository commit
`4e5bd9e3e67d29e17fda8ad2998c0ef2ba004ba0`, branch
`research/alt-generator-hardness-20261120`.  Python 3.14.4, standard library
only, no randomness and therefore no seeds.

**State: work complete.**  This file is current and supersedes its earlier
versions.

**About `report.md`.**  The harness under which this worker runs refused to
create a file named `report.md` ("subagents should return findings as text,
not write report files").  I did not work around that refusal.  Everything
the brief asked `report.md` to contain is in Sections 1 to 6 below; the
coordinator can copy this file to `report.md` if the run needs that name.

Nothing below has been cross-reviewed.  "proved" means proved by this
author, with the complete argument in `proof-b.md` or `proof-c.md`.  I did
not read any other role directory or `coordinator/`.  No sampler candidate
is proposed in this role, so the sampler table of `AGENTS.md` does not
apply.

## 1. Statements as proved

**B (locality), `proof-b.md`.**

- B1 is true as stated.  Sharper: prefix `i` of an identity word of length
  `m` lies in `B^+_i ∩ B^-_{m-i}` (out-ball and in-ball).
- B2 is true as stated.  Its hypothesis holds if and only if the *signed*
  identity words (letters `s` and `s^-1`) of the two libraries coincide up
  to length `2r+1`; the isomorphism is then unique, and "bijection" is
  redundant.
- B3.  The radius is optimal for every `r` (`Z/(2r+2)` against `Z` or
  `Z/(4r+4)`).  The induced edges on the sphere are needed exactly at
  `m = 2r+1`.  If `phi(S)` is inverse-closed and `r >= 1`, the hypothesis of
  B2 is also necessary, so B2 is an equivalence and the first disagreement
  occurs at `m* in {2r_max+2, 2r_max+3}`.  Without inverse-closure B2 stays
  true, its hypothesis is not necessary (`(Z/n)^2` against `Z/n`: agreement
  up to `n-1` with `r_max = 0`), and the exact object is the loop graph.
  With directed distance B2 is false (`S={a}`, `Z/3` against `Z`, `m = 3`);
  the out-ball of radius `r` controls exactly `m <= r+1`.  Non-injective
  `phi` changes nothing.
- B4.  `Omega_G(k) = Omega_H(k)` for all `k <= m` if and only if no
  nontrivial element of `ker pi` is a product of at most `m` elements of
  `phi(S)`.  In the undirected metric the condition `ker pi ∩ B_m = {e}` is
  sufficient, and necessary in the inverse-closed case.
  `TV(U_G, U_H) = 1 - |Omega_G|/|Omega_H|`.
- B5.  `U_S(k;id)`, `k <= m`, is a function of the set `R_m` of relations of
  length at most `m`, equals the law of the finitely presented group
  `<S | R_m>`, and the fibre of libraries with the same `R_m` is described
  exactly; order, diameter and spectral gap vary without bound on one fibre
  (`Z/n`, `n > m`).
- B6.  Comparison principle with a model group `Gamma`: definition of
  "agree to radius `r`", equivalent forms, a relator-list certificate, and
  the approximate form `TV(U_G, U_Gamma) = delta`.

**C (sampler implies finder), `proof-c.md`.**

- C1 true as stated, for every `T`.
- C2: for every law `P`, `p = delta - (P(T) - U(T)) - f + P(T \ Omega)`;
  so `p >= delta - a - f`, and `|p - delta| = a` for exact-identity
  samplers (`p` finder success, `a` advantage of the `T`-test, `f`
  correctness error).  The second sentence holds for uniform adversaries.
- C3: efficiency of the `T`-test is needed only for the second sentence.
  Replacement: an efficient one-sided test (`p >= beta - sigma - a_V - f`).
  Oracle model with hidden `T` in which the conclusion fails.
- C4: dichotomy with explicit errors; `TV(U^q, U_T^q) = 1 - (1-delta)^q`.
- C5(i): A6 in its audited form is Lemma C2.1 with `T` = all-even words,
  `delta_A = 1 - 2^n tau(m)/(1+theta_m(A)) >= 1 - 2^n tau(m)`, and an
  average over `A`.
- C5(ii): for even `m >= 4` and `N >= 16 m^2`,
  `(m(m-2)/(3N))(1 - 2m^2/N) <= delta(N,m) <= (m(m-2)/(3N))(1 + 14m^2/N)`;
  `lim N delta = m(m-2)/3`; `delta <= TV(U,D) <= 3m^2/(2N)`;
  `lim N TV(U,D) = 2m(m-2)/3`.  Exact: `delta(3,4) = 4/9`,
  `delta(4,4) = 2/5`, `delta(4,6) = 30/41`,
  `delta(12,12) = 499099682980/525084096621`.
- C5(iii): an identity word of length `m` that is not freely trivial is the
  same thing as a collision of the Cayley hash between two distinct reduced
  words of total length at most `m` and the parity of `m`.

## 2. Claims table

| Claim | Status | Where proved | Check |
| --- | --- | --- | --- |
| B1, with `B^+_i ∩ B^-_{m-i}` and sharpness | proved | `proof-b.md` §1 | `check_b.json` `other.B1` |
| B2 as stated | proved | §2, Theorem B2 | all pairs: `m* >= 2r_max+2` |
| B2': hypothesis ⟺ signed identity words agree up to `2r+1`; `f` unique | proved | §2 | signed first difference in `{2r_max+2, 2r_max+3}` on every pair tested |
| B2'': path ball ⟺ signed words up to `2r` | proved | §2 | `B3_path_ball_witness` |
| B3 radius optimal | proved | §3(a) | `B3_radius_optimal`, `r <= 5` |
| B3 converse for inverse-closed `phi(S)` | proved | §3(c) | pairs P1 to P8, P12 |
| B3 not necessary without inverse-closure; loop-graph criterion; `D_r` | proved (the `D_r` witness uses the free-product normal form) | §3(d) | P10, P11, `B3_loop_graph_criterion`, `B3_D_r_versus_B_r` |
| B3 directed distance fails; out-ball gives `m <= r+1` | proved; witness `Z/3` against `Z`, `m=3` | §3(e) | `B3_out_ball_*` |
| B3 non-injective `phi` | proved | §3(f) | P7, P8 |
| B4 exact kernel criterion, undirected form, TV formula | proved | §4 | quotients Q1 to Q5 |
| B5 | proved; the formulation is mine | §5 | - |
| B6 principle, equivalences, certificate, approximate form | proved | §6 | worked instances |
| lower bound on `sys(pi)` for a cryptographic library | not attempted | §8 | - |
| C1 | proved | `proof-c.md` §1 | - |
| C2 (Lemma C2.1, Theorem C2) | proved; part 3 conditional on FIND-HARD | §2 | - |
| FIND-HARD false against nonuniform adversaries when `delta > 0` | proved | §2 | - |
| C3.2 one-sided test | proved | §3 | - |
| C3.3, C3.4 hidden-`T` models | proved (information-theoretic, relative to an oracle) | §3 | `C3_hidden_T` for C3.3 |
| C3 for a concrete succinct library | unresolved | §3, §9 | - |
| C4 | proved | §4 | `C4_q_sample` |
| C5(i) Proposition C5.i | proved from audit-accepted A1, A3; any obstruction is conditional on LCS hardness, which is unresolved | §5 | `C5i_*` |
| Lemmas T1, T2 (matching criterion; `T` = identity words of `W_N`; `O(m^2)` test) | proved | §6.2 | four procedures agree on all enumerated words |
| Lemmas T4 to T9 | proved | §6.3, §6.4 | exact assertions on the grid and at large `N`; `F_tail_lemma` |
| Theorem T10, Corollary T11 | proved | §6.5 | `E_large_N`, `m <= 12`, `N` up to `10^6` |
| exact `delta(N,m)`, `N <= 12`, `m <= 12` | exact computation | §6.6 | three counting methods cross-checked |
| `delta(N,m)` for `N < 16m^2` beyond the grid | unresolved; increasing in `m` on the grid (empirical) | §6.7 | - |
| Lemma H1, Proposition H2 | proved; H2(4) conditional on `CR` | §7.2 | `C5iii_cayley` |
| Proposition H3: `a B a b A b = 1` for `[[1,1],[0,1]]`, `[[1,0],[1,1]]` over every ring | proved | §7.3 | `delta_6 = 3/61` at `p = 5, 7, 13` |
| Remark H4 (Sanov pair) | conditional on a literature fact not verified here | §7.3 | shortest relation 10, 14, 16 at `p = 13, 31, 61` |
| growth of `delta_m` with `p` for a fixed pair | unresolved | §7.4 | table only |

## 3. Statements false or imprecise as written, with repaired forms

False: **B2 with directed distance** (the alternative raised in B3).
Smallest checked witness: `S = {a}`, `Z/3` against `Z`, `r = 1`, `m = 3`,
word `aaa`; the out-balls of radius 1 are isomorphic.  B2 as literally worded
(undirected distance) is true.  Nothing else in B or C admits a finite
counterexample as worded.

Imprecise as written:

| Item | Problem | Repaired form |
| --- | --- | --- |
| B2 | "bijection" is redundant; "hence `U = U'`" needs `Omega` nonempty | Theorems B2, B2' |
| B3 | "optimal" has two senses: radius, and hypothesis | radius optimal always; hypothesis necessary iff inverse-closed (or `r = 0`) |
| B4 | the natural condition `ker pi ∩ B_m = {e}` is not necessary when `phi(S)` is not inverse-closed; witness `(Z/5)^2 -> Z/5`: equality for `k <= 4`, kernel element `(1,-1)` of length 2 | positive systole: `m < sys^+(pi)` |
| B5 | no formal content as worded | Proposition B5; must not be read as "global parameters can always be varied" |
| C2, second sentence | "efficient algorithm" must mean uniform: against nonuniform adversaries the assumption is false whenever an identity word outside `T` exists | Theorem C2(3) |
| C4 | omits "`T` efficiently recognizable"; without it the second branch fails in the oracle model of Proposition C3.4 | Theorem C4 and the dichotomy in §4 |
| C5(iii) | "collision resistance" must be for reduced words over all four symbols, total length at most `m`, parity of `m`; for the pair `[[1,1],[0,1]]`, `[[1,0],[1,1]]` the freely trivial words are the wrong `T` (a relation of length 6 holds over `Z`) | Lemma H1, Propositions H2, H3; use `T^Z` |
| preamble of C | "reducible to the empty word by `R`" equals "trivial in `<S | R>`" for cancellation and commutation (Lemma T2), not for general `R` | Proposition C3.2 with a decidable superset |

## 4. Unresolved, with first missing step

1. A lower bound on the systole of `ker(Gamma -> G)` for a concrete
   cryptographic library (needed to use B6 at `m = poly(lambda)`).  First
   step: for the pinned library and its declared model, prove
   `sys(pi) > m(lambda)` or compute the mass `delta` of Theorem B6(5).
2. C3 for a concrete library: is there a succinct library and an efficient
   exact-identity sampler whose support `T` has `delta` noticeable, FIND
   hard, and no efficient one-sided test?  This is the decision question;
   assuming a positive answer is the circular assumption "the sampler's
   output is pseudorandom".
3. `delta(N,m)` for `N < 16 m^2` (transpositions).  Not needed at
   `m = poly(lambda)`, `N = 2^lambda`.
4. Growth of `delta_m` in `SL_2(F_p)` between the first relation and the
   dense regime.
5. Hardness of `LCS` and of Cayley-hash collisions: assumptions, neither
   established nor endorsed.

## 5. Notes for the coordinator

- Overlap with Statement A.  Theorem T10(a),(c) and Corollary T11 give, as
  by-products and without coordination with `u1-author-a`:
  `|Omega(N,m)| <= (m-1)!! M^(m/2) e^(m^2/N)` and
  `TV(U(N,m),D(N,m)) <= 3m^2/(2N)` for `N >= 16m^2`, and
  `lim N TV(U,D) = 2m(m-2)/3`.  These are candidates for comparison with
  A2 and A4; they have the same review status as the rest.
- Useful for U3 to U6: (i) the dichotomy of `proof-c.md` §4 together with
  Theorem B6(5): for a decidable model, the mass `delta` outside the model is
  either negligible, and then the comparison law is the model law, or any
  contract-F sampler is a finder; (ii) FIND-HARD under contract F must be a
  uniform assumption; (iii) for matrix libraries reduced from integer
  matrices, declare `T^Z` (relations over `Z`), not the freely trivial set.
- Smallest decisive checks to rerun: `check_b.py` (8 s) asserts every B
  claim on 16 pairs; in `check_c_transp.py` the brute-force block A (four
  independent tests of membership in `T`) and the values
  `delta(3,4) = 4/9`, `delta(4,4) = 2/5`, `delta(4,6) = 30/41`.
- `git status --short` at the end shows nothing changed by this worker
  outside `roles/u1-author-bc/` (the directory `roles/` is untracked as a
  whole; the other modified and untracked paths predate this worker or
  belong to the coordinator).

## 6. Files

All in `experiments/20261120-alt-generator-hardness/roles/u1-author-bc/`.

| File | SHA-256 | Content |
| --- | --- | --- |
| `proof-b.md` | `b3a9f6a8bd1d9413e9031694db6dad4fb8aa94ad371c373ab3e1930c0569cbf7` | Statement B: statements and proofs |
| `proof-c.md` | `1247409edcfa4e7cc7fc2449cd7317101503a67fd021ff2503c86f0edd0f3f76` | Statement C: statements and proofs |
| `check_b.py` | `0e09a10cd7fe6438cd064992fb738e4e250d3082b0af57af9d9d325467d79492` | E4 and all B checks |
| `check_b.json` | `4c7629325055026188fb3b5faa0dc0047015dda5f84dc4cef6266891c514df3f` | output |
| `check_c_transp.py` | `5a641cc4c590f89407ee84aec5fc07227e156a12df9ccca2b1ef17887597bd14` | E5 transpositions, Lemmas T6 to T9, Theorem T10 |
| `check_c_transp.json` | `c785adf8c76f81c35a91c23be645ca9d3091ba8dc4cf322499285ce319569cb3` | output |
| `check_c_other.py` | `b464393d141c23bfa8b69a52968e669eec2c31db66d413f28b4f688e9390975e` | C3, C4, C5(i), C5(iii) |
| `check_c_other.json` | `3898cde4c1fd693ed736535b366033cc0227d7cbe2fa21617de826d7128d620e` | output |
| `check_*.stdout.txt` | - | console output of the final runs |
| `checkpoint.md` | - | this file |

Reproduction, from the role directory:

```sh
python3 -B check_b.py --out check_b.json                   # about 8 s
python3 -B check_c_transp.py --out check_c_transp.json     # about 140 s, 0.9 GiB
python3 -B check_c_other.py --out check_c_other.json       # about 12 s
```

The JSON files contain a `seconds` field, so their hashes change between
runs; all other content is deterministic.  The JSON files listed were
produced by the listed versions of the scripts.
