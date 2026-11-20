# Hand-back: u1-exact-reference (Opus 5.5, effort max)

Received by the coordinator 2026-11-20 (see STATE.md for the time).  Verbatim
final message of the worker.  The harness refused to let the worker write
`report.md`; `make_tables.py` in its directory prints every table from the JSON.

---

u1-exact-reference finished E1–E5. All values use exact int/Fraction arithmetic on Python 3.14.4 at commit 4e5bd9e. Every JSON records its command and runtime. Convention: (p*q)[x]=p[q[x]], rightmost first.

report.md is missing. The harness blocks subagents from writing report .md files, and I did not work around it. `python3 -B make_tables.py {e1,e2,e2s,e3,e4,e5,e5ab}` prints every report table from the JSON. checkpoint.md holds the status, a cross-validation table and the file list.

E1: |Omega(N,m)| for N,m ≤ 20. For N,m ≤ 12 every cell agrees across at least 3 independent methods (character formula, cycle-type DP, component recursion seeded by a group DP; plus a group-element DP for N ≤ 8 and brute force on small cells). 27, 120 and 3936 reproduce, including by brute force. The extension has at least 2 methods per cell.

E2: TV(U,D) = 1 − |A|/|Omega|, even m ≤ 40, N from m to 1e9. Two independent routes give identical polynomial coefficients for |Omega|, and a direct DP checks every tabulated N.
- lim N·TV = 2m(m−2)/3, exact for each m ≤ 40.
- Next term −m(m−2)(8m²−24m+21)/(36N); the closed form is empirical, verified for all m ≤ 40.
- For every integer N in [m, 20000], N·TV is non-decreasing and below the limit, so TV < (2/3)m²/N there.
- N·TV/m² at N=m² runs from 0.29 (m=4) to 0.47 (m=40).

E3: even m ≤ 12, all N. Canonical-pattern enumeration and component recursion with independent seeds agree as polynomials; the literal Q process matches 28 small cases.
- lim N·TV(U,Q) = m(m−2)/3; lim N·Q(Omega^c) = m(m−2)/6.
- For N ≥ 5, TV(U,Q) equals the U-mass of identity words with an odd letter multiplicity.

E4: 8 pairs plus 3 inverse-closed extensions; phi is non-injective in P2 and P5, phi(S) not inverse-closed in P1, P4–P7. Ball isomorphism is verified condition by condition.
- B2 holds in every case.
- First difference at exactly 2r*+2 for P1, P2, P3, P8, so the radius is attained; at 2r*+3 when the shortest relation is odd.
- Positive Sanov words in SL₂(F₁₀₁) vs SL₂(F₁₀₃) agree up to m=17 despite r*=6; mixed words differ at 14.

E5 (transpositions): delta on the full E1 grid and for all N, m ≤ 12, with the two independent methods agreeing. Membership in T uses literal rewriting BFS, a crossing-matching criterion (proof in docstring) and a greedy Coxeter reduction; all three agree on about 2.8M words.
- lim N·delta = m(m−2)/3, half the TV(U,D) limit.
- delta = TV(U,Q) exactly at m=4.
- The first even-multiplicity identity words outside T appear at m=6: ((ab)(ac)(bc))², 6·C(N,3) of them.

E5 (abelian): Hamming[7,4], the same with a duplicated column, and Hamming[15,11], for m ≤ 20, with 3–4 methods agreeing. delta(m=4) = 24/43, 43/65 and 168/211.

Files are in roles/u1-exact-reference/:
- results: e1_omega, e2_tv_ud, e3_tv_uq, e4_locality, e4_bruteforce_check, e5_delta, e5_abelian, summaries, pattern_counts, evenword_counts, qdef_checks, t_validation (.json)
- method modules: omega_char, omega_classdp, omega_groupdp, components, t_membership, patterns, evenwords, qprocess, meta (.py)
- drivers: e1_omega, e2_tv_ud, run_patterns, run_seeds, run_qdef, validate_t, e3_e5, e4_locality, e4_bruteforce_check, e5_abelian, summaries, make_tables (.py)
- checkpoint.md
