# Review of `u1-author-a/proof-a.md` (Statement A), exact version

Reviewer: u1-blind-referee, phase 2.  Date 2026-11-20.  Commit 4e5bd9e.

- **Reviewed file:** `roles/u1-author-a/proof-a.md`.
- **SHA-256:** `742bf08ef819d4db852791c781b79838aecd0f388ffa206518eaf725df0a4340`, verified before reading.
- **My blind report:** `blind-report.md`, frozen at
  `88bbf28d...3b5577`.  It was not modified, and `freeze.sha256` still
  verifies.
- **What I read:** everything in `roles/u1-author-a/`; for Section 11 only, the
  cited project files (section 6).  I read nothing in the coordinator
  directory or any other role directory.

Notation.  The author writes `h(v,k)`; my code writes `h[(k,v)]`, the same
numbers with the arguments swapped.  `N' = N-m+1`, `rho = 2m(m-2)/(3N')`, and
`theta = W/|A|`, so `TV = 1 - 1/theta`.

Verdict summary: every numbered result is correct as stated.  I found no
error that changes a statement, a constant, or a range.  There are two
labelling or wording points (section 7), both minor.

## 1. Verdict per result and lemma

### Sections 2–4: counts, components, lower bound

| item | verdict | checked step(s) |
|---|---|---|
| Prop 2.1 (A1) | accept | Bijection with (set `S` of disjoint transpositions, 2-to-1 map `f`); `m! = (m-1)!! 2^n n!`. |
| Lemma 2.2 | accept | |
| Lemma 3.1 | accept | |
| Lemma 3.2 | accept | Joins are forced when `kappa` drops; `#joins = #cuts`.  This is the same proof as my L2. |
| Lemma 3.3 | accept | |
| Cor 3.4 | accept | |
| Lemma 3.5 (1)–(4) | accept | `h(3,4) = 24` is proved by hand; (4) holds because the last letter is forced. |
| Prop 4.1 | accept | Algebra re-derived: `C(N,3)(N-3)_{m-4} = (N)_{m-1}/6`, and so on.  It equals the `(K,W) = (4,3)` term of my exact expansion. |

### Sections 5–6: first moment and closed forms

| item | verdict | checked step(s) |
|---|---|---|
| Lemma 5.1 | accept | Standard marking identity.  It is (SG-1) of the source. |
| Lemma 5.2 | accept | The points of `f` may meet `V_0`.  This is harmless: the lower bound on the number of `f` uses all `N - |supp w''| >= N-m+2q` points, and injectivity of the reconstruction does not involve `V_0`. |
| Thm 5.3 | accept | Union bound over component types `(v,2q)`, `q >= 2`, `2 <= v <= q+1`; `C(n,q) 2^q/(2q-1)!! = 4^q (n)_q/(2q)!`. |
| Lemma 6.1 | accept | `24 C(N,3) + C(N,2) = N(N-1)(8N-15)/48` re-derived. |
| Lemma 6.2, ratio (6.1) | accept | Re-derived `b_{k+2}/b_k`.  `b_6 = 18/5`, `b_8 = 6250/189`, `b_10 = 421875/896`, `b_12 = 9285.916`. |
| Lemma 6.3 | accept | Re-derived `tau_q` and `tau_{q+1}/tau_q`; AM–GM for `(2q+1)(2n-2q)`; `e^4 < 54.6`. |
| Closed form (6.2) | accept | Validity condition `rbar < 1` is stated. |
| Thm 6.4 (a)–(c) | accept | All constants recomputed: `0.3167`, `144/139`, `6.243 < 6.3`, `3.127`, `12.577`, `13.03`, `1.0607`, `0.738`, and the `m = 4` case `6.4/N`. |
| Thm 6.5 | accept | Steps 1–4 checked.  The Step 3 table was recomputed exactly (section 4).  The monotonicity of `N*P2` holds factor by factor.  Step 4 constants recomputed: `1.02433`, `1.01395`, `0.49505`, `0.7340`, `0.2088`. |
| Cor 6.6 | accept | |
| `m = 4` closed form `(16N-30)/(3N^2+N-12)` | accept | Equal to my `(C(N,2)+24C(N,3))/(C(N,2)+24C(N,3)+18C(N,4))`; exact check for `N <= 2000`. |

### Sections 7–8: sharpness and the matching law Q

| item | verdict | checked step(s) |
|---|---|---|
| Thm 7.1 (1)–(5) | accept | (5) uses `N*rho/m^2 = (2/3)(1-2/m) N/N' < 2/3` iff `m(m-1) < 2N`. |
| Lemma 8.1 | accept | |
| Prop 8.2 | accept | |
| Lemma 8.3 (crossing lemma) | accept | Innermost-pair induction; commuting covers both "equal" and "disjoint". |
| Prop 8.4 | accept | Upper bound by Lemma 8.3 plus a union bound.  Lower bound via the `G_ij`: conditioning on all `tau` except `tau_r` gives `P(E_ij cap O_qr) = P(E_ij) o_N`.  `o_N = 2(2N-3)/(N(N-1))`.  Equality at `m = 4`. |
| Lemma 8.5 | accept | Same 12/12 split as my D1/D2 in the blind report. |
| Thm 8.6 (a)–(e) | accept | (b): split into `Omega_2` and the rest; the rest needs `tau_q = tau_r`.  (d): every constant re-derived (`0.2657`, `2.612`, `1.8664`, `0.874`, `0.5767`, `2.2317`, `1/63`, `6.8`, `0.9`). |

### Sections 9–12: sampler, boundary cases, records, open points

| item | verdict | checked step(s) |
|---|---|---|
| Prop 9.1 | accept | Exactness argument via the 2^n-to-1 map; expected-bit formula and both upper bounds. |
| Prop 9.2 | accept | Non-dyadic for `N >= 3` (my blind form: "except (2,2)").  Entropy lower bound via the prefix-free bit string. |
| Prop 9.3 | accept | The mixture `D_r = (1-p_r)D + p_r delta` is exact.  Trial counts are independent of accepted values, and acceptance probabilities do not depend on earlier values.  `p_r <= (3m/2)(17/32)^r` needs `N >= 4m^2`, which is stated. |
| Thm 9.4 | accept | `(17/32)^2 < 1/2`, `3m/2 <= (3/4)m^2`, `N/N' <= 16/15`. |
| Section 10 | accept | Agrees with my blind A6 table, e.g. `TV(U(3,4),Q(3,4)) = 4/9`, `Q(Omega(3,4)^c) = 2/9`, `TV(U(4,4),D(4,4)) = 17/20`. |
| Section 11 | accept, one wording correction | See section 6. |
| Section 12 | accept as statements of open points; status upgrade for small `m` | See section 7. |

### Appendix A: second proof and the sharp bound

| item | verdict | checked step(s) |
|---|---|---|
| Lemma A.1 | accept | |
| Thm A.2 | accept | (A-1) re-derived.  For `j >= 4`, `(n)_{j/2} <= ((m-2)/m) n^{j/2}`. |
| Lemma A.3 | accept | Values `lam_6..lam_12` recomputed; tail ratio `< e^{32/9}/64 < 0.548`; sum `< 5.24`. |
| Lemma A.4 | accept | `eta <= 2/69`; `5.3(69/67) < 5.5`. |
| Cor A.5 | accept | Every constant re-derived, including the `m = 4` case. |
| Lemma A.6 | accept | Class-transition vectors `u_0..u_5` recomputed by hand; `3936 - 960 - 6 - 90 = 2880`.  Agrees with my tables (`h(6,3) = 240`, `h(6,4) = 2880`). |
| Lemma A.7 | accept | `34.06`, `14.2384`, `19.722`, `e^4/64 < 0.8532`, `1.3651`, `2.169`, `74`. |
| Thm A.8 | accept | Detailed in section 2. |

## 2. Claim 3 (Theorem A.8, `TV <= rho` on `N >= 4m^2`)

I re-derived each step independently.

**(A-1) is an upper bound with an exact leading part.**  `W` is bounded
above via `(N)_V <= (N)_m N'^(V-m)`, and `|A|` is divided out exactly.

- The `j = 0` term is exactly 1 (all components of type (2,2)).
- The `(3,4)` contribution has `V = m-1`.  The single factor
  `N - V = N'` is exact, and with `(2/N')^4 (n)_2 = x_0^4 pi_1` it reproduces
  exactly `|B|/|A| = rho`.
- The `(2,4)` contribution gives `rho/(8N')`.  It enters with the safe
  inequality `(N-m+2)(N-m+1) >= N'^2`.

So the leading term carries no loss, and the bound is not merely
asymptotically right.

**Every remaining term is non-negative and appears on the upper side.**
These are `rho/(8N')`, `pi_2 A6`, `pi_3 T8` and `pi_3 sum_{i>=2} R^i/i!`.
The last sum covers all orders (two `(3,4)` components and beyond), using
`i! >= 2*3^(i-2)` and `R < 3`.  For `j >= 8`, every product of factors
`(1-2i/m)` lies in `[0, pi_3]`, because `2i <= m-2`.

**Target.**  `TV <= rho` is equivalent to `theta <= 1/(1-rho)` (with
`rho < 1`, which is checked).  The proof establishes
`theta - 1 <= rho + rho^2 <= rho/(1-rho)`.  The inequality direction is
correct.

**Division by `pi_1 t^2`.**  The terms `c_1..c_4` and the target
`(4/9) pi_1` were re-derived.  Rough sizes of the second-order budget: two
`(3,4)` components contribute about `rho^2/2`, and the `(4,6)` component about
`(3/m) rho^2`.  These match the author's `c_4` and `c_2`.

**Step 4 numbers.**  All recomputed:

- `m = 4`: `1/192`.
- `m = 6`: `0.0766`.
- `8 <= m <= 18`: `c_1 < 0.0014`, `c_2 < 0.0835`, `c_3 < 0.0457`,
  `eps' < 0.18`, `R < 0.2023`, `c_4 < 0.1721`, `Y < 0.3027 < 1/3`.
- `m >= 20`: `Y < 0.3708 < 0.4`.

The monotonicity uses ("t-bound decreases in `m`", "`(m-4)/m^2` is maximal
at `m = 8`", "`(1-4/m)(1-6/m)` is maximal at `m = 18` within 8..18") are
correct.

**Lemma A.7.**  It feeds `c_3` and `eps'` and is correct.

Exact data (supporting evidence): `TV <= rho` holds on every cell I checked.
`TV/rho` at `N = 4m^2` lies in `[0.92039, 0.92130]` for `4 <= m <= 60`, which
agrees with the author.

Verdict: **claim 3 is proved.**  The sharp-constant statement (2/3 cannot be
lowered) is also correct.

## 3. Claims 2, 4, 6, 7 and the boundary cases

- **Claim 2** (`rho/(1+rho) <= TV <= M1` for all `N >= m`): proved.  Exact
  check: no violation of the lower bound for any `m <= N <= 4m^2`, `m <= 60`.
  No violation of `TV <= M1` (exact `h`) for `m <= 30`.
- **Claim 4** (`TV <= m^2/N` on `N >= 2m^2`; `TV <= 2m^2/N` for all
  `N >= m`): proved.  No violation in my scans.
- **Claim 6** (`Q`): proved.
  - `Q(Omega^c) <= E1` is sharper than my blind upper bound and exact at
    `m = 4`.
  - The two-sided bounds on `TV(U,Q)` for `N >= 4m^2` hold.
  - Exact check against my `m <= 12` polynomial tables (2424 `(N,m)`
    points): Props 8.2 and 8.4, Thm 8.6 (a)–(d) and `Q(Omega^c) = E1` at
    `m = 4` all hold.
- **Claim 7** (sampler): proved.  The author's `sampler_d.py`, re-run, reports
  `all_ok` on its exhaustive exactness checks.  My blind `a5_sampler.py`
  independently checked exactness of the same 2^n-to-1 construction.
- **Boundary cases:** accepted; identical to my blind A6.

## 4. Computations: proof ingredients versus supporting evidence

**Proof ingredients** (finite exact verifications of stated finite claims),
all recomputed independently:

1. **Thm 6.5 Step 3 table, `P2(2m^2,m)` for `m = 4..18`.**  My exact values
   are 0.223196, 0.448436, 0.460848, 0.450858, 0.438680, 0.427710, 0.418387,
   0.410544.  The printed table rounds each of these up to the same digits.
2. **Computer-assisted range** (Section 0, last row; Section 12.2): `TV <= m^2/N`
   for `N >= ceil(5m^2/4)`, every even `4 <= m <= 200`.
   - Ingredient: `max_m ceil(5m^2/4) * M1bar/m^2 = 0.926909` at `m = 12`.
     Recomputed: equal.  At `N = 2m^2` the value is 0.752512.
   - The bound needs the exact `q = 2` terms (`h(3,4) = 24`, Lemma 3.5(3)).
     With the crude bound `27` also at `q = 2`, the maximum would be 1.0117
     and the claim would fail, so the text's definition matters.  The script
     uses the exact terms, consistent with the text.
   - The monotonicity of `N*M1bar` in `N` is proved in the text; I re-derived
     the factor pairing.
3. **Hand-arithmetic constants.**  The author's `check_constants.py` (95
   inequalities) was re-run in my scratchpad: all ok.  The three
   floating-point facts are true: `e^4 = 54.598`, `e^4/64 = 0.85310`,
   `e^{32/9} = 35.0068`.  I independently re-derived the constants of Thms
   6.4, 6.5, 8.6(d), A.5, A.7, A.8 (section 1).
4. **Lemma A.6.**  It is a hand proof; my tables agree.

**Supporting evidence only:**
- the 656-cell exact `TV` grid (my values agree on all 145 compared cells, with
  no mismatch), the dense scans and `TV <= rho` on the computed cells;
- literal enumerations for `Q`, and the sampler Monte Carlo and bit-level checks;
- the Hurwitz comparison, the (SG-3) table check, and the `S_DYZ` evaluations.

I also re-ran the author's `check_constants.py`, `check_tv_bounds.py`,
`check_q.py` and `sampler_d.py` in my scratchpad, with outputs written there
and not into any role directory.  All four report `all_ok = True`.  I did not
re-run `check_counts.py`; its content (counts, `h` table) is covered by my own
independent tables.

My files: `review_a_checks.py`/`.json`, `review_a_section11.py`/`.json`.

## 5. Comparison with my blind report

No claim or constant of the author contradicts my blind report, and no claim
of mine is contradicted.  Where both give a bound, both are valid and the
author's is sharper:

| quantity | blind (mine) | author |
|---|---|---|
| A2 constant on `N >= 4m^2` | `C = 1.04` (via `exp(Gamma m^2/n) - 1`) | `TV <= rho < (2/3)m^2/N`, sharp |
| A4 lower constant on `N >= 4m^2` | `c' = 0.27` | `4/13 = 0.3077` |
| upper bound on `TV(U,Q)` | `1.54 m^2/N` | `0.9 m^2/N` |
| upper bound on `Q(Omega^c)` | `E1`-type plus a second-order term | `E1` (exact at `m = 4`) |

All limits agree: `2m(m-2)/3`, `m(m-2)/3`, `m(m-2)/6`.  The exact values also
agree: the `m = 4` closed form, `17/20`, `2/9`, `4/9`, 145 grid cells, the
`P2` table and the `M1bar` maxima.

Why the author gets `TV <= rho` where I did not: my bound
`theta - 1 <= exp(Phi) - 1` dropped the factors `prod(1 - 2i/m)` and used
`exp`.  The author keeps those factors, takes `k = 4, 6` exactly, and compares
the second-order terms with `rho^2`.  The author's `R(N,m)` is my `Phi`.

The two samplers are both correct.  The author truncates each loop and gets an
exact mixture with `p_r <= (3m/2)(17/32)^r`.  I used a global trial budget,
coupling, and `2^-lambda`.

## 6. Section 11 against the sources

Read and verified against the source:
- `notes/project-map/RESULTS.md`, lines 176–210, anchors `s-sparse-old` and
  `s-sparse`.  These confirm:
  - `P = N+m+2` and `K = max{v <= N : v^(2v) <= P^4}`;
  - H0 admits a component iff `g <= 1` or `v <= K`; H1 iff `v <= K`;
  - expected `O(P^20)` bits;
  - S-SPARSE-OLD: `m^3 <= N^2`, `eta = exp(-(ln N)^2/(10 ln ln N))` from
    `N >= 2^160`, else 1;
  - S-SPARSE: `m <= N^(2/3) ln N/4`, constant 48, onset `2^2048`.
- `experiments/20260922-sparse-global-sampler/proof.md`, Sections 1–5:
  - H0 and H1 are exactly uniform on their word sets, with `B ⊆ A ⊆ Omega`;
  - marking identity (1) is the author's (SG-1);
  - majorant (3), `A_g(v) <= v^(v-3) b_v^g/g!` with `b_v = (v^3-v)/36`, is
    (SG-3);
  - fresh-pair incidence (4), `S(N-v,k-q)/S(N,k) <= 4^q q! C(k,q)/D^(2q)`
    with `D = N-2k+1`, is (SG-4);
  - Section 5 applies these to the event "some component has `v > J`".
- `experiments/20260922-sparse-boundary/proof.md`: SB-T1.v1 range and `eta`;
  the formula (FG); Section 4 notes the rising-factorial denominator.

The author's descriptions are accurate.  Also verified:
- The negative argument "A2 does not follow from the statements" holds: since
  `A ⊆ B ⊆ A_H0`, `TV(U,D) >= TV(U,H1) >= TV(U,H0)`, and the error sizes
  differ.
- The algebraic identification of (SG-4) with Lemma 5.2: I converted
  `S`-ratios to `Z`-ratios, and they agree with `D^(2q)` in place of
  `rise(N',2q)`.
- My recomputation of `S_DYZ*N/m^2` over even `4 <= m <= 40` gives maxima
  0.88668, 0.68759, 0.65622, 0.63342 at `N = m^2`, `2m^2`, `4m^2`,
  `1000m^2`.  The author states 0.887, 0.688, 0.657, 0.634.
- `S_DYZ >= TV` on all those cells.
- The majorant (SG-3) holds on all 465 nonzero cells of my exact table
  (`v <= 31`, `k <= 60`), with equality exactly at the 30 cells with `g = 0`.

Not verified: correctness of the SG-T1.v1 and SB-T1.v1 proofs (their map
status is accepted-inherited and I did not re-audit them), the
Dubrovin–Yang–Zagier recursion (literature, not checked), and the H0/H1
implementations.

**Wording correction.**  The author says (SG-3) is something "S-SPARSE-OLD
imports from Dubrovin–Yang–Zagier".  Per the source, SG-T1.v1 imports only
the DYZ recursion (its Eq. (2)) and the genus-zero value, and *derives* (3)
in its own Section 3.  The `conditional` label on `S_DYZ` remains
appropriate.  The dependency is "DYZ recursion (literature) + SG-T1.v1 §3
(accepted-inherited, not re-audited)".

## 7. Points needing a correction (labels or wording only)

1. **Section 11 wording on (SG-3):** see section 6.
2. **Section 12.1, status of `TV <= rho` on `m <= N < 4m^2`.**  For each fixed
   `m` this is a finite statement.  The author's own dense scan (all `N` up to
   `6m^2` for `m <= 16`, reported as exact) therefore already settles it for
   even `m <= 16`.  My independent exhaustive scan (exact integer comparisons
   for every `N` in `[m, 4m^2]`, `review_a_checks.json`) proves it for every
   even `m <= 60`.  Combined with Thm A.8:
   **`TV <= rho` for all `N >= m` and every even `m <= 60`**
   (computer-assisted).  On the window the largest observed `TV/rho` is
   0.92094, at `m = 60`, `N = 4m^2 - 1`.  It remains conjectured for
   `m > 60`.
3. **Section 12.2, conjecture `sup N TV/m^2 = 2/3`.**  This follows from
   conjecture 12.1:
   - for `2N > m(m-1)`, `N*TV/m^2 <= N*rho/m^2 = (2/3)(1-2/m) N/N' < 2/3`;
   - for `2N <= m(m-1)`, `N*TV/m^2 <= N/m^2 < 1/2`.

   It therefore holds for every even `m <= 60`.  The maximum of
   `N*TV/m^2` over `N < 4m^2`, `m <= 60`, is 0.5959.  Suggested label:
   "conjectured for `m > 60`; implied by 12.1".

No other correction is needed.  In particular, every constant and every range
in Sections 0–10 and Appendix A is correct as written.

## 8. Closing list

**Certified as proved in this exact version** (hash `742bf08e...4340`):
1. A1 and `TV = 1 - |A|/W` (Prop 2.1, Lemma 2.2).
2. `rho/(1+rho) <= TV <= M1(N,m)` for all `N >= m` (Prop 4.1, Thm 5.3).
3. `TV <= rho < (2/3)m^2/N` for `N >= 4m^2`, with 2/3 optimal (Thm A.8).
   Also the first-moment form `TV <= rho(N/(N-m+2))^3 + 6.3m(m-2)(m-4)/N'^2
   <= min{rho(1+14m/N), (3/4)m^2/N}` (Thm 6.4), and Cor A.5.
4. `TV <= m^2/N` for `N >= 2m^2` (Thm 6.5), and `TV <= 2m^2/N` for all `N >= m`
   (Cor 6.6).
5. `TV >= m^2/(3N+m^2)` for `m >= 4`, and `lim N*TV = 2m(m-2)/3` (Thm 7.1).
6. Prop 8.2, Prop 8.4 (equality at `m = 4`), Thm 8.6 (a)–(e).
7. Props 9.1–9.3 and Thm 9.4 (sampler, cost, non-dyadic worst case,
   truncation error `(3m/2)(17/32)^r`).
8. Section 10, boundary cases.
9. Computer-assisted: `TV <= m^2/N` for `N >= ceil(5m^2/4)`, even
   `4 <= m <= 200`.
10. Section 11, negative part, and the derivation of A2 from (SG-1) and
    (SG-4) plus Lemma 3.5(4).  The `S_DYZ` bound is correctly labelled
    conditional.

**Needing correction (wording or label only):**
- Section 11: "(SG-3), derived in SG-T1.v1 §3 from the imported DYZ recursion
  and genus-zero value", not "imported from DYZ".
- Section 12.1: "`TV <= rho` for all `N >= m` is proved (finite computation
  plus Thm A.8) for every even `m <= 60`; conjectured for `m > 60`."
- Section 12.2: "implied by 12.1, hence proved for every even `m <= 60`."

**Could not verify:**
- the SG-T1.v1 and SB-T1.v1 proofs and the DYZ recursion behind the
  conditional `S_DYZ` bound (outside the review scope; not re-audited);
- conjecture 12.1 for `m > 60`.
