# Rare-cap slow-band derivation

Coordinator transcription of the final analytic report. Worker saw supplied
excerpts and had no tools; this is correlated internal review, not a blind
full-source or human audit. The coordinator owns all executed checks.

Verdict: promote from the supplied CB.2--CB.4 inputs.
Choose A>=max(c0^-1,4C1,1), a<=1/sqrt(4C1), K=floor(aN/sqrt m).
Then Lambda_k<=C0N4^-k for k<=K. Combining capped root <=C3N sqrt m
and full root >=c4m²/log²m, choose a0<=c4/(2C3). For EVERY
Am<=N<=a0m^1.5/log²m, pi(AK)<=2^-m. Disjoint doubled edges exist because
N>=m, so AK is nonempty; K grows and is <m/2 for large m.

The b-slot boundary gives delta<=4C0 N4^-sb/3,
sb=floor((K-b/2)/(b+1))+1. Substationarity pi_A P^j<=pi/pi(A) gives
exit probability <=t delta, with no reversibility assumption. Convexity yields
a slow individual state; for fixed b the polynomial prefactor is absorbed to
mixing>=exp(c_bN/sqrt m). Reversible indicator testing gives gap<=2delta.

Inversion is valid: all even C*N^(2/3)log^(4/3)N<=m<=epsilon N are covered,
with the sharper length-dependent exponent retained. For growing b,
b=o(N/(sqrt m logN)) suffices; uniformly over the band b=o(sqrt m/logm)
is sufficient. The global trap mass can be exponentially small, so no
almost-all-global-start guarantee. Conditional fractions follow by Markov.
No new unproved mathematical step remains once the quoted CB uniformity is
confirmed from source by the coordinator.
