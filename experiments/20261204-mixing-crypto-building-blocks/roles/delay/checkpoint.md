# Halfway checkpoint

**Conditional positive result:** bounded-history OWF plus the standard
worst-case nonparallelizing-language premise yields weak time-lock puzzles.
This already uses our assumption as the cryptographic building block.

Primary source ePrint 2015/514 has Theorem 3.10 (OWF to randomized encodings),
Theorem 3.11 (weak puzzles), Theorem 3.4 (OWF and all-circuit iO to succinct
encodings), and Theorem 3.7 (succinct puzzles under nonparallelization).
An older NTT-hosted version numbers the weak-puzzle theorem 3.10 instead.

**Unresolved:** a local-mixing compiler restricted to an unspecified useful
class does not yet satisfy the all-circuit premise of the succinct theorem.
Its coverage of the specific auxiliary circuits needs a reduction. Mixing or
short local paths alone yields no lower bound against arbitrary parallel
computation.
