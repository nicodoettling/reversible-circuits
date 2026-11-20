# Hand-back: u1-author-a (Fable 5.2, effort max)

Received by the coordinator 2026-11-20 (see STATE.md for the time).  Verbatim
final message of the worker.  The harness refused to let the worker write
`report.md`; its `checkpoint.md` is marked FINAL and holds the same content.

---

STATEMENT A, role u1-author-a. All status labels are the author's; nothing is cross-reviewed yet.

THEOREM AS PROVED. m even >= 2, N >= m, N' = N-m+1, rho = 2m(m-2)/(3N'), TV = TV(U(N,m),D(N,m)).
1. A1: A subset of Omega, |A| = (m-1)!!(N)_m/2^(m/2), and TV = 1 - |A|/|Omega|.
2. Every N >= m: rho/(1+rho) <= TV <= M1(N,m), an explicit first-moment sum.
3. A2 on N >= 4m^2: TV <= rho < (2/3)m^2/N, and 2/3 is the best possible constant (c = 1/4, C = 2/3). It contains every m <= N^(1/4).
4. N >= 2m^2: TV <= m^2/N. Every N >= m: TV <= 2m^2/N.
5. A4: sharp. For m >= 4, TV >= m^2/(3N+m^2); lim N*TV = 2m(m-2)/3; TV = 0 at m = 2.
6. A3: Q(A) = (N)_m/(N(N-1))^(m/2); Q(Omega^c) <= m(m-2)(N-2)/(6N(N-1)), equality at m = 4; for N >= 4m^2, TV(U,Q) lies between (m(m-2)/(3N))(1 - 0.75m^2/N) and (m(m-2)/(3N))(1 + 6.8m^2/N).
7. A5: exact sampler with expected bits <= lam*m*2^lam/N' + (m-2)ceil(log2(m-1)); worst case is necessarily unbounded for N >= 3; a truncated variant is worst-case polynomial at extra error (3m/2)(17/32)^r. The conclusion holds: for m <= lam^a, TV < 1.5 lam^(2a) 2^(-lam).

CLAIMS (claim | status)
A1, A2, A3, A4, A5, A6 | proved
A7: A2 does not follow from the S-SPARSE statements (inclusion goes the wrong way, bound 1 below 2^160, runtime poly(N)) | proved
A7: A2 follows from their marking and incidence lemmas plus a count bound; version using the imported DYZ majorant | conditional
TV <= rho for m <= N < 4m^2 | conjectured; holds on all 656 exact cells
sup of N*TV/m^2 over all N >= m equals 2/3 | conjectured; proved at most 2

A2 has two independent proofs (first moment, C = 3/4; exponential formula, C = 4/5). The sharp constant uses the second.

NOT PROVED. TV <= rho on the window (2/3)m^2 < N < 4m^2. First missing step: a bound on connected identity-word counts without the v^v loss of h(v,k) <= C(v,2)^(k-1), e.g. the DYZ majorant.

FILES in roles/u1-author-a/: proof-a.md, checkpoint.md, lib_exact.py, check_counts.py, check_tv_bounds.py, check_q.py, sampler_d.py, check_constants.py, five out_*.json. All five scripts exit 0 with all_ok true; the longest takes 104 s.

report.md is missing. The Write tool rejected report files for subagents and I did not work around it. Its content is in checkpoint.md, marked FINAL; copy it if the run needs that filename.
