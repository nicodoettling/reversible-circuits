# Toffoli role report

Coordinator summary of the worker's final analytic responses; no worker-run
source inspection or numerical execution is claimed.

Verdict: **promote scoped component lower bounds**.

The supplied single-path proof is valid. Target counting forces each changed
coordinate to be targeted once. Uniform toggle frequency forces Toffoli
gates. Selector slices force the common selector to be a control, and the
other control must be the as-yet-untargeted predecessor. This forces the
path's literal order.

New contribution: q disjoint controlled-cycle modules of length L_d=d r_d
have closed sets consisting exactly of their order-preserving shuffles.
Every short window projects to a proper path in each register, so the
single-path argument extends to this disjoint union. Fixing q selectors
and assigning qd data labels to ordered tuples gives (qd)! disjoint sets.
With pair moves these are components of size m!/(L_d!)^q, m=qL_d.
The condition d>b suffices; d=b+1 is valid. Thus fixed b and
q=floor(n/(b+2)) give exp(Omega_b(n log n)) components at linear length.

Adding I does not help these states: k changed coordinates require all k
slots, excluding idle factors. Doubling each module gives even lengths.
The singleton specialization d=floor(log_2 n) also works at
m<2n(log_2 n)^2 with at least (n-1)_d isolated states.

Limits retained: these are specified length families, not exact counts at
every length. Arbitrary padding can destroy rigidity. The single-target
argument does not apply to the full three-wire reversible alphabet.
The worker's optional characteristic-polynomial calculation was not used;
the coordinator verified the numerical order through permutation arithmetic.
