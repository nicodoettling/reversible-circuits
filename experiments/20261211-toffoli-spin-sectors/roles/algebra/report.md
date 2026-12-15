# Central-algebra audit

Coordinator transcription of the worker's final analytic report. The worker
reported unavailable filesystem tools, did not inspect the new proof file,
and did not write checkpoint or final artifacts. Its review covers the
explicitly supplied mathematical statement, not repository execution.

**Verdict: promote the d! positive-sector frozen-family theorem.**

For every ordered permutation p of the d data wires, the cycle V_p is
conjugate by wire relabeling to the base cycle, so all have order r. In any
central double cover, L(V_p)^r is +/-1, so L(V_p)^(2r)=+1. This reasoning
does not require choices of gate lifts to be compatible under relabeling,
and does not require gate lifts to be involutions.

The first d gates recover the ordered data tuple, so the d! words V_p^(2r)
are distinct. Each remains frozen by the previously audited path-rigidity
lemma. The length bound 2dr<2d^2 N is correct. The uniform positive-sector
TV lower bound 1-1/d! holds at every time, and the gap is zero.

The worker also checked that cyclic rotation preserves central lift product
by conjugation. Replacing the doubling exponent by the exponent of any
finite central kernel similarly puts all constructions in its identity
sector; polynomial length is retained if that exponent is polynomially
bounded. This generalization is not needed for the main answer.

No negative-spin frozen family is claimed. Contiguous windows, equal length,
and the specified ordinary single-target gate alphabet are essential.
