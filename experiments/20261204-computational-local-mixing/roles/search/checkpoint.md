# Halfway checkpoint

Status: no asymptotic attack on the full {2,3,4,5} NCT source is established.
The pair-only trace-normalization attack remains decisive but cannot be
imported into the full chain: opposing CNOTs already leave the trace class in
one legal length-three update. Existing successful finite attacks use truth
tables exponential in n.

A natural refinement is to require hardness of finding **any polynomial-length
legal route** to the palindrome set, rather than a route no longer than the
generator's T. Quantify over PPT attackers and accept every output route,
letting runtime bound its length. This stronger proof-search assumption implies
the existing bounded H, hence its candidate-OWF conclusion, while excluding
security resting on an arbitrary exact cutoff. It does not assert computational
hiding of which seed was used.

Literal point-transposition words of polynomial length have only polynomially
many affected n-bit strings. Their full permutation and support are recoverable
in polynomial time by endpoint collection. This defeats hardness based on an
unknown exponentially large semantic permutation, but is not yet a local NCT
history-recovery proof. Additional issue: for n>=4 every ancilla-free NCT gate
is even on 2^n inputs, so a single odd point transposition has no exact all-state
NCT realization on those same n wires.
