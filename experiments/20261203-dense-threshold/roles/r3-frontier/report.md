# Frontier and independent analytic audit

Coordinator transcription of the worker's two final reports. This worker
used explicit supplied mathematical excerpts only. It had no callable tools,
did not inspect repository files, and did not execute computational checks.

## Frontier clarification: proved consequences of supplied inputs

The recorded slow theorem says that for each sufficiently large even m some
N_m lies between c*m^(3/2)/(log m)^2 and C*m^(3/2). Inverting these two
bounds gives, for those selected pairs only,

    c' N_m^(2/3) <= m <= C' N_m^(2/3)(log N_m)^(4/3).

They form an unbounded sequence, and their mixing lower bound is at least
exp(c'' N_m^(2/3)/(log N_m)^2). This does not assert slowness for every N,
every length in the band, or a full side of a threshold curve.

For m=4, K345=(1/2)I+(1/4)H3+(1/4)Pi, where Pi is whole-word refresh.
Its gap is at least 1/4 and worst-case TV after t steps is at most (3/4)^t.
Therefore a monotone slow-below/fast-above description cannot cover all
lengths. The appropriate question is an eventual uniform fast regime.

The profile conductance estimate at m>=C N log N controls profile-measurable
cuts, not arbitrary cuts or restricted-fiber mixing. The Omega(N^4) quadratic
lower bound is compatible with polynomial mixing. All-endpoint pair
conductance at lengths [2B,4B-2], B=ceil(8Nlog(N+1)), remains a sufficient
missing premise for the recorded longer-length reduction.

## Corrected and rejected synchronization shortcuts

With progress probability p=N^-4 and at most r=ceil(N/2) successes needed,
K>=p^-1 max(2r,8 log(M/delta)) suffices for M inputs and failure delta.
Removing M=N! therefore removes only the logarithmic factor in the original
O(N^5 log N) square count, not a power of N. The worker's preliminary
O(N^4 log N) claim was corrected before synthesis.

All adjacent deck pairs number N!*binom(N,2)/2, and a spanning tree still
has N!-1 edges. Neither removes the factorial entropy. Fixed-seed
equivariance under the regular left action would make a map bijective,
so equivariance in law is not a synchronization certificate.

## Independent audit of the proposed N^6 log N improvement

Verdict: no blocking flaw found in the new progress or joint-density proof.
The following checks are analytic, not fresh whole-source certification.

1. Fix the preparation history before refresh and an independently uniform
   even root. Current square a remains uniform conditional on earlier
   labels/instructions. Its first favorable fallback has probability N^-2
   independent of a; the other deck ignores a and corrects its misplaced
   label. Thus q_i is independent of a when averaging the second correction.
2. The disjoint event count is (N-1)/N^4 * [s(s-1)-2c2], bounded below by
   b^2/(2N^3)>=2/N^3. Correcting a label splits a cycle, and the conditional
   ordinary second instruction has d compatible unused fallback values.
3. K=ceil(64N^4 log N) gives binomial mean >=128NlogN. Adaptive thinning
   does not need independent original success indicators. The lower tail
   <=exp(-16NlogN)<=1/(8N!) is adequate for both half union bounds.
4. Visit all predetermined extracted slots, including on preparation
   failures. Equal-only uniform refresh is symmetric on the full word space;
   unequal fibers hold. Arbitrary state-dependent choice of refresh kernels
   would not justify stationarity, but is not used in this construction.
5. Conditioning the whole joint experiment per original input has density
   1_E/P(E|X)<=16d/3. Correlation after conditioning is allowed. Uniform
   unconditioned physical marginals give every-stage domination immediately.
6. Accepted strings retain complete instructions, including fallback values
   unused by the reference but potentially used by other decks. A string
   with synchronizing halves has one even fixed root and one closed core.
   Sum d front-square extensions of mass 1/Z_m, root factor 1/H, and gate
   likelihood d^(m-2): density <=1/(delta*d*H*h_m)<=16/3. Hidden preparation
   histories have already been summed into the uniform final-word marginal.

The worker retains as dependencies the original uniformly successful
extraction, legal path-length bound, nonexpansion, two-slot splice count,
O(d^3) intermediate density and return smoothing h_m<=2/H. The coordinator
read those passages and reran their exact checker. This independent audit
does not claim to have reread those files.

Promote the new lemmas and the N^6 log N theorem with those dependencies
explicit. It improves a sufficient dense regime; a sharp transition,
quadratic mixing, and the all-endpoint base theorem remain unresolved.
