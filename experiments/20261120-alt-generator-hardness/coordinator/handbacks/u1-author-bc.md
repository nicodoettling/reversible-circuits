# Hand-back: u1-author-bc (Fable 5.2, effort max)

Received by the coordinator 2026-11-20 (see STATE.md for the time).  Verbatim
final message of the worker.  The harness refused to let the worker write
`report.md`; its `checkpoint.md` holds the full report.

---

u1-author-bc, Statements B and C. Author proofs only, not cross-reviewed. All script assertions pass.

report.md is missing: the harness refused to create a file of that name and I did not work around it. checkpoint.md holds the full report (claims table, repairs, missing steps, hashes); copy it if the run needs report.md.

CLAIMS (claim | status)
B1, B2 true as stated | proved
B2 hypothesis ⟺ signed identity words (letters s, s^-1) agree up to length 2r+1; isomorphism unique | proved
B3: radius optimal (Z/(2r+2) vs Z); sphere edges needed exactly at m=2r+1; hypothesis necessary iff phi(S) inverse-closed, otherwise the loop graph is the exact object; non-injective phi harmless | proved
B4: equality for all k<=m iff no nontrivial kernel element is a product of <=m generators | proved
B5: U(k), k<=m, depends only on relations of length <=m; equals the law of <S|R_m> | proved (my formulation)
B6: comparison principle, relator-list certificate, TV(U_G,U_Gamma)=delta | proved
C1 | proved
C2: p = delta-(P(T)-U(T)) for exact-identity samplers; p >= delta-a-f generally | proved
C3: T-test efficiency needed only for the second sentence; replacement is an efficient one-sided test; oracle model where the conclusion fails | proved; concrete-library version unresolved
C4 with explicit errors; TV(U^q,U_T^q)=1-(1-delta)^q | proved
C5(i): audited A6 = C2 with T=all-even words, delta_A >= 1-2^n tau(m), averaged over A | proved from audit-accepted A1, A3
C5(ii): even m>=4, N>=16m^2: (m(m-2)/3N)(1-2m^2/N) <= delta <= (m(m-2)/3N)(1+14m^2/N); delta <= TV(U,D) <= 3m^2/2N | proved
C5(ii) exact table N,m<=12 (delta(3,4)=4/9, delta(4,6)=30/41) | exact computation
C5(iii): finder = collision finder for the Cayley hash on reduced words, total length <=m, parity of m | proved

FALSE OR IMPRECISE AS WRITTEN
- B2 with directed distance is false: S={a}, Z/3 vs Z, r=1, m=3.
- B4: the undirected kernel condition is not necessary without inverse-closure ((Z/5)^2 -> Z/5).
- C2, second sentence: the premise is false against nonuniform adversaries when delta>0; it must be a uniform assumption.
- C4 omits "T efficiently recognizable".
- C5(iii): [[1,1],[0,1]], [[1,0],[1,1]] satisfy a length-6 relation over Z, so freely trivial T is wrong for that pair.

NOT PROVED
- C3 for a concrete library: this is the decision question, and assuming it is circular.
- delta(N,m) for N<16m^2; growth of delta_m in SL_2(F_p); systole bounds for a cryptographic library; LCS and collision hardness.

Overlap with Statement A, uncoordinated: |Omega(N,m)| <= (m-1)!! M^(m/2) e^(m^2/N) for N>=16m^2; lim N*TV(U,D) = 2m(m-2)/3.

FILES in roles/u1-author-bc/: proof-b.md, proof-c.md, check_b.py, check_c_transp.py, check_c_other.py, their .json and .stdout.txt outputs, checkpoint.md.
