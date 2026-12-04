# Fresh-square potential candidate and compaction obstruction

Coordinator transcription of the final analytic report. Worker saw supplied
excerpts and had no tools; this is correlated internal review, not a blind
full-source or human audit. The coordinator owns all executed checks.

Verdict: fresh-square drift is a proof candidate requiring audit; compacting
many squares has a proved density obstruction; no new fast threshold.

Candidate W=D+c2/128 contracts by 1/(50N²) across a fresh uniform square.
Normalize reference to identity; n2=2c2, nL=labels in long cycles, s=n2+nL,
L=sum_{ell>=3}ell(ell-2). First instruction is iid unconditioned. Its ordinary
same-cycle event drops D by2 with probability L/N². An ordinary different-cycle
first event followed by either ordinary second choice drops c2 as two cycles
become a fixed point and one combined-length-minus-one cycle; its total
contribution is ((N-1)/N)*2n2(s-2)/N². This two-branch assertion needs audit.

On D-constant paths, new c2 requires touching the original long-cycle set U.
Candidate adverse event bounds: first ordinary/nonfallback on other deck then
second reference fallback <=3nL/N²; first ordinary but other-deck fallback
<=(16/3)nL/N²; first reference fallback <=(16/3)nL/N². For the second row,
long-cycle adjacency costs nL/N²; 2-cycle adjacency costs n2/N² followed by
eta, possible eta-prime or reference-label touching U with union bound
4nL/N+nL/N². For the third row, correcting a 2-cycle first cannot increase
c2 on a final D-constant path; a fixed-label fallback costs at most1/N and
subsequent U-touching at most4nL/N+nL/N². Total adverse probability is at
most(41/3)nL/N² and c2 can increase at most4, hence contribution <55nL/N².
Thus claimed N²E[W-W'] >= (2-4alpha)L-55alpha nL+(4/3)alpha n2(s-2),
alpha=1/128, >=nL+n2/48>=D/48, and W<=129D/128 gives1/50.
These category estimates remain provisional pending full branch audit.

Even this contraction would not improve current physical preparation: for
q a 3-cycle and a prescribed gate a disjoint from it, E[W'-W]=6/(128N²)>0.
Fresh squares are scattered with arbitrary intervening gates. Contiguous
squares would suffice for the candidate contraction but have an exponential
preparation density obstruction.

For K specified adjacent pairs, uniform identity-word probability that every
pair is equal is d^-K mu_(m-2K)(id)/mu_m(id). If m-2K>=B in the multiplicative
smoothing regime this is <=(17/15)d^-K. Any law supported there must have
maximum density at least(15/17)d^K. Allowing its contiguous run to start
anywhere gives the lower bound (15/(17m))d^K. Stable compaction cannot avoid
this target-event density cost by concealing the original equality mask.

Worker had no tools and returned all analysis for coordinator transcription.
The already audited slow-band improvement meets the user stopping criterion.
