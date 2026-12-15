# Escaping fixed-length identity-word components

Date: 2026-12-11. Target requested by the user: preserve exactly m gate
positions while connecting all, or a component of asymptotically full
uniform mass, of the identity circuits. The main question is whether
Kassabov generators or another reversible alphabet helps.

All products act rightmost first. For each explicitly declared alphabet S,
the target is uniform on literal ordered words in S^m with product identity.
Distinct permutations are distinct symbols; decompositions of one gate do
not create extra symbols. Our comparison chain is half-lazy, otherwise
chooses a length uniformly from 2,...,min(b,m), a nonwrapping window
uniformly, and a uniform equal-length same-product replacement. For m<=1
the identity fiber is a singleton in alphabets containing I.

Named obligations:

1. Prove a no-growth connectivity theorem using the Cayley diameter.
2. Audit whether bounded-cardinality expander alphabets can have a giant
   fixed-window component; retain the distinction between endpoint and
   bridge walks and between arbitrary and polynomial-in-N lengths.
3. Bound the total uniform mass of the previously constructed A3 traps.
4. Test the alternate alphabet B_N=T_N T_N: identity, all three-cycles,
   and all double transpositions on basis states. Attempt to transfer
   transposition connectivity to two B-gate windows without transferring
   a uniform law through a many-to-one decomposition.

Independent analytic roles own roles/diameter, roles/kassabov, roles/mass.
Each writes a checkpoint and report; coordinator reconstructs the proofs,
checks small cases, and records the claim ledger. These are internal audits,
not external certification.

Exact checks planned: original transposition pair graph S3,m4 and S4,m4,6;
alternate B alphabets in small symmetric groups; a cyclic-group toy for
hidden short-relation labels; the diameter sweep on complete small fibers.
No stochastic experiment or new sampler implementation is proposed.

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Python 3.12.3, standard library only. Fixed seed: not applicable (exact
enumeration). No packages installed. Command, parameters, script hash, and
machine-readable results will be saved with the checker.

Failure modes: gates on a few basis states need not be local on wires;
compilation can change the physical length; expansion does not imply
bridge connectivity; negligible mass of known traps does not imply a
giant component; finite checks do not prove an asymptotic theorem.
