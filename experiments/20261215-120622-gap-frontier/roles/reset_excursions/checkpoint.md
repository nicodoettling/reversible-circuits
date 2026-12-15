# Initial decisive checkpoint

Status: proof candidate, undergoing exact and algebraic audit.

A third deck removes the earlier-reset conditioning obstruction. After a reset Q=r eta at D=2, with r a fixed transposition and eta uniform, choose the middle deck Z=eta. Both P-to-Z and Z-to-Q distances are exactly one and stay exactly one under common maps. The relative transposition R=P^{-1}Z has a doubly stochastic transition kernel for every prescribed reference gate a, and hence is uniform at every deterministic time without conditioning on Q's survival.

Before Q coalesces, R is a geodesic transposition inside one Q-cycle. At a moved fallback j outside R's two endpoints, cutting j leaves R. If a and R overlap in exactly one endpoint, the output is a three-cycle. This gives triple-mark births with conditional rate at least N^{-2}; the uniform marginal makes the integrated birth probability order 1/N over N^2 steps.

A triple follows the usual collapse/swap virtual maps until a fallback selects one of its three vertices or an ordinary encounter erases it. A copying collision among three surviving marks forces a long-cycle encounter, with direct contraction probability at least 1/2. At D=2 every new moved fallback kills any preceding active triple, so useful certificates cannot pile up at one encounter. This appears to yield P(drop by N^2 after an unconditioned reset) >=1/(256 N).

The proof must keep initial immediate coalescence in the event; conditioning eta not equal to r would destroy exact uniformity. This is compatible with applying the lemma at a real reset before eta is exposed.

# Audited checkpoint / final direction

The odd-middle-deck D2 proof passed independent audit, including a separate literal-instruction enumeration. The geodesic lifting observation gives a simpler b-independent one-drop theorem than the optional general-star extension. The accepted phase improvement is N^(7/2) log N. Explicit S5 counterexamples refute both local-collapse-to-full-collapse and local-collapse-half-to-hybrid-root existence. Final report and exact certificates are saved. The remaining b/N progress lemma is unresolved; with current phases it would yield N^3 log^2 N rather than automatically N^3 log N.
