# Checkpoint: u1-author-a (Statement A, transposition control)

State: FINAL.  All deliverables are complete except that the file `report.md`
could not be created: the Write tool of this worker session rejects report
files for subagents.  I did not work around that block.  The content that
`report.md` was to carry (claims table, constants, open points, file list) is
kept below, and the same claims table is in `proof-a.md`, Section 0.  The
coordinator can copy this file to `report.md` if the run needs that name.

Run `experiments/20261120-alt-generator-hardness`, unit U1, role
`u1-author-a`.  Repository commit at start
`4e5bd9e3e67d29e17fda8ad2998c0ef2ba004ba0`, branch
`research/alt-generator-hardness-20261120`.  Python 3.14.4, standard library
only, `python3 -B`.  Nothing outside this role directory was written; no
other role directory and nothing under `coordinator/` was read.

Full statements and proofs: `proof-a.md`.  "proved" below is the author's
label; no claim has been cross-reviewed yet.

## Theorem as proved

Let `m = 2n >= 2` be even, `N >= m`, `N' = N-m+1`, `rho = 2m(m-2)/(3N')`,
`TV = TV(U(N,m), D(N,m))`.

1. `A(N,m)` is a subset of `Omega(N,m)`; `|A(N,m)| = (m-1)!! (N)_m / 2^n`;
   `TV = 1 - |A(N,m)|/|Omega(N,m)|`.
2. For all `N >= m`: `rho/(1+rho) <= TV <= M1(N,m)`, where
   `M1 = sum_{q=2..n} sum_{v=2..q+1} C(N,v) h(v,2q) 4^q (n)_q / ((2q)! N'(N'+1)...(N'+2q-1))`
   and `h(v,k)` counts connected identity words (`h(2,4) = 1`, `h(3,4) = 24`,
   `h(v,k) <= C(v,2)^(k-1)`).
3. For `N >= 4m^2`: `TV <= rho`, hence `TV < (2/3) m^2/N`, and `2/3` is the
   best possible constant in A2 (Theorem A.8, exponential formula).  By the
   first-moment method alone, on the same range:
   `TV <= rho (N/(N-m+2))^3 + 6.3 m(m-2)(m-4)/N'^2 <= min{ rho (1 + 14m/N), (3/4) m^2/N }`
   (Theorem 6.4).
4. For `N >= 2m^2`: `TV <= m^2/N`.  For all `N >= m`: `TV <= 2m^2/N`.
5. For `m >= 4`, `N >= m`: `TV >= m^2/(3N+m^2)`.  For fixed `m`:
   `N * TV -> 2m(m-2)/3`.

Explicit constants for A2: `(c, C) = (1/4, 2/3)` (optimal `C`) and
`(c, C) = (1/2, 1)`.  The range `m <= N^(1/4)` is contained in `N >= 4m^2`.
A4: `c' = 1/(3+c)`; on `N >= 4m^2`: `rho/(1+rho) <= TV <= rho`.

## Claims

(In the tables `#X` is the number of elements of `X`.)

| claim | status | where proved | check |
|---|---|---|---|
| A1 count and inclusion | proved | Prop. 2.1 | `check_counts.py` C2, literal enumeration, 12 cells |
| `TV = 1 - #A/#Omega` | proved | Lemma 2.2 | used throughout |
| component type `(v,k)`: `k` even, `k >= 2(v-1)` (project input, reproved) | proved | Lemma 3.2, Cor. 3.4 | C3/C4: every identity word of 15 cells; `h` table `v<=9`, `k<=16` |
| `TV >= rho/(1+rho)` for all `N >= m` | proved | Prop. 4.1 | `check_tv_bounds.py` F0, 656 cells + dense scan |
| marking identity, incidence inequality | proved | Lemmas 5.1, 5.2 | C6 on enumerated words; F2 on 656 cells |
| `TV <= M1(N,m)` for all `N >= m` | proved | Thm. 5.3 | F1, 656 cells + all `m <= N <= 6m^2`, `m <= 16` |
| closed form `P2` when `rbar < 1` | proved | Lemmas 6.1 to 6.3, (6.2) | F4, F5 |
| A2 on `N >= 4m^2` with the optimal constant: `TV <= rho < (2/3)m^2/N` | proved | Thm. A.8 (Lemmas A.6, A.7) | H1 to H5: `TV <= rho` on all 330 exact cells in range and dense scan; closed-form chain for even `m <= 3000`; C7 |
| A2 on `N >= 4m^2`, `C = 3/4`, and `TV <= rho(1+14m/N)` (first-moment method) | proved | Thm. 6.4 | F6 exact `TV` (`m <= 60`), arithmetic for even `m <= 3000` |
| A2 on `N >= 2m^2`, `C = 1`; `TV <= 2m^2/N` for all `N >= m` | proved | Thm. 6.5, Cor. 6.6 | F8, table for `m <= 18`, arithmetic for even `m <= 3000` |
| A4: sharp for `m >= 4`; limit `2m(m-2)/3`; `TV = 0` for `m = 2` | proved | Thm. 7.1 | F7; table `A4_N_times_TV` in `out_tv.json` |
| A3: `Q(A) = q_A`, `Q` conditioned on `A` is `D`, `TV(Q,D) = 1-q_A` | proved | Prop. 8.2 | `check_q.py` Q2 |
| A3: `E1(1 - m(m-2)(2N-3)/(4N(N-1))) <= Q(Omega^c) <= E1`, `E1 = m(m-2)(N-2)/(6N(N-1))` | proved | Lemma 8.3, Prop. 8.4 | Q3, Q4 (literal, 38 cells; pattern method, all `N`, `m <= 8`) |
| A3: for `N >= 4m^2`, `m >= 4`: `(m(m-2)/(3N))(1 - (3/4)m^2/N) <= TV(U,Q) <= (m(m-2)/(3N))(1 + 6.8 m^2/N)` | proved | Thm. 8.6 | Q5 to Q8 |
| A5: `SampleD` exact; `E[bits] <= lam m 2^lam/N' + (m-2) ceil(log2(m-1))`; unbounded worst case forced for `N >= 3`; `E[bits] >= log2 #A` | proved | Props. 9.1, 9.2 | `sampler_d.py` S1 to S5 |
| A5 conclusion (negligible TV, `poly(m,lam)` time, identity on every run), expected-time and worst-case readings | proved | Prop. 9.3, Thm. 9.4 | S2 bit-level exhaustive law of the truncated sampler |
| A6 boundary cases | proved | Section 10 | literal enumeration |
| A7: A2 does not follow from the statements S-SPARSE / S-SPARSE-OLD | proved | Section 11 | – |
| A7: bound `S_DYZ` from the S-SPARSE-OLD lemmas with the DYZ majorant | conditional (imported majorant, not reproved) | Section 11 | majorant holds on exact `h` table `v<=31`, `k<=60`; `TV <= S_DYZ` on the tabulated rows |
| second proof of A2 on `N >= 4m^2` (`C = 4/5`) via the exponential formula | proved | Appendix A | K2 to K7 |
| `TV <= rho` for `m <= N < 4m^2` | conjectured (empirical on all computed cells) | Section 12 | `emp_TV_le_rho` |
| `sup_{N >= m} N TV/m^2 = 2/3` | conjectured; proved: equal to `2/3` over `N >= 4m^2`, in `[2/3, 2]` over `N >= m` | Section 12, Thm. 7.1(5) | – |
| `TV <= m^2/N` for `N >= (5/4)m^2`, even `4 <= m <= 200` | proved for these `m` only (computer-assisted) | Section 12 | `wider_range_computer_assisted` |
| Hurwitz formula `h(v,2v-2) = (2v-2)! v^(v-3)` | empirical (`v <= 12`), not used | Section 3 remark | C4 |

Sampler table (AGENTS.md format):

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| `SampleD(N,m)` | `D(N,m)` exactly; `U(N,m)` only up to `TV <= rho < (2/3)m^2/N` for `N >= 4m^2` | yes, every output | not applicable (independent draws, no walk) | exhaustive bijection (7 cells), bit-level exhaustive law of `SampleD_r` (7 cells), exact TV to `U` | keep as control |
| `Q(N,m)` | not an identity-word law | no: `Q(Omega^c)` is about `m(m-2)/(6N)` | not applicable | exact enumeration, 38 cells, and pattern method | reject as exact-identity sampler; to first order twice as close to `U` as `D` |

## Not proved, and the first missing step

- `TV <= rho` on the window `(2/3)m(m-2)+m-1 < N < 4m^2`, and the sharp
  universal constant `2/3` for all `N >= m` (proved: `2/3` on `N >= 4m^2`,
  `1` on `N >= 2m^2`, `2` in general).  First missing step: a bound on
  connected identity words without the `v^v` loss of
  `h(v,k) <= C(v,2)^(k-1)`, for instance

  > Lemma M: `h(v, 2v-2+2g) <= (2v-2+2g)! v^(v-3) ((v^3-v)/36)^g / g!`

  (the Dubrovin-Yang-Zagier majorant imported by S-SPARSE-OLD), fed into the
  second-order argument of Appendix A (which bounds `theta`).  A first-moment
  bound cannot go below `rho`.
- No closed formula for `|Omega(N,m)|`; nothing for `m^2 >> N`.

## Statements needing a precise reading (none false as written)

- A1: for `N < m` read `N!/(N-m)!` as `(N)_m = 0`.
- A4: `m >= 4` is necessary (`TV = 0` at `m = 2`).
- A5: an exact sampler for `D(N,m)` has unbounded worst-case bit cost when
  `N >= 3` (`|A(N,m)|` is not a power of two).  The conclusion holds with
  expected polynomial time for `D` itself, and with worst-case polynomial
  time for the truncated law `D_r`, at an extra error `<= (3m/2)(17/32)^r`.

## Proof route (for a reader who has to resume)

1. Support graph of an identity word; each component `(v,k)` has `k` even and
   `k >= 2(v-1)` (every merger of support components is a cycle join; joins
   and cuts are equal in number).  `A` = all components of type `(2,2)`.
2. Lower bound: the class `B` with one `(3,4)` component has `|B| = rho |A|`.
3. Upper bound: union bound over components of type other than `(2,2)`;
   marking identity for `E[X_{v,q}]`; incidence inequality (insert `q` fresh
   doubled transpositions) bounds `|Omega(N-v,m-2q)|/|Omega(N,m)|`.
4. Closed form: exact `q = 2` terms; tail by `h <= C(v,2)^(k-1)` and a
   geometric ratio `rbar` that keeps the falling factorial `(m/2)_q`.
5. Appendix A (independent of 3 and 4): exponential formula,
   `theta <= sum_j r_j (2/N')^j (m/2)_(j/2) <= 1 + ((m-2)/m)(exp(R)-1)`.
6. Sharp bound: keep the factors `(1-2/m)`, `(1-4/m)`, `(1-6/m)` of
   `(m/2)_(j/2)`, use exact `h(.,4)`, `h(.,6)` and the crude bound from
   `k = 8` on, and compare with `rho/(1-rho) >= rho + rho^2`.

## Reproduction

```text
cd experiments/20261120-alt-generator-hardness/roles/u1-author-a
python3 -B check_counts.py        # 75 s,  out_counts.json,  all_ok = true
python3 -B check_tv_bounds.py     # 103 s, out_tv.json,      all_ok = true   (argument MMAX, default 60; MMAX = 40 takes 5 s)
python3 -B check_q.py             #  9 s,  out_q.json,       all_ok = true
python3 -B sampler_d.py           #  5 s,  out_sampler.json, all_ok = true   (seeds 20261120, 1, 2, 3)
python3 -B check_constants.py     # <1 s,  out_constants.json, all_ok = true (95 inequalities)
```

Peak memory below 130 MB.  Each script exits non-zero if any check fails.
Monte Carlo is used only in `sampler_d.py` S3 (bit-cost means, frequency
tables); every other number is exact integer or rational arithmetic.

## Files

- `proof-a.md`: theorems and proofs (Sections 0 to 13, Appendix A).
- `lib_exact.py`: exact counting library (`|Omega|` by enumeration, Cayley
  walk, cycle-type DP, character formula; `h(v,k)`; support polynomial).
- `check_counts.py`, `out_counts.json`: counting lemmas on enumerated words.
- `check_tv_bounds.py`, `out_tv.json`: exact TV, every inequality of
  Sections 4 to 7 and Appendix A (including the sharp bound), Section 11 and
  12 numbers.
- `check_q.py`, `out_q.json`: the law `Q` (Section 8).
- `sampler_d.py`, `out_sampler.json`: sampler for `D` (Section 9).
- `check_constants.py`, `out_constants.json`: arithmetic of the hand-computed
  constants in the proofs.
- `checkpoint.md` (this file).  `report.md` is missing for the reason given
  at the top.

`git status --short` at the end shows, from this role, only the untracked
directory `experiments/20261120-alt-generator-hardness/roles/` (this role's
files inside it); no tracked file was modified by this role.
